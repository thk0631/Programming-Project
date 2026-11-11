# Trial 01 — initial placement blocked before normal control

Run: `m4sr-live3-d4b09cb142814f8ba64c31f0ba64af2a`.

CONFIRMED: actual Town02 junction76 route/stop reference verification passed (467 Ego + 186 NPC samples; signal460 stop road11/lane−1/s61.34772872924807). The first physical placement check then rejected both bodies at frame115037, simulation263.73905600607395s.

The route began exactly at each actor's centre. `scenario_intersection_scene.project()` clamps to finite line segments; rear body corners fell behind the first sample. Its distance therefore contained longitudinal endpoint distance as well as lateral distance. Ego minimum margin −0.618781101m and NPC −0.618776220m failed the existing ≥0 condition. Heading error was only −0.000005222rad / +0.000006691rad. This is a route-coverage design defect, not evidence that the cars were facing the wrong way or that the lane-width threshold should be relaxed.

Repair before separately authorized trial02: retain both actual spawn poses, extend each static route 3m upstream using 12 real road samples from the saved official Town02 XODR, and shift all route-progress references consistently. Replay of exactly the saved physical vertices yields Ego margin1.081617587m and NPC1.081638870m. Lateral violation checks remain intact. The real map will verify these samples again before the next trial. No extrapolated road, threshold relaxation, changed signal, or GT-as-sensor input was used.

A secondary finalization defect accessed `loop.cruise_release` when construction had failed and `loop` was None. The trial02 code uses the existing empty-result semantics for a missing loop. Original stderr/result.json are unchanged. The original top-level WEATHER_NOT_VERIFIED classification is retained; the earliest cause is the ARM_FAILURE/placement rejection above, before weather verification and Controller startup.

Normal requests/step/consume/apply/readback/ACK: 0. Two full-brake API applications occurred (preparation and latched emergency); no positive throttle, no completed normal driving. Spawn-time 3D speeds include settling motion and are not 0→20km/h driving evidence.

Cleanup: worker exit0; remote core not created; phase/context closed; new actors0; World restoration verified; server exit0 without force; owned ports/processes0. UAC Apply/Restore both exit0 and independent RESTORED_READBACK_PASS. Holder STOP exit0; immediate Ubuntu Running, later independent query Stopped. Trial wrapper exit1 correctly reports the failed session. This run is NOT_PASSED and its authorization is spent.

Source checkpoints BEFORE_READY and AFTER_RESOURCE_CLOSE both PASS. Executed sources/helpers are in this trial's pre-execution snapshots. The repaired sources are a separate trial02 version and must never replace trial01's executed files.
