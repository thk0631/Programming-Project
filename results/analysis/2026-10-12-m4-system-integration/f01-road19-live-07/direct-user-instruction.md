# New F01 road19 low-confidence filtering trial

The current user requested preserving all prior sources/results and implementing the opt-in pedestrian_last_valid_4s_v1 experiment: exclude NEW person candidates with confidence below 0.5 only when unlinked to previously adopted person hypotheses. Preserve trusted last valid positions, linked unresolved risks, physical Depth obstacle braking, valid current path space, physical 1s stop, continuous 4 simulation seconds without trusted detection, and 0.5s clearance. Confidence is not ground-truth identity. The static last-position assumption remains experimental.

Town02 road19/lane-1 s3..83, 80m, crossing at 44m; Ego1/walker1; target20km/h and25km/h caution; existing RGB/Radar/Depth, DDS, single Controller and SR tick/apply. Normal/Abort0.2s and guard0.05s unchanged. Observe through destination evaluation, maximum60 simulation seconds. Q/Ctrl+C requests owned braking and cleanup. One trial only, no automatic retry and no static camera observation program.

This request authorizes OFFLINE preparation only. No prior run, approval or command is reused. The operator must run the new PowerShell entry, pass fresh read-only process/ports/disk/WSL/firewall/WER/source gates, and type OBSERVE. UAC APPLY before driving and UAC RESTORE after driving require separate direct operator confirmations. Keep the console open until independent firewall/WER readback. Missing Restore is not PASS; recovery must be restoration-only without a driving retry. Native server failure must preserve the original error separately from unavailable actor/world cleanup verification.

Offline saved-input replay is counterfactual, synthetic dynamics/bus are not actual CARLA/DDS proof. No actual CARLA/WSL/UAC has been started by this development task.
