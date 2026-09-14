"""Recompute M1 criteria from measured samples; never pass empty data."""
import math
from .metrics import mean_absolute_error,root_mean_square_error


def evaluate(samples,cruise_speed,offset=0):
    if not samples:return {'pass':False,'reason':'empty_samples'}
    cruise=[s for s in samples if s['elapsed_s']>=5 and abs(s['target_speed_mps']-cruise_speed)<1e-6]
    tail=samples[-20:]
    stopped=len(tail)==20 and all(abs(s['remaining_m'])<=1 and s['endpoint_distance_m']<=1 and s['speed_mps']<=.2 for s in tail)
    errors=[s['cross_track_m'] for s in samples]
    cruise_mae=mean_absolute_error(s['speed_mps']-s['target_speed_mps'] for s in cruise)
    rmse=root_mean_square_error(errors)
    recovery=offset==0
    if offset:
        for i,s in enumerate(samples):
            if s['elapsed_s']>5:break
            window=samples[i:i+20]
            if len(window)==20 and all(abs(x['cross_track_m'])<=.25 for x in window):
                recovery=True
                break
    checks={'endpoint_stop':stopped,'cross_track_rmse':rmse<=.5,
            'cross_track_max':max(abs(e) for e in errors)<=1,
            'lane_footprint':min(s['lane_margin_m'] for s in samples)>=0,
            'speed_mae':cruise_mae is not None and cruise_mae<=.5,
            'cruise_samples':len(cruise)>=100,
            'speed_peak':max(s['speed_mps'] for s in samples)<=cruise_speed+.8,
            'frames':all(b['frame']==a['frame']+1 and b['input_frame']==a['frame'] for a,b in zip(samples,samples[1:])),
            'recovery':recovery}
    return {'pass':all(checks.values()),'checks':checks,'sample_count':len(samples),
            'cruise_sample_count':len(cruise),'cruise_speed_mae_mps':cruise_mae,
            'cross_track_rmse_m':rmse,'cross_track_max_m':max(abs(e) for e in errors),
            'min_lane_margin_m':min(s['lane_margin_m'] for s in samples),
            'peak_speed_mps':max(s['speed_mps'] for s in samples),
            'final_speed_mps':samples[-1]['speed_mps'],'remaining_m':samples[-1]['remaining_m'],
            'endpoint_distance_m':samples[-1]['endpoint_distance_m'],'simulation_seconds':samples[-1]['elapsed_s']}
