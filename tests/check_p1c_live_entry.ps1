param([Parameter(Mandatory)][string]$Draft,[Parameter(Mandatory)][string]$Evidence)
$ErrorActionPreference='Stop';Set-StrictMode -Version Latest
$root=[IO.Path]::GetFullPath((Join-Path $PSScriptRoot '..'))
$tokens=$null;$errors=$null
$ast=[Management.Automation.Language.Parser]::ParseFile((Join-Path $root 'scripts/invoke_m4_scenario_session.ps1'),[ref]$tokens,[ref]$errors)
if($errors.Count){throw 'ENTRY_PARSE_ERROR'}
foreach($name in @('Wsl-Path','Assert-Live3Approval','Read-Approval')){
 $fn=$ast.FindAll({param($n)$n -is [Management.Automation.Language.FunctionDefinitionAst] -and $n.Name -ceq $name},$true)
 if($fn.Count -ne 1){throw 'FUNCTION_NOT_UNIQUE'}
 . ([scriptblock]::Create($fn[0].Extent.Text))
}
$ApprovalPath=$Draft;$hostAddress='172.29.80.1';$a=Get-Content -LiteralPath $Draft -Raw|ConvertFrom-Json -DateKind String
$rows=@()
function Check($Name,[scriptblock]$Fn){& $Fn;$script:rows+=@{name=$Name;status='PASS';actual='NOT_RUN'}}
function Reject([scriptblock]$Fn,[string]$Message){try{& $Fn}catch{if($_.Exception.Message -like $Message){return};throw};throw 'EXPECTED_REJECTION_MISSING'}
Check 'p1c_exact_speed_scope_budget' {
 Assert-Live3Approval $a
 $b=$a|ConvertTo-Json -Depth 30|ConvertFrom-Json;$b.requested_speed_kmh=20
 Reject {Assert-Live3Approval $b} 'LIVE3_RUN_SESSION_BINDING'
 $b.requested_speed_kmh=10;$b.normal_cycles=1202
 Reject {Assert-Live3Approval $b} 'LIVE3_EXACT_SCOPE_REQUIRED'
}
Check 'draft_cannot_execute_and_no_retries' {
 Reject {Read-Approval -BeforeDiagnostics} 'APPROVAL_REQUIRED_execution_authorized'
 $b=$a|ConvertTo-Json -Depth 30|ConvertFrom-Json;$b.max_automatic_retries=1
 Reject {Assert-Live3Approval $b} 'LIVE3_EXACT_SCOPE_REQUIRED'
}
Check 'source_change_rejected' {
 $b=$a|ConvertTo-Json -Depth 30|ConvertFrom-Json;$b.source_manifest.'scripts/run_m4_scenario.py'='f'*64
 Reject {Assert-Live3Approval $b} 'LIVE3_SOURCE_CHANGED:*'
}
Check 'official_top_level_selects_p1c_not_legacy' {
 $node=@($ast.FindAll({param($n)$n -is [Management.Automation.Language.AssignmentStatementAst] -and $n.Left.Extent.Text -ceq '$live3'},$true))
 if($node.Count -ne 1){throw 'LIVE3_SELECTOR_NOT_UNIQUE'}
 $selected=& ([scriptblock]::Create($node[0].Right.Extent.Text));if(-not $selected){throw 'P1C_PROFILE_NOT_IN_OFFICIAL_DISPATCH'}
}
Check 'official_wsl_argv_recording_double' {
 $python='/home/USER/.venvs/m4-scenario-runner-0916/bin/python';$raw=Join-Path $root ('results/m4/'+$a.run_id)
 function Start-Owned([string]$Name,[string]$Executable,[string[]]$Arguments){return @{Executable=$Executable;Arguments=$Arguments}}
 $call=@($ast.FindAll({param($n)$n -is [Management.Automation.Language.CommandAst] -and $n.GetCommandName() -ceq 'Start-Owned' -and $n.Extent.Text.Contains('approved-live3')},$true))
 if($call.Count -ne 1){throw 'DISPATCH_NOT_UNIQUE'}
 $r=& ([scriptblock]::Create($call[0].Extent.Text));$v=$r.Arguments
 if($r.Executable -cne 'wsl.exe' -or $v.Count -ne 23 -or $v[10] -cne (Wsl-Path (Join-Path $root 'scripts/run_m4_scenario.py')) -or $v[16] -cne (Wsl-Path $Draft) -or $v[18] -cne $a.run_id -or $v[22] -cne 'approved-live3'){throw 'ARGV_BINDING'}
}
@{status='PASS';checks=$rows;count=$rows.Count;dispatches=0;claims=0;actual='NOT_RUN'}|ConvertTo-Json -Depth 8|Set-Content -LiteralPath $Evidence -Encoding utf8
$rows|Format-Table
