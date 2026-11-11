# Same administrator process/Apply-Restore owner; records before settings backup exists.
[CmdletBinding()]
param(
 [Parameter(Mandatory)][ValidateSet('Apply','Restore')][string]$Action,
 [Parameter(Mandatory)][string]$RecordDirectory,
 [Parameter(Mandatory)][string]$RunId,
 [Parameter(Mandatory)][string]$ApprovalId,
 [switch]$UserApproved
)
$ErrorActionPreference='Stop';Set-StrictMode -Version Latest

function Write-M4AdminEvent([string]$Kind,$Value) {
 try {
  if($Kind -ceq 'STAGE'){
   $script:M4AdminLog.Stage=$Value.Name
   $script:M4AdminLog.MutationStarted=$script:M4AdminLog.MutationStarted -or $Value.MutationStarted
  }
  $line=@{UTC=[DateTimeOffset]::UtcNow.ToString('o');Kind=$Kind;Value=$Value}|ConvertTo-Json -Depth 12 -Compress
  [IO.File]::AppendAllText($script:M4AdminLog.Events,$line+[Environment]::NewLine,[Text.UTF8Encoding]::new($false))
 }catch{try{[Console]::Error.WriteLine('ADMIN_EVENT_RECORD_FAILED: '+$_.Exception.Message)}catch{}}
}
function Write-M4AdminFailure([Management.Automation.ErrorRecord]$Record) {
 try {
  if($null -ne $script:M4AdminLog.FirstError){return}
  $inner=@();$ex=$Record.Exception.InnerException
  for($i=0;$null -ne $ex -and $i -lt 8;$i++){
   $inner+=@{Type=$ex.GetType().FullName;Message=$ex.Message;StackTrace=$ex.StackTrace};$ex=$ex.InnerException
  }
  $script:M4AdminLog.FirstError=[ordered]@{Message=$Record.Exception.Message;ExceptionType=$Record.Exception.GetType().FullName;
   FullyQualifiedErrorId=$Record.FullyQualifiedErrorId;Category=[string]$Record.CategoryInfo;Stage=$script:M4AdminLog.Stage;
   ScriptName=$Record.InvocationInfo.ScriptName;Line=$Record.InvocationInfo.ScriptLineNumber;Position=$Record.InvocationInfo.PositionMessage;
   ScriptStackTrace=$Record.ScriptStackTrace;ErrorRecord=($Record|Format-List * -Force|Out-String);InnerExceptions=$inner;
   MutationStarted=$script:M4AdminLog.MutationStarted}
  Write-M4AdminEvent 'FIRST_ERROR' $script:M4AdminLog.FirstError
 }catch{try{[Console]::Error.WriteLine('ADMIN_ERROR_RECORD_FAILED: '+$_.Exception.Message)}catch{}}
}
function Invoke-M4DiagnosticTarget([string]$Target,[hashtable]$Arguments,[string]$Stdout,[string]$Stderr) {
 # One stream merge, then serial writes. Multiple Out-File redirections to
 # the same path lock each other before the target script even starts.
 $global:LASTEXITCODE=0
 & $Target @Arguments *>&1 | ForEach-Object {
  $record=$_
  $isError=$record -is [Management.Automation.ErrorRecord]
  $destination=if($isError -or $record -is [Management.Automation.WarningRecord]){$Stderr}else{$Stdout}
  if($isError){Write-M4AdminFailure $record}
  try{[IO.File]::AppendAllText($destination,($record|Out-String),[Text.UTF8Encoding]::new($false))}
  catch{Write-M4AdminEvent 'STREAM_RECORD_FAILED' @{Destination=$destination;Error=$_.Exception.Message}}
 }
 return [int]$LASTEXITCODE
}
function Invoke-M4AdminLogged([string]$Folder,[string]$Mode,[string]$BoundRun,[scriptblock]$Operation) {
 $prefix=Join-Path $Folder ('admin-'+$Mode.ToLowerInvariant())
 foreach($name in @(($prefix+'-stdout.log'),($prefix+'-stderr.log'),($prefix+'-events.jsonl'),($prefix+'-detail.json'))){
  if(Test-Path -LiteralPath $name){[Console]::Error.WriteLine('ADMIN_LOG_INVOCATION_ALREADY_USED');return 1}
 }
 $script:M4AdminLog=@{Stage='CHILD_ENTRY';MutationStarted=$false;FirstError=$null;Events=$prefix+'-events.jsonl'}
 $code=1;$start=[DateTimeOffset]::UtcNow.ToString('o')
 try {
  foreach($name in @(($prefix+'-stdout.log'),($prefix+'-stderr.log'),($prefix+'-events.jsonl'))){[IO.File]::Open($name,[IO.FileMode]::CreateNew).Dispose()}
  Write-M4AdminEvent 'ENTRY' @{RunId=$BoundRun;Action=$Mode;ProcessId=$PID}
  $result=& $Operation ($prefix+'-stdout.log') ($prefix+'-stderr.log')
  if($result -isnot [int]){throw 'ADMIN_CHILD_EXIT_CODE_UNOBSERVED'}
  $code=$result
 }catch{
  Write-M4AdminFailure $_
  try{[IO.File]::AppendAllText($prefix+'-stderr.log',($_|Out-String),[Text.UTF8Encoding]::new($false))}catch{}
 }finally{
  try{
   $record=@{RunId=$BoundRun;Action=$Mode;ProcessId=$PID;StartedUTC=$start;EndedUTC=[DateTimeOffset]::UtcNow.ToString('o');
    ExitCode=$code;LastStage=$script:M4AdminLog.Stage;MutationStarted=$script:M4AdminLog.MutationStarted;FirstError=$script:M4AdminLog.FirstError;
    Stdout=$prefix+'-stdout.log';Stderr=$prefix+'-stderr.log';Events=$script:M4AdminLog.Events}
   $bytes=[Text.UTF8Encoding]::new($false).GetBytes(($record|ConvertTo-Json -Depth 12))
   $stream=[IO.File]::Open($prefix+'-detail.json',[IO.FileMode]::CreateNew)
   try{$stream.Write($bytes,0,$bytes.Length)}finally{$stream.Dispose()}
  }catch{try{[Console]::Error.WriteLine('ADMIN_FINAL_RECORD_FAILED: '+$_.Exception.Message)}catch{}}
 }
 return [int]$code
}

