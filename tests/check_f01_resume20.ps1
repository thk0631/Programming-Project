param([Parameter(Mandatory)][string]$Evidence)
$ErrorActionPreference='Stop'
. (Join-Path $PSScriptRoot 'check_f01_live_entry.ps1') -Evidence ($Evidence+'.legacy.json')
$a.phase_brake_profile='remote_pedestrian_resume20_v1';$a.requested_speed_kmh=20
$a.PSObject.Properties.Remove('speed_limit_kmh')
foreach($entry in @{traffic_vehicles=1;traffic_walkers=1;monitor_required=$false;pedestrian_restart='SENSOR_CONFIRMED';spectator_policy='EGO_FOLLOW_5HZ';speed_caution_kmh=25;depth_sensor_required=$true}.GetEnumerator()){
 $a|Add-Member NoteProperty $entry.Key $entry.Value
}
$a|Add-Member NoteProperty observation_policy ([pscustomobject]@{version='diagnostic_observe_v1';window_s=[double]60;preparation_s=[double]5;violations='RECORD_CONTINUE';user_stop='debug-stop.json'})
foreach($key in @('initial_gap_min_m','initial_gap_max_m','final_gap_min_m','final_gap_max_m')){$a.criteria.$key=$null}
Assert-Live3Approval $a
$a.requested_speed_kmh=4;$rejected=$false
try{Assert-Live3Approval $a}catch{$rejected=$true}
if(-not $rejected){throw 'OLD_SPEED_ACCEPTED'}
$a.requested_speed_kmh=20;$a.monitor_required=$true;$rejected=$false
try{Assert-Live3Approval $a}catch{$rejected=$true}
if(-not $rejected){throw 'MONITOR_ACCEPTED'}
$a.monitor_required=$false
. ([scriptblock]::Create($read[0].Extent.Text))
foreach($entry in @{criteria_confirmed=$true;diagnostics_ready=$false;observation_ready=$true;observation_status='OFFLINE_FIXTURE';scenario='m4_town02_stationary_lead';host='172.29.80.1';port=2000;dt_s=.05;observation_s=18;lead_ready_timeout_s=2.}.GetEnumerator()){
 $a|Add-Member NoteProperty $entry.Key $entry.Value
}
# Read-Approval only, extracted from the official launcher. No dispatch,
# privilege request, WSL, process, port query or approval claim is invoked.
$a.execution_authorized=$true
$hostAddress='172.29.80.1'
$ApprovalPath=Join-Path ([IO.Path]::GetTempPath()) ('f01-resume20-offline-fixture-'+[guid]::NewGuid().ToString('N')+'.json')
try{
 $a|ConvertTo-Json -Depth 30|Set-Content -LiteralPath $ApprovalPath -Encoding utf8
 $validated=Read-Approval -BeforeDiagnostics
 if($validated.requested_speed_kmh -ne 20 -or $null -ne $validated.criteria.initial_gap_min_m){throw 'READ_APPROVAL_MISMATCH'}
}finally{Remove-Item -LiteralPath $ApprovalPath}
@{status='PASS';checks=@('official_resume20_single_actor_scope','old_speed_rejected','monitor_rejected','full_Read_Approval');count=4;actual='NOT_RUN';dispatches=0;claims=0}|ConvertTo-Json|Set-Content -LiteralPath $Evidence -Encoding utf8
'Resume20 official authority: 4 PASS; dispatch/claim 0'
