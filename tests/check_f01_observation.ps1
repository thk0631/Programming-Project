param([Parameter(Mandatory)][string]$Evidence)
$ErrorActionPreference='Stop'
. (Join-Path $PSScriptRoot 'check_f01_live_entry.ps1') -Evidence ($Evidence+'.formal.json')
$a.requested_speed_kmh=4
$o=[pscustomobject]@{version='diagnostic_observe_v1';window_s=[double]60;preparation_s=[double]5;violations='RECORD_CONTINUE';user_stop='debug-stop.json'}
$a|Add-Member -NotePropertyName observation_policy -NotePropertyValue $o
Assert-Live3Approval $a
$o.window_s=[double]61;$rejected=$false
try{Assert-Live3Approval $a}catch{if($_.Exception.Message -cne 'EXACT_F01_OBSERVATION_POLICY_REQUIRED'){throw};$rejected=$true}
if(-not $rejected){throw 'OBSERVATION_BUDGET_NOT_REJECTED'}
$o.window_s=[double]60;$a.phase_brake_profile='remote_prepared_endpoint_v1';$rejected=$false
try{Assert-Live3Approval $a}catch{if($_.Exception.Message -cne 'EXACT_F01_OBSERVATION_POLICY_REQUIRED'){throw};$rejected=$true}
if(-not $rejected){throw 'OBSERVATION_PROFILE_NOT_REJECTED'}
@{status='PASS';checks=@('explicit_observation_policy','window_change_rejected','wrong_profile_rejected');count=3;actual='NOT_RUN'}|ConvertTo-Json|Set-Content -LiteralPath $Evidence -Encoding utf8
'Observation validator: 3 PASS; actual 0'
