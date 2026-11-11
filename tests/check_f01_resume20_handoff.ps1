param([Parameter(Mandatory)][string]$Folder,[Parameter(Mandatory)][string]$Evidence)
$ErrorActionPreference='Stop';Set-StrictMode -Version Latest
$root=[IO.Path]::GetFullPath((Join-Path $PSScriptRoot '..'))
$folderPath=Join-Path $root $Folder
$entry=Join-Path $folderPath 'observe-once.ps1'
$paths=@($entry)+@(Get-ChildItem -LiteralPath (Join-Path $folderPath 'prepare-attempt-01') -Filter '*.ps1'|ForEach-Object FullName)
foreach($path in $paths){
 $tokens=$null;$errors=$null
 $ast=[Management.Automation.Language.Parser]::ParseFile($path,[ref]$tokens,[ref]$errors)
 if($errors.Count){throw ('GENERATED_POWERSHELL_PARSE:'+ $path)}
}
$tokens=$null;$errors=$null
$ast=[Management.Automation.Language.Parser]::ParseFile($entry,[ref]$tokens,[ref]$errors)
# Extract display-only functions. Never evaluate the launch/operator block.
foreach($name in @('Field','Show-Observation')){
 $fn=@($ast.FindAll({param($n)$n -is [Management.Automation.Language.FunctionDefinitionAst] -and $n.Name -ceq $name},$true))
 if($fn.Count -ne 1){throw 'DISPLAY_FUNCTION_NOT_UNIQUE'}
 . ([scriptblock]::Create($fn[0].Extent.Text))
}
$flow=Get-Content -LiteralPath (Join-Path $root 'results/analysis/2026-11-10-f01-resume20/complete-flow.json') -Raw -Encoding utf8|ConvertFrom-Json
$s=$flow.terminal.observation
$display=(& {Show-Observation $s} 6>&1|Out-String)
$c=$s.confirmed_control
if([math]::Abs(($s.geometry.ego_progress_m+$c.destination_remaining_m)-80.) -gt .001){throw 'DISPLAY_ROUTE_PROGRESS_MISMATCH'}
if($c.destination_remaining_m -gt .3 -or $c.state -cne 'ROUTE_CRUISE' -or -not $s.f01.destination_hold){throw 'DESTINATION_STATE_MISSING'}
if($display -notmatch 'target=20 caution=25' -or $display -notmatch 'ROUTE_CRUISE'){throw 'DISPLAY_SCOPE_MISSING'}
if((Get-Content -LiteralPath $entry -Raw -Encoding utf8) -match '4km/h / 5km/h'){throw 'OLD_SPEED_NOTICE'}
@{status='PASS';checks=@('generated_powershell_parse','new_scope_display_and_full_route_progress');dispatches=0;actual='NOT_RUN';display=$display}|ConvertTo-Json -Depth 8|Set-Content -LiteralPath (Join-Path $root $Evidence) -Encoding utf8