$root=[IO.Path]::GetFullPath((Join-Path $PSScriptRoot '..'))
$allowed=[IO.Path]::GetFullPath((Join-Path $root 'results/analysis/2026-10-12-m4-system-integration'))+[IO.Path]::DirectorySeparatorChar
$recordPath=[IO.Path]::GetFullPath($RecordDirectory)
if(-not ($recordPath+[IO.Path]::DirectorySeparatorChar).StartsWith($allowed,[StringComparison]::OrdinalIgnoreCase)){throw 'ADMIN_LOG_PATH_OUTSIDE_TASK'}
$folder=Split-Path -Parent $recordPath
if(-not(Test-Path -LiteralPath $folder -PathType Container)){throw 'ADMIN_PARENT_RECORD_DIRECTORY_REQUIRED'}
$exitCode=Invoke-M4AdminLogged $folder $Action $RunId {
 param($stdout,$stderr)
 Write-M4AdminEvent 'STAGE' @{Name='SOURCE_APPROVAL_BINDING';MutationStarted=$false}
 $manifest=Get-Content -LiteralPath (Join-Path $folder 'before.json') -Raw|ConvertFrom-Json
 $approval=Get-Content -LiteralPath (Join-Path $folder 'approval-pending-diagnostics.json') -Raw|ConvertFrom-Json
 if($approval.run_id -cne $RunId -or $approval.approval_id -cne $ApprovalId -or -not $approval.observation_ready){throw 'ADMIN_LOG_RUN_APPROVAL_BINDING'}
 $target=Join-Path $root 'scripts/prepare_m4_diagnostics.ps1'
 foreach($name in @('scripts/prepare_m4_diagnostics.ps1','scripts/invoke_m4_diagnostics_logged.ps1')){
  if((Get-FileHash -LiteralPath (Join-Path $root $name)).Hash.ToLowerInvariant() -cne $manifest.files.$name.sha256){throw ('ADMIN_SOURCE_CHANGED:'+ $name)}
 }
 return (Invoke-M4DiagnosticTarget $target @{Action=$Action;RecordDirectory=$recordPath;RunId=$RunId;ApprovalId=$ApprovalId;UserApproved=[bool]$UserApproved} $stdout $stderr)
}
exit $exitCode
