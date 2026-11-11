param([string]$Folder='results/analysis/2026-10-12-m4-system-integration/f01-road19-live-01',[Parameter(Mandatory)][string]$Evidence)
$ErrorActionPreference='Stop';Set-StrictMode -Version Latest
$root=[IO.Path]::GetFullPath((Join-Path $PSScriptRoot '..'));$folderPath=Join-Path $root $Folder
$rows=[Collections.Generic.List[object]]::new()
function Assert($value,$message){if(-not $value){throw $message}}
function Load-Functions($Path,$Names){
 $tokens=$null;$errors=$null;$a=[Management.Automation.Language.Parser]::ParseFile($Path,[ref]$tokens,[ref]$errors)
 Assert ($errors.Count -eq 0) ('PARSE:'+ $Path)
 foreach($name in $Names){
  $fn=@($a.FindAll({param($n)$n -is [Management.Automation.Language.FunctionDefinitionAst] -and $n.Name -ceq $name},$true))
  Assert ($fn.Count -eq 1) ('FUNCTION:'+ $name)
  # Return definitions to caller scope; do not run any top-level script.
  $fn[0].Extent.Text
 }
}
foreach($definition in (Load-Functions (Join-Path $folderPath 'capture-current.ps1') @('Capture','Test-CurrentPreparationSnapshot','Get-RelatedF01Processes'))){. ([scriptblock]::Create($definition))}
$baseline=Get-Content (Join-Path $root 'results/analysis/2026-10-12-m4-system-integration/f01-resume20-live-02/prepare-attempt-01/firewall-before.json') -Raw|ConvertFrom-Json
function Fresh {return @{Errors=@();Wer=@{Present=$false};Firewall=($baseline|ConvertTo-Json -Depth 10|ConvertFrom-Json);RelatedProcesses=@();Listeners=@();Tcp=@();Udp=@();Disk=@{CFree=30GB;DFree=30GB};WslInventory=@{ExitCode=0;State='Stopped'};FilesAndImports=@{status='PASS'}}}
function Case($Name,[scriptblock]$Run){& $Run;$rows.Add(@{case=$Name;status='PASS'})}
Case 'clean current snapshot' {$s=Fresh;Assert (Test-CurrentPreparationSnapshot $s $baseline) 'CLEAN_REJECTED'}
Case 'array captures remain empty' {$r=@{Errors=@()};Capture 'RelatedProcesses' {};Capture 'Tcp' {};Assert ($r.RelatedProcesses.Count -eq 0 -and $r.Tcp.Count -eq 0) 'EMPTY_ARRAY_NULL_BUG'}
Case 'query denial stops before approval' {$s=Fresh;$s.Errors=@(@{Query='Listeners';Error='ACCESS_DENIED'});Assert (-not(Test-CurrentPreparationSnapshot $s $baseline)) 'DENIED_ALLOWED'}
foreach($key in @('RelatedProcesses','Listeners','Udp')){
 $s=Fresh;$s[$key]=@('occupied');Assert (-not(Test-CurrentPreparationSnapshot $s $baseline)) ('OCCUPIED:'+ $key);$rows.Add(@{case=$key+' occupied blocks';status='PASS'})
}
foreach($state in @('Listen','Bound','Established','TimeWait','')){
 $s=Fresh;$s.Tcp=@(@{StateName=$state});Assert (-not(Test-CurrentPreparationSnapshot $s $baseline)) ('TCP:'+ $state);$rows.Add(@{case='local TCP '+$state+' blocks';status='PASS'})
}
Case 'closed local TCP only' {$s=Fresh;$s.Tcp=@(@{StateName='Closed'});Assert (Test-CurrentPreparationSnapshot $s $baseline) 'CLOSED_BLOCKED'}
Case 'disk reserve' {$s=Fresh;$s.Disk.CFree=21GB;Assert (-not(Test-CurrentPreparationSnapshot $s $baseline)) 'DISK_ALLOWED'}
Case 'missing WSL inventory' {$s=Fresh;$s.WslInventory.State='UNKNOWN';Assert (-not(Test-CurrentPreparationSnapshot $s $baseline)) 'WSL_ALLOWED'}
Case 'file import failure' {$s=Fresh;$s.FilesAndImports.status='FAIL';Assert (-not(Test-CurrentPreparationSnapshot $s $baseline)) 'IMPORT_ALLOWED'}
Case 'firewall drift' {$s=Fresh;$s.Firewall[0].LocalPort=@('999');Assert (-not(Test-CurrentPreparationSnapshot $s $baseline)) 'FIREWALL_ALLOWED'}
Case 'WER drift' {$s=Fresh;$s.Wer.Present=$true;Assert (-not(Test-CurrentPreparationSnapshot $s $baseline)) 'WER_ALLOWED'}
Case 'specific worker identification and unrelated preservation' {
 $ps=@([pscustomobject]@{Name='python.exe';CommandLine='python C:\test\observe_environment.py'},[pscustomobject]@{Name='python.exe';CommandLine='python homework.py'})
 $found=@(Get-RelatedF01Processes $ps);Assert ($found.Count -eq 1 -and $found[0].CommandLine -match 'observe_environment') 'WORKER_IDENTITY'
}
Case 'gate ordering and no static observer hook' {
 $s=Get-Content (Join-Path $folderPath 'observe-once.ps1') -Raw -Encoding utf8
 Assert ($s.IndexOf('& $shell -NoProfile -File $capture') -lt $s.IndexOf('Read-Host')) 'GATE_AFTER_OBSERVE'
 Assert ($s.IndexOf('Read-Host') -lt $s.IndexOf('release-operator-approval.py')) 'EARLY_RELEASE'
 Assert ($s -notmatch 'observe_environment.py|world.tick|sensor.camera') 'STATIC_OBSERVER_CONNECTED'
}
foreach($definition in (Load-Functions (Join-Path $root 'scripts/invoke_m4_scenario_session.ps1') @('Assert-ServerReceiptWait'))){. ([scriptblock]::Create($definition))}
Case 'server early death does not become timeout or retry' {
 $rejected=$false
 try{Assert-ServerReceiptWait ([pscustomobject]@{HasExited=$true;Id=61}) ([DateTimeOffset]::UtcNow.AddSeconds(30)) $folderPath 'offline-road19'}catch{Assert ($_.Exception.Message -ceq 'SERVER_SUPERVISOR_EXIT_BEFORE_RECEIPT') 'WRONG_FIRST_ERROR';$rejected=$true}
 Assert $rejected 'SERVER_DEATH_ALLOWED'
}
Case 'server death never claims restored world' {
 # Execute the unchanged production restoration decision block only; no RPC.
 $s=Get-Content (Join-Path $root 'scripts/invoke_m4_scenario_session.ps1') -Raw -Encoding utf8
 $start=$s.IndexOf("`$restoreStatus='RESTORE_NOT_VERIFIED';`$restoreOk=`$false")
 $end=$s.IndexOf(" New-Record (Join-Path `$checks 'world-restoration-external.json')",$start)
 Assert ($start -gt 0 -and $end -gt $start) 'RESTORATION_BLOCK_MISSING'
 $raw=Join-Path $folderPath 'nonexistent-offline-fixture';$serverExit=3;$allErrors=@()
 . ([scriptblock]::Create($s.Substring($start,$end-$start)))
 Assert (-not $restoreOk -and $restoreStatus -ceq 'RESTORE_NOT_VERIFIED_SERVER_UNAVAILABLE') 'FALSE_RESTORE_PASS'
}
foreach($path in @((Join-Path $folderPath 'observe-once.ps1'),(Join-Path $folderPath 'capture-current.ps1'),(Join-Path $root 'scripts/invoke_m4_live3_preparation.ps1'),(Join-Path $root 'scripts/invoke_m4_diagnostics_logged.ps1'))){$null=Load-Functions $path @()}
@{status='PASS';cases=$rows.Count;checks=@($rows);Actual='NOT_RUN';WindowsQueries=0;WSL=0;UAC=0}|ConvertTo-Json -Depth 8|Set-Content (Join-Path $root $Evidence) -Encoding utf8
