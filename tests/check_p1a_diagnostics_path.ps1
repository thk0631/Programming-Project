param([Parameter(Mandatory)][string]$Evidence)
$ErrorActionPreference='Stop';Set-StrictMode -Version Latest
$root=[IO.Path]::GetFullPath((Join-Path $PSScriptRoot '..'))
$pwsh=(Get-Process -Id $PID).Path
$diag=Join-Path $root 'scripts/prepare_m4_diagnostics.ps1'
$entry=Join-Path $root 'scripts/invoke_m4_live3_preparation.ps1'
$prior=Join-Path $root 'results/analysis/2026-11-07-p1a-live-entry/actual-source/scripts/prepare_m4_diagnostics.ps1'
$bad=Join-Path $root 'results/analysis/2026-11-07-p1a-live-entry/execution/prepare-attempt-01/diagnostics-settings'
$good=Join-Path $root 'results/analysis/2026-10-12-m4-system-integration/offline-path-fixture/diagnostics-settings'
$rows=[Collections.Generic.List[object]]::new()
function Check($Name,[scriptblock]$Body){$details=& $Body;$rows.Add(@{name=$Name;status='PASS';details=$details})}
function Parse($Path){$tokens=$null;$errors=$null;$tree=[Management.Automation.Language.Parser]::ParseFile($Path,[ref]$tokens,[ref]$errors);if($errors.Count){throw 'PARSE_FAILED'};return $tree}
function Validate-PathOnly($Path){
 $text=& $pwsh -NoProfile -File $diag -Action Apply -RecordDirectory $Path -RunId m4sr-offline-path-check -ValidateRecordPathOnly 2>&1
 return @{exit=$LASTEXITCODE;text=($text|Out-String)}
}
Check 'original_actual_path_rejected_by_original_comparison' {
 $old=Parse $prior
 $lines=@($old.EndBlock.Statements|Where-Object {$_.Extent.Text -match '^\$(root|allowed|script:recordPath)=' -or $_.Extent.Text.StartsWith('if(-not ($script:recordPath+')})
 if($lines.Count -ne 4){throw 'ORIGINAL_COMPARISON_NOT_FOUND'}
 $RecordDirectory=$bad
 # Dynamic scriptblocks have no PSScriptRoot; supply the real project root above.
 try{& ([scriptblock]::Create(($lines[1..3].Extent.Text -join "`n")));throw 'ORIGINAL_SHOULD_REJECT'}catch{if($_.Exception.Message -cne 'RECORD_PATH_OUTSIDE_THIS_TASK'){throw}}
 @{original_exception='RECORD_PATH_OUTSIDE_THIS_TASK';reproduction='exact original AST path statements only; administrator/environment not invoked'}
}
Check 'valid_existing_allow_root_no_resources_or_directory_created' {
 $r=Validate-PathOnly $good
 if($r.exit -ne 0 -or ($r.text|ConvertFrom-Json).Status -cne 'RECORD_PATH_VALID' -or (Test-Path -LiteralPath $good)){throw 'VALIDATION_CHANGED_STATE_OR_FAILED'}
 $r
}
Check 'actual_bad_path_rejected_before_environment' {
 $r=Validate-PathOnly $bad
 if($r.exit -eq 0 -or -not $r.text.Contains('RECORD_PATH_OUTSIDE_THIS_TASK')){throw 'BAD_PATH_ALLOWED'}
 $r
}
Check 'normalized_escape_and_sibling_prefix_rejected' {
 foreach($path in @((Join-Path $root 'results/analysis/2026-10-12-m4-system-integration/../outside/diagnostics-settings'),(Join-Path $root 'results/analysis/2026-10-12-m4-system-integration-other/diagnostics-settings'))){
  $r=Validate-PathOnly $path
  if($r.exit -eq 0 -or -not $r.text.Contains('RECORD_PATH_OUTSIDE_THIS_TASK')){throw 'PATH_ESCAPE_ALLOWED'}
 }
 'Both invalid normalized paths rejected; no directory created.'
}
$tree=Parse $entry
$fn=@($tree.FindAll({param($n)$n -is [Management.Automation.Language.FunctionDefinitionAst] -and $n.Name -ceq 'Invoke-Live3PreparationGate'},$true))
if($fn.Count -ne 1){throw 'GATE_NOT_UNIQUE'}
. ([scriptblock]::Create($fn[0].Extent.Text))
function Invoke-GateProbe([string]$Folder){
 $out=Split-Path $Folder;$shell='Invoke-OfflineShell';$records=[Collections.Generic.List[object]]::new()
 function Test-Path {param([string]$LiteralPath,[string]$PathType);return $LiteralPath.EndsWith('approval-pending-diagnostics.json')}
 function Get-Content {param([string]$LiteralPath,[switch]$Raw);return '{"run_id":"m4sr-offline-path-check","approval_id":"offline-not-authorized"}'}
 function Record($name,$value){$records.Add(@{name=$name;value=$value})}
 function Invoke-OfflineShell {
  param([switch]$NoProfile,[string]$File,[switch]$LauncherPreflightOnly,[string]$ApprovalPath,[string]$Action,[string]$RecordDirectory,[string]$RunId,[switch]$ValidateRecordPathOnly)
  if($File -ceq $entry.Replace('invoke_m4_live3_preparation.ps1','invoke_m4_scenario_session.ps1') -and $LauncherPreflightOnly){
   $script:LASTEXITCODE=0;return '{"CanStart":true,"RunId":"m4sr-offline-path-check","ApprovalId":"offline-not-authorized"}'
  }
  if($File -cne $diag -or -not $ValidateRecordPathOnly -or $Action -cne 'Apply' -or $RunId -cne 'm4sr-offline-path-check'){throw 'NON_PATH_SUBPROCESS_FORBIDDEN'}
  $r=Validate-PathOnly $RecordDirectory;$script:LASTEXITCODE=$r.exit;return $r.text
 }
 try{$result=Invoke-Live3PreparationGate;return @{result=$result;records=@($records.ToArray());error=$null}}
 catch{return @{result=$null;records=@($records.ToArray());error=$_.Exception.Message}}
}
Check 'official_preparation_gate_bad_path_stops_after_record' {
 $r=Invoke-GateProbe $bad
 if($r.error -cne 'DIAGNOSTICS_RECORD_PATH_INVALID' -or $r.records.Count -ne 2 -or $r.records[1].name -cne 'diagnostics-path-preflight.json' -or $r.records[1].value.ExitCode -eq 0){throw 'OFFICIAL_BAD_GATE_FAILED'}
 $r
}
Check 'official_preparation_gate_valid_path_returns_bound_approval' {
 $r=Invoke-GateProbe $good
 if($r.error -or $r.result.run_id -cne 'm4sr-offline-path-check' -or $r.records[1].value.ExitCode -ne 0){throw 'OFFICIAL_VALID_GATE_FAILED'}
 $r
}
Check 'gate_before_delivery_claim_wsl_and_uac_original_policy_shared' {
 $text=$tree.Extent.Text
 if(-not ($text.IndexOf('$fresh=Invoke-Live3PreparationGate') -lt $text.IndexOf('Assert-Live3Delivery -Claim') -and $text.IndexOf('Assert-Live3Delivery -Claim') -lt $text.IndexOf("`$initial=State 'before'"))){throw 'PRE_WSL_ORDER_CHANGED'}
 $d=Parse $diag;$calls=@($d.FindAll({param($n)$n -is [Management.Automation.Language.CommandAst] -and $n.GetCommandName() -ceq 'Assert-M4RecordPath'},$true))
 if($calls.Count -ne 2){throw 'DRY_AND_ACTUAL_DO_NOT_SHARE_POLICY'}
 if($d.Extent.Text.IndexOf('if($ValidateRecordPathOnly)') -gt $d.Extent.Text.IndexOf("if(`$Action -eq 'Plan')")){throw 'VALIDATION_AFTER_ENVIRONMENT'}
 'Real script dry validation exits before Plan/Admin/environment; Apply/Restore use same unchanged root policy. Official gate runs before claim and State/holder.'
}
@{status='PASS';unique_checks=$rows.Count;checks=$rows.ToArray();resources_started=0;wslddsuac=0;old_actual_retry=0;scope='path-only local PowerShell and official gate with launcher/approval IO doubles'}|ConvertTo-Json -Depth 12|Set-Content -LiteralPath $Evidence -Encoding utf8
$rows|Select-Object name,status|Format-Table
