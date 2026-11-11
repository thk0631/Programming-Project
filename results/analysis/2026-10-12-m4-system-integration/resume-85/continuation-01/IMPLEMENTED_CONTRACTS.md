# R85 continuation-01 implemented connection and evidence scope

## Scenario and ownership

An isolated `intersection_driving_v1` / `INTERSECTION_DRIVING` branch extends the existing direct/R84 runtime without changing their profiles. Town02 junction76 has a long road11/lane−1 approach, a left-turn connector99 and road7/lane+1 exit; the NPC goes straight road7/lane−1 → connector93 → road8/lane−1. Static road and signal references are checked against actual CARLA before controller activation. Signal460 belongs to the Ego approach; it is observed with RGB. Signal state is never forced. ScenarioRunner remains sole tick and NPC movement owner. The NPC starts only after sensor-measured 20km/h reach and at least 2s in the 18–22.5km/h cruise band plus current RGB green. It uses its existing longitudinal controller, does not yield to Ego, and parks only after its rear clears the junction.

Trial01's route started at vehicle centres and incorrectly clipped rear corners. Trial02 extends the real route 3m behind unchanged spawns. All progress references and the serialized route hash shift consistently; the physical stop line, intersection, actors and crossing path stay fixed. Both executed versions are preserved separately.

## Sensor-to-remote-control path

`scenario_sensors.BorrowedSensorLease` / `FrontPipeline` → existing RGB/Radar feature packet + `BoundedObjectProducer` + route depth + RGB signal → versioned ScenarioDrivingRequest → existing actual DDS peer/core → one ScenarioCoreBridge → existing Behavior/Baseline Controller.step → bound proposal → existing guarded application → next ScenarioRunner frame readback → phase ACK. No SR-generated positive throttle substitutes for the remote proposal. No extra tick, queued request, automatic retry or direct fallback is added.

The new schema is `autonomy.scenario.intersection_driving.v1`. Earlier v1–v5 schemas are retained. Identity/source/frame/time, current observation age0.1s, one outstanding request, one step/consume, strict cycle0.2s / Abort0.2s / guard0.05s stay in force. Only this explicitly authorized driving profile permits the matched remote positive throttle.

## What full-object evidence means

RGB box association uses positive Radar surface supports lying inside the static forward-only NPC route. At least 3 supports, unclipped RGB box, bounded body support spread, stable binding, consecutive measurements and feasible motion are required. Overlapping duplicate boxes without their own Radar points do not erase the positively supported measurement; an independent ambiguous object blocks the inference.

Surface centroid motion is not called whole-vehicle Cartesian velocity. A static MKZ diameter bound5.6m (verified against actual body size before arm), projection uncertainty0.25m, measured support interval, and explicit forward-only route/speed bound produce a conservative whole-body interval. Whole-body exit requires the **rear lower bound** beyond the conflict exit. Missing boxes, missing points and identity loss never prove clearance. A prior unresolved identity keeps the yield latch; 3 newly measured frames and0.15s clearance confirmation are required. Global coverage remains false/free_spaceNone.

This prior is limited to the controlled one-NPC scenario. It does not certify general traffic or arbitrary turns/reversals. Saved R84 replay produced29 bounded-track frames but no whole-body exit proof; that replay is not an R85 actual success.

## Depth, signal and speed

Depth is retained for the visible near-path volume and measured floor calibration. The4.5m observed depth prefix is neither a claim about RGB/Radar maximum range nor a certificate for the entire high-speed stopping distance. A controlled upstream approach can use static road/stop geometry plus current near-path evidence and current RGB/Radar risk. Unknown/red RGB constrains stopping at the real stop line. Clearance requires object evidence, not empty detection. Curved junction traversal is capped at2m/s and transitions to cruise afterwards.

The2m/s² braking deceleration remains a design assumption, not measured20km/h braking performance. The broader35km/h envelope remains a design calculation. No35km/h actual PASS is claimed or enabled by the20km/h trial approval.

## Evaluation

One-run success requires zero-speed start, actual20km/h and cruise≥2s, current RGB green, moving/no-yield NPC, sensor risk after its release, actual remote deceleration/yield, NPC first traversal, sensor whole-body clearance, remote resume, full Ego passage and post-junction cruise≥2s, no safety/deadline faults, and independent cleanup. Evaluation Ground Truth records speed, geometry, collision/gap, signal and full-body passage; it never becomes the sensor input to the core. Partial or absent stages remain NOT_RUN/NOT_PASSED.

Offline production-path doubles demonstrate12 step/consume/apply/readback and36ACK through the actual adapters. They do not prove actual DDS or CARLA motion. First focused set57 uniquePASS; after trial01, two new measured-footprint regression cases plus four affected checks PASS. First failures and fixture/codec corrections are retained. No whole-repository regression was repeated.
