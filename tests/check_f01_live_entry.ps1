param([Parameter(Mandatory)][string]$Evidence)
$ErrorActionPreference='Stop';Set-StrictMode -Version Latest
$root=[IO.Path]::GetFullPath((Join-Path $PSScriptRoot '..'))
$tokens=$null;$errors=$null
$ast=[Management.Automation.Language.Parser]::ParseFile((Join-Path $root 'scripts/invoke_m4_scenario_session.ps1'),[ref]$tokens,[ref]$errors)
if($errors.Count){throw 'ENTRY_PARSE_ERROR'}
$fn=$ast.FindAll({param($n)$n -is [Management.Automation.Language.FunctionDefinitionAst] -and $n.Name -ceq 'Assert-Live3Approval'},$true)
if($fn.Count -ne 1){throw 'FUNCTION_NOT_UNIQUE'}
. ([scriptblock]::Create($fn[0].Extent.Text))
# In-memory synthetic validation object only. No approval file/claim/dispatch.
$token='0'*32
$a=[pscustomobject]@{phase_brake_profile='remote_pedestrian_stop_live5_v1';scope='REMOTE_PREPARED_ENDPOINT';initial_map_profile='M4Town02';
 max_server_starts=1;max_driving_attempts=1;max_positive_throttle_applications=1201;normal_driving_authorized=$true;
 saved_rgb_warmup_iterations=0;same_world_required=$true;weather_gate_required=$true;max_map_loads=0;max_map_reloads=0;
 max_automatic_retries=0;tick_owner='SCENARIO_RUNNER';normal_cycles=1201;ros_participants=2;
 approval_id=('m4-live3-'+$token);run_id=('m4sr-live3-'+$token);session_id=('m4sr-live3-'+$token);
 instruction_sha256=('0'*64);requested_speed_kmh=4;speed_limit_kmh=5;execution_authorized=$false;
 live3_lifetime=[pscustomobject]@{runtime_wall_s=600;cleanup_reserve_s=20;core_close_s=5;startup_s=8};
 criteria=[pscustomobject]@{approved=$true;initial_gap_min_m=2.;initial_gap_max_m=1000.;approach_m=1.;minimum_safe_gap_m=2.;final_gap_min_m=2.5;final_gap_max_m=4.5}}
$paths=@(Get-ChildItem -LiteralPath (Join-Path $root 'src/autonomy') -Recurse -File -Filter '*.py')+
 @(Get-ChildItem -LiteralPath (Join-Path $root 'scripts') -File | Where-Object {$_.Extension -in @('.py','.ps1','.bash')})+
 @(Get-ChildItem -LiteralPath (Join-Path $root 'config') -Recurse -File | Where-Object {$_.Extension -in @('.json','.xosc')})
$manifest=@{};foreach($p in $paths){$manifest[[IO.Path]::GetRelativePath($root,$p.FullName).Replace('\','/')]=(Get-FileHash -LiteralPath $p.FullName -Algorithm SHA256).Hash.ToLowerInvariant()}
$a|Add-Member -NotePropertyName source_manifest -NotePropertyValue ([pscustomobject]$manifest)
Assert-Live3Approval $a
$a.requested_speed_kmh=10;$rejected=$false
try{Assert-Live3Approval $a}catch{if($_.Exception.Message -cne 'LIVE3_RUN_SESSION_BINDING'){throw};$rejected=$true}
if(-not $rejected){throw 'F01_SPEED_NOT_REJECTED'}
$read=$ast.FindAll({param($n)$n -is [Management.Automation.Language.FunctionDefinitionAst] -and $n.Name -ceq 'Read-Approval'},$true)
if($read.Count -ne 1 -or -not $read[0].Extent.Text.Contains("'execution_authorized'")){throw 'EXPLICIT_APPROVAL_GATE_MISSING'}
@{status='PASS';checks=@('official_target4_limit5_scope_and_source_manifest','10kmh_rejected','approval_gate_present');count=3;actual='NOT_RUN';dispatches=0;claims=0;approval_files=0}|ConvertTo-Json -Depth 4|Set-Content -LiteralPath $Evidence -Encoding utf8
'F01 entry validator: 3 PASS; actual/dispatch/claim 0'
