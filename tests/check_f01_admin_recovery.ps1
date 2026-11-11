param([Parameter(Mandatory)][string]$Evidence)
$ErrorActionPreference='Stop';Set-StrictMode -Version Latest
$root=[IO.Path]::GetFullPath((Join-Path $PSScriptRoot '..'))
$out=Join-Path $root $Evidence
New-Item -ItemType Directory -Path $out -ErrorAction Stop|Out-Null
$reports=[Collections.Generic.List[object]]::new()
foreach($name in @('prepare_m4_diagnostics.ps1','invoke_m4_diagnostics_logged.ps1')){
 $t=$null;$e=$null;$ast=[Management.Automation.Language.Parser]::ParseFile((Join-Path $root ('scripts/'+$name)),[ref]$t,[ref]$e)
 if($e.Count){throw ($e|Out-String)}
 foreach($f in $ast.FindAll({param($n)$n -is [Management.Automation.Language.FunctionDefinitionAst]},$false)){. ([scriptblock]::Create($f.Extent.Text))}
}
# All OS queries below are explicit external doubles. No UAC/WSL/firewall/registry calls.
function Get-CimInstance {param($ClassName,$Filter,$ErrorAction)
 if($Filter -like '*LIKE*'){return $script:processes}
 return [pscustomobject]@{ProcessId=22784;Name='external-client.exe';ExecutablePath='fixture';CommandLine='fixture';CreationDate='fixture'}
}
function Invoke-CimMethod {param($InputObject,$MethodName,$ErrorAction) return [pscustomobject]@{Domain='fixture';User='fixture';ReturnValue=0}}
function Get-NetTCPConnection {param($ErrorAction) if($script:queryError){throw 'INJECTED_QUERY_DENIED'};return $script:tcp}
function Get-NetUDPEndpoint {param($ErrorAction) return $script:udp}
$script:processes=@();$script:udp=@();$script:queryError=$false
foreach($case in @(
 @('remote-only',49152,2000,'Established',$false),@('closed-local',2000,443,'Closed',$false),
 @('listener',2000,0,'Listen',$true),@('bound',2000,0,'Bound',$true),
 @('active-local-client',2000,443,'Established',$true),@('time-wait',2000,443,'TimeWait',$true),
 @('historical-null',2000,0,'',$true),@('historical-untyped-one',2000,443,'1',$true)
)){
 $script:tcp=@([pscustomobject]@{LocalAddress='127.0.0.1';LocalPort=$case[1];RemoteAddress='203.0.113.1';RemotePort=$case[2];State=$case[3];OwningProcess=22784})
 $script:M4AdminLog=@{Events=(Join-Path $out 'port-events.jsonl');Stage='PORT_TEST';MutationStarted=$false;FirstError=$null}
 $blocked=$false;try{Assert-NoCarla}catch{$blocked=$true}
 if($blocked -ne $case[4]){throw ('PORT_CASE:'+ $case[0])}
 $legacy=($case[1] -in 2000,2001,2002 -or $case[2] -in 2000,2001,2002)
 $reports.Add(@{case=$case[0];old_blocked=$legacy;new_blocked=$blocked;status='PASS'})
}
$script:tcp=@();$script:udp=@([pscustomobject]@{LocalAddress='0.0.0.0';LocalPort=2001;OwningProcess=22784})
$blocked=$false;try{Assert-NoCarla}catch{$blocked=$true};if(-not $blocked){throw 'UDP_NOT_BLOCKED'}
$reports.Add(@{case='udp-local';status='PASS'})
$script:udp=@();$script:processes=@([pscustomobject]@{ProcessId=7;Name='CarlaUE4.exe';ExecutablePath='fixture';CreationDate='fixture'})
$blocked=$false;try{Assert-NoCarla}catch{$blocked=$true};if(-not $blocked){throw 'CARLA_PROCESS_NOT_BLOCKED'}
$reports.Add(@{case='carla-process';status='PASS'})
$script:processes=@();$script:queryError=$true
$blocked=$false;try{Assert-NoCarla}catch{$blocked=$true};if(-not $blocked){throw 'QUERY_FAILURE_PERMITTED'}
$reports.Add(@{case='query-failure';status='PASS'});$script:queryError=$false

