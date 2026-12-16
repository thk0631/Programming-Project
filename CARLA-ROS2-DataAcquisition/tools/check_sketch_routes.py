"""Offline station routing regression. Does not start the simulator."""
import contextlib
import io
import itertools
from pathlib import Path
import random
import numpy as np
import preview_alpha_visit as demo
from sketch_routes import CODES, schedule


def main():
    xml = Path(__file__).resolve().parents[1]/'maps/sketch_town_wide.xodr'
    town = demo.carla.Map('map',xml.read_text())
    roads = demo.vehicle_network(town)[0]
    labels = dict(demo.named_hangars(tuple(demo.placements(town))))
    rng = random.Random(57)
    cases = list(itertools.permutations(CODES,1))+list(itertools.permutations(CODES,2))
    cases += [tuple(rng.sample(CODES,k)) for k in range(3,9) for _ in range(8)]
    for group in ('A','D'):
        cases += list(itertools.permutations([k for k in CODES if k.startswith(group)]))
    for seed,codes in enumerate(cases):
        selected = [('알파 ' if k.startswith('A') else '델타 ')+k[1] for k in codes]
        with contextlib.redirect_stdout(io.StringIO()):
            traffic = demo.Traffic(labels,seed,'station',selected,tour=True)
            route,_,_,spans,visits,turns = schedule(town,roads,codes,demo.resample,traffic)
            assert len(visits)==len(codes)+1 and np.all(np.diff(visits)>0),codes
            assert turns==visits[:-1]
            landing = demo.Traffic(demo.parking_stops(tuple(demo.placements(town))),seed,'landing',selected,tour=True)
            lr,_,_,ls,lv,lt = schedule(town,roads,codes,demo.resample,landing)
            assert landing.scenario and traffic.scenario,codes
            active = {k for k,(_,t) in landing.tracks.items() if t is not None}|set(landing.movements)
            if landing.transit:
                assert landing.kind=='head-on' and landing.transit in ('E12','E23')
                assert landing.transit not in selected
                active.remove(landing.transit)
            if landing.kind=='delta-inbound':
                extra = landing.scenario[0]
                assert extra not in selected and extra in ('델타 2','델타 3'),codes
                assert active==set(selected)|{extra},codes
            else:
                assert active==set(selected),codes
            assert lt==lv[:-1] and len(lt)==len(codes)
            for sim,track,stops,outer in [(traffic,route,visits,spans),(landing,lr,lv,ls)]:
                assert bool(sim.crossings)==bool(outer)==any(k.startswith('D') for k in codes),codes
                assert (sim.slow_leg is not None)==bool(outer),codes
                if outer:
                    assert len(outer)%2==0 and sim.slow_leg in range(1,len(outer),2),codes
                    assert [d.leg for d in sim.crossings]==list(range(0,len(outer),2)),codes
                    for j,(a,b) in enumerate(outer):
                        mid=(a+b)//2
                        wp=town.get_waypoint(demo.carla.Location(*track[mid]),project_to_road=False)
                        expected=(1,2) if j%2==0 else (2,-2)
                        assert (wp.road_id,wp.lane_id)==expected,codes
                        f=wp.transform.get_forward_vector()
                        assert (track[mid+1]-track[mid])@[f.x,f.y]>.39,codes
                    for deer in sim.crossings:
                        a,b = outer[deer.leg]
                        assert a<deer.trigger<deer.crossing<b and deer.road=='B',codes
                        assert np.linalg.norm(track[deer.crossing]-deer.origin)<.3,codes
                for k,m in sim.movements.items():
                    assert 60<=m.gate<len(sim.tracks[k][0])-60
                    if k in sim.fixed:
                        assert stops[selected.index(k)]<sim.scenario[1]
                    gate = sim.tracks[k][0][m.gate]
                    if sim.kind=='delta-inbound':
                        # The background starts at the north exit, then crosses
                        # the actual service aisle between two requested stops.
                        assert any(a.startswith('델타 ') and b.startswith('델타 ') and
                                   min(a,b)<k<max(a,b) and sim.scenario[1]<stops[i] and
                                   np.linalg.norm(track[stops[i]:stops[i+1]]-gate,axis=1).min()<.5
                                   for i,(a,b) in enumerate(zip(selected,selected[1:]))),codes
                    else:
                        assert np.linalg.norm(track[sim.scenario[1]]-gate)<60,codes
            for n,code in enumerate(codes):
                for path,indices in [(route,visits),(lr,lv)]:
                    assert np.linalg.norm(path[indices[n]]-labels[selected[n]])<45,codes
            key,trigger,_ = traffic.scenario
            if traffic.kind=='rear':
                assert key.startswith('알파 '),codes
                assert any(code.startswith('A') and stop+5==trigger
                           for code,stop in zip(codes,turns)),codes
            if key in selected:
                assert visits[selected.index(key)] < trigger,codes
            if len(codes)==2 and all(k.startswith('D') for k in codes):
                row = route[visits[0]:visits[1]+1]
                assert np.ptp(row[:,0])<.01,codes
                assert np.all(np.diff(row[:,1]) * (1 if codes[1]>codes[0] else -1)>0),codes
            if codes==('D2','D3'):
                apron = route[route[:,0]<-242.5]
                assert apron[:,1].min()>labels['델타 1'][1]
                assert apron[:,1].max()<labels['델타 4'][1]
            if traffic.movements:
                continue
            if codes==('D2','D4'):
                assert key=='델타 3' and visits[0]<trigger<visits[1]
                assert turns==visits[:-1], 'unexpected detour'
            cross = traffic.tracks[key][0][traffic.crossing_gate]
            assert np.linalg.norm(route[trigger:]-cross,axis=1).min()<1.1,codes
            if codes==('D2','D4'):
                assert np.linalg.norm(route[trigger:visits[1]]-cross,axis=1).min()<.5
    print(len(cases),'station and landing pairs with requested stops only')


if __name__=='__main__':
    main()
