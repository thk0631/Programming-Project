param([Parameter(Mandatory)][string]$Evidence)
$ErrorActionPreference='Stop';Set-StrictMode -Version Latest
$root=Split-Path -Parent $PSScriptRoot
$out=Join-Path $root $Evidence
New-Item -ItemType Directory -Path $out -ErrorAction Stop|Out-Null
$tokens=$null;$errors=$null
$ast=[Management.Automation.Language.Parser]::ParseFile((Join-Path $root 'scripts/invoke_m4_diagnostics_logged.ps1'),[ref]$tokens,[ref]$errors)
if($errors.Count){throw 'PRODUCTION_PARSE_ERROR'}
foreach($f in $ast.FindAll({param($n)$n -is [Management.Automation.Language.FunctionDefinitionAst]},$false)){. ([scriptblock]::Create($f.Extent.Text))}
$fixture=Join-Path $out 'target.ps1'
@'
param([string]$Folder,[string]$Mode)
$ErrorActionPreference='Stop';$VerbosePreference='Continue';$DebugPreference='Continue';$InformationPreference='Continue'
Set-Content (Join-Path $Folder 'entered.txt') 'entered'
try {
 Write-Output 'SUCCESS_STREAM'
 Write-Warning 'WARNING_STREAM'
 Write-Verbose 'VERBOSE_STREAM'
 Write-Debug 'DEBUG_STREAM'
 Write-Information 'INFORMATION_STREAM'
 if($Mode -eq 'throw'){throw [InvalidOperationException]::new('TARGET_FIRST_ERROR',[ArgumentException]::new('TARGET_INNER'))}
 if($Mode -eq 'error'){Write-Error 'NONTERMINATING_STREAM' -ErrorAction Continue}
 if($Mode -eq 'exit7'){exit 7}
 exit 0
} finally {Set-Content (Join-Path $Folder 'cleanup.txt') 'cleanup'}
'@|Set-Content -LiteralPath $fixture -Encoding utf8
$reports=[Collections.Generic.List[object]]::new()
$old=Join-Path $out 'old';New-Item -ItemType Directory $old|Out-Null
$stdout=Join-Path $old 'stdout.log';$stderr=Join-Path $old 'stderr.log'
$reproduced=$false
try{& $fixture -Folder $old -Mode success 1>> $stdout 2>> $stderr 3>> $stderr 4>> $stdout 5>> $stdout 6>> $stdout}
catch{$reproduced=$_.Exception -is [IO.IOException];$_|Format-List * -Force|Out-String|Set-Content (Join-Path $old 'first-error.txt')}
if(-not $reproduced -or (Test-Path (Join-Path $old 'entered.txt'))){throw 'OLD_FAILURE_NOT_REPRODUCED'}
$reports.Add(@{case='old-real-redirection-fails-before-target';status='PASS'})
foreach($caseMode in @('success','throw','error','exit7','logfail')){
 $folder=Join-Path $out $caseMode;New-Item -ItemType Directory $folder|Out-Null
 $code=Invoke-M4AdminLogged $folder 'Apply' 'offline-stream-only' {
  param($stdout,$stderr)
  Write-M4AdminEvent 'STAGE' @{Name='TARGET';MutationStarted=$false}
  if($caseMode -eq 'logfail'){$stdout=$folder}
  Invoke-M4DiagnosticTarget $fixture @{Folder=$folder;Mode=$caseMode} $stdout $stderr
 }
 $detail=Get-Content (Join-Path $folder 'admin-apply-detail.json') -Raw|ConvertFrom-Json
 $expected=if($caseMode -eq 'throw'){1}elseif($caseMode -eq 'exit7'){7}else{0}
 if($code -ne $expected -or $detail.ExitCode -ne $expected -or -not(Test-Path (Join-Path $folder 'cleanup.txt'))){throw ('EXIT_CLEANUP:'+ $caseMode)}
 if($caseMode -eq 'throw'){
  if($detail.FirstError.Message -notmatch 'TARGET_FIRST_ERROR' -or $detail.FirstError.Line -le 0 -or $detail.FirstError.ScriptName -ne $fixture -or $detail.FirstError.InnerExceptions.Count -ne 1){throw 'EXCEPTION_DETAIL'}
 }elseif($caseMode -eq 'logfail'){
  if((Get-Content (Join-Path $folder 'admin-apply-events.jsonl') -Raw) -notmatch 'STREAM_RECORD_FAILED'){throw 'LOG_FAILURE_UNRECORDED'}
 }else{
  $text=Get-Content (Join-Path $folder 'admin-apply-stdout.log') -Raw
  foreach($needle in @('SUCCESS_STREAM','VERBOSE_STREAM','DEBUG_STREAM','INFORMATION_STREAM')){if($text -notmatch $needle){throw ('STDOUT_MISSING:'+ $needle)}}
  $err=Get-Content (Join-Path $folder 'admin-apply-stderr.log') -Raw
  if($err -notmatch 'WARNING_STREAM'){throw 'WARNING_MISSING'}
  if($caseMode -eq 'error' -and ($err -notmatch 'NONTERMINATING_STREAM' -or $detail.FirstError.Message -notmatch 'NONTERMINATING_STREAM')){throw 'NONTERMINATING_ERROR_MISSING'}
 }
 $reports.Add(@{case=('real-target-'+$caseMode);status='PASS';exit_code=$code;cleanup=$true})
}
@{status='PASS';count=$reports.Count;cases=@($reports);external_windows_mutation=$false;uac=$false;actual=$false}|ConvertTo-Json -Depth 8|Set-Content (Join-Path $out 'result.json')
Get-Content (Join-Path $out 'result.json')
