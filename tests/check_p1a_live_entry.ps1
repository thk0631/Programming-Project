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
function Check($name,[scriptblock]$fn){& $fn;$script:rows+=@{name=$name;status='PASS';actual='NOT_RUN'}}
function Reject([scriptblock]$fn,[string]$message){try{& $fn}catch{if($_.Exception.Message -like $message){return};throw};throw 'EXPECTED_REJECTION_MISSING'}
Check 'official_exact_scope_sources' {Assert-Live3Approval $a}
Check '20kmh_not_authorized' {$b=$a|ConvertTo-Json -Depth 30|ConvertFrom-Json;$b.requested_speed_kmh=20;Reject {Assert-Live3Approval $b} 'LIVE3_RUN_SESSION_BINDING'}
Check 'old_scope_not_reusable' {$b=$a|ConvertTo-Json -Depth 30|ConvertFrom-Json;$b.scope='REMOTE_FOLLOW_LIMITED';Reject {Assert-Live3Approval $b} 'LIVE3_EXACT_SCOPE_REQUIRED'}
Check 'draft_cannot_execute' {Reject {Read-Approval -BeforeDiagnostics} 'APPROVAL_REQUIRED_execution_authorized'}
Check 'wrong_source_fails' {$b=$a|ConvertTo-Json -Depth 30|ConvertFrom-Json;$b.source_manifest.'scripts/run_m4_scenario.py'='f'*64;Reject {Assert-Live3Approval $b} 'LIVE3_SOURCE_CHANGED:*'}
Check 'official_wsl_argv_no_dispatch' {
 $python='/home/USER/.venvs/m4-scenario-runner-0916/bin/python';$raw=Join-Path $root ('results/m4/'+$a.run_id)
 function Start-Owned([string]$Name,[string]$Executable,[string[]]$Arguments){return @{Executable=$Executable;Arguments=$Arguments}}
 $call=@($ast.FindAll({param($n)$n -is [Management.Automation.Language.CommandAst] -and $n.GetCommandName() -ceq 'Start-Owned' -and $n.Extent.Text.Contains('approved-live3')},$true))
 if($call.Count -ne 1){throw 'DISPATCH_NOT_UNIQUE'}
 $r=& ([scriptblock]::Create($call[0].Extent.Text));$v=$r.Arguments
 if($r.Executable -cne 'wsl.exe' -or $v.Count -ne 23 -or ($v[0..5]-join '|') -cne '-d|Ubuntu-22.04|--exec|/bin/bash|--noprofile|--norc' -or
    $v[10] -cne (Wsl-Path (Join-Path $root 'scripts/run_m4_scenario.py')) -or $v[16] -cne (Wsl-Path $Draft) -or $v[18] -cne $a.run_id -or $v[22] -cne 'approved-live3'){throw 'ARGV_BINDING'}
}
@{status='PASS';checks=$rows;count=$rows.Count;dispatches=0;claims=0;actual='NOT_RUN'}|ConvertTo-Json -Depth 8|Set-Content -LiteralPath $Evidence -Encoding utf8
$rows|Format-Table
