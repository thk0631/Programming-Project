"""One capture-free 20 km/h recovery trial; not a final N1 run."""
import argparse
import json
from pathlib import Path
import sys
import traceback

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'src'))
from autonomy.adapters.m1_session_adapter import SessionObserver, validate_snapshot, compare_snapshots, now


def save(path, value):
    temporary = path.with_name(path.name + '.tmp')
    temporary.write_text(json.dumps(value, indent=2, allow_nan=False), encoding='utf-8')
    temporary.replace(path)


def execute(host, output, *, observer=None, runner=None):
    output = Path(output)
    if not host.strip():
        raise ValueError('Explicit host required')
    output.mkdir(parents=True, exist_ok=False)
    observer = observer if observer is not None else SessionObserver()
    record = dict(scope='DIRECT_PATH_RECOVERY_NOT_N1', status='FAIL', host=host,
                  speed_kmh=20, offset_m=0, capture=False, started_at=now(),
                  drive_attempts=0, last_successful_stage='output_created', errors=[])
    stage = 'config'
    try:
        config = json.loads((ROOT / 'config/m1_route.json').read_text(encoding='utf-8'))
        if (config['map'] != 'Town02' or config['map_route_verified'] is not True
                or config['dt'] != .05 or config['initial_speed_mps'] != 0
                or abs(config['cruise_speed_mps'] - 20/3.6) > 1e-12):
            raise ValueError('Recovery requires the existing 20 km/h Town02 configuration')
        record['last_successful_stage'] = stage
        stage = 'town02_preparation'
        record['before'] = observer.snapshot(host, prepare_town02=True)
        validate_snapshot(record['before'])
        save(output / 'before.json', record['before'])
        record['last_successful_stage'] = stage
        stage = 'drive'
        if runner is None:
            from autonomy.runner import run
            runner = run
        record['drive_attempts'] = 1
        save(output / 'started.json', record)
        result = runner(config, output / 'run', host, 20/3.6, 0, None, False)
        record['run_status'] = result['status']
        stage = 'run_result'
        stored = json.loads((output / 'run/result.json').read_text(encoding='utf-8'))
        if stored != result:
            raise ValueError('Saved run result differs from returned result')
        record['evaluation'] = stored.get('evaluation')
        record['cleanup'] = stored.get('cleanup')
        record['collisions'] = stored.get('collisions')
        if (stored['status'] != 'PASS' or stored['evaluation']['pass'] is not True
                or stored['errors'] or stored['collisions'] or stored['cleanup']['ok'] is not True
                or stored['cleanup']['collision_query_ok'] is not True
                or stored['environment']['collision_listening'] is not True
                or stored['collision_sensor_proof']['status'] != 'PASS'
                or stored['sample_count'] <= 0 or stored['capture'] is not False
                or stored['offset_m'] != 0 or stored['cruise_speed_mps'] != 20/3.6):
            raise ValueError('Run evaluation, evidence or cleanup failed')
        record['last_successful_stage'] = stage
        stage = 'restoration'
        record['after'] = observer.snapshot(host)
        record['restoration'] = compare_snapshots(record['before'], record['after'])
        if record['restoration']['ok'] is not True:
            raise ValueError('Town02 restoration mismatch')
        record['last_successful_stage'] = stage
        record['status'] = 'PASS'
    except (Exception, KeyboardInterrupt) as exc:
        record['errors'].append(dict(stage=stage, type=type(exc).__name__,
                                     message=str(exc), traceback=traceback.format_exc()))
    finally:
        record['observation_events'] = observer.events
        record['finished_at'] = now()
        try:
            save(output / 'recovery-result.json', record)
        except Exception as exc:
            record['status'] = 'FAIL'
            record['errors'].append(dict(stage='recovery_save', type=type(exc).__name__, message=str(exc)))
            print(json.dumps(record, allow_nan=False), file=sys.stderr)
    return record


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--host', required=True)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    try:
        result = execute(args.host, args.output)
    except Exception as exc:
        print(f'Recovery blocked: {type(exc).__name__}: {exc}', file=sys.stderr)
        return 1
    print(json.dumps(result, allow_nan=False))
    return 0 if result['status'] == 'PASS' else 1


if __name__ == '__main__':
    raise SystemExit(main())