$folder=Join-Path $out 'early';New-Item -ItemType Directory -Path $folder|Out-Null
$code=Invoke-M4AdminLogged $folder 'Apply' 'offline-admin' {
 param($stdout,$stderr)
 Write-M4AdminEvent 'STAGE' @{Name='PRE_CHANGE_PROCESS_PORT_GUARD';MutationStarted=$false}
 'before-error-output'|Out-File $stdout -Append
 'before-error-stderr'|Out-File $stderr -Append
 throw [InvalidOperationException]::new('FIRST_GUARD_ERROR',[ArgumentException]::new('INNER_DETAIL'))
}
$detail=Get-Content (Join-Path $folder 'admin-apply-detail.json') -Raw|ConvertFrom-Json
if($code -ne 1 -or $detail.MutationStarted -or $detail.FirstError.Message -notmatch 'FIRST_GUARD_ERROR' -or
 $detail.FirstError.Line -le 0 -or -not $detail.FirstError.ScriptName -or $detail.FirstError.InnerExceptions.Count -lt 1){throw 'FIRST_ERROR_RECORD_INCOMPLETE'}
if((Get-Content (Join-Path $folder 'admin-apply-stdout.log') -Raw) -notmatch 'before-error-output' -or
 (Get-Content (Join-Path $folder 'admin-apply-stderr.log') -Raw) -notmatch 'before-error-stderr'){throw 'STREAM_RECORD_MISSING'}
$reports.Add(@{case='early-exception-full-record-streams-exit';status='PASS'})
$hash=(Get-FileHash (Join-Path $folder 'admin-apply-detail.json')).Hash
$code=Invoke-M4AdminLogged $folder 'Apply' 'offline-admin' {throw 'MUST_NOT_RUN'}
if($code -ne 1 -or (Get-FileHash (Join-Path $folder 'admin-apply-detail.json')).Hash -cne $hash){throw 'CONSUMED_LOG_CHANGED'}
$reports.Add(@{case='consumed-evidence-preserved';status='PASS'})

$folder=Join-Path $out 'log-failure';New-Item -ItemType Directory -Path $folder|Out-Null
$script:restored=$false
$code=Invoke-M4AdminLogged $folder 'Apply' 'offline-admin' {
 param($stdout,$stderr)
 # Make only the event destination unwritable. Exercise original logger failure containment.
 $script:M4AdminLog.Events=$folder
 try{
  Set-M4DiagnosticStage 'FIREWALL_APPLY' $true
  try{throw 'ORIGINAL_APPLY_ERROR'}catch{Write-M4AdminFailure $_}
  throw 'LATER_ERROR'
 }finally{$script:restored=$true;Set-M4DiagnosticStage 'RESTORE_COMPLETE' $true}
}
$detail=Get-Content (Join-Path $folder 'admin-apply-detail.json') -Raw|ConvertFrom-Json
if($code -ne 1 -or -not $script:restored -or -not $detail.MutationStarted -or $detail.FirstError.Message -cne 'ORIGINAL_APPLY_ERROR'){throw 'LOG_FAILURE_MASKED_FIRST_ERROR_OR_RESTORE'}
$reports.Add(@{case='logging-failure-keeps-first-error-and-finally';status='PASS'})
$folder=Join-Path $out 'success';New-Item -ItemType Directory -Path $folder|Out-Null
$code=Invoke-M4AdminLogged $folder 'Restore' 'offline-admin' {param($stdout,$stderr);Set-M4DiagnosticStage 'RESTORE_COMPLETE' $true;return 0}
if($code -ne 0){throw 'SUCCESS_EXIT_CHANGED'}
$reports.Add(@{case='successful-exit-preserved';status='PASS'})
@{status='PASS';unique_cases=$reports.Count;cases=$reports;actual='NOT_RUN';os_queries='DOUBLES_ONLY'}|ConvertTo-Json -Depth 8|Set-Content (Join-Path $out 'result.json') -Encoding utf8
