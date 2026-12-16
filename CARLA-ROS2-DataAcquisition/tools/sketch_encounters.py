"""Local traffic reservations. Only immutable geometry goes to the shuttle."""
from dataclasses import dataclass
import itertools
import json
from pathlib import Path
import random
from tempfile import NamedTemporaryFile

import numpy as np

SPECIAL = ('merge-shoulder','overtake','head-on','delta-inbound','delta-2','delta-3','deer')
KINDS = ('access', 'delayed', 'pause', 'consecutive', 'simultaneous', 'rear')


class EncounterHistory:
    """Share seen apron types between automatic full tours, across restarts."""
    def __init__(self, path):
        self.path = Path(path)
        try:
            data = json.loads(self.path.read_text(encoding='utf-8'))
        except FileNotFoundError:
            data = {'seen': [], 'last': None}
        if (not isinstance(data,dict) or not isinstance(data.get('seen'),list)
                or not all(isinstance(k,str) for k in data['seen'])
                or data.get('last') not in [None,*data['seen']]):
            raise ValueError(f'Invalid encounter history: {self.path}')
        self.seen = set(data['seen'])
        self.last = data.get('last')
        self.recorded = False

    def remaining(self, eligible):
        # Reset only the exhausted candidates. A detour through a smaller
        # candidate pool must not erase unrelated types from another route.
        available = eligible - self.seen
        if not available:
            self.seen.difference_update(eligible)
            available = eligible - {self.last} if len(eligible)>1 else eligible
            print('Apron cycle reset',flush=True)
        print('Apron choices', *sorted(available),flush=True)
        return available

    def record(self, traffic):
        # A cancelled preview before the encounter must not spend a draw.
        if self.recorded or not traffic.actual:
            return
        seen = self.seen | {traffic.kind}
        self.path.parent.mkdir(parents=True,exist_ok=True)
        with NamedTemporaryFile(mode='w',encoding='utf-8',dir=self.path.parent,
                                delete=False) as out:
            json.dump({'seen':sorted(seen),'last':traffic.kind},out)
            out.write('\n')
        Path(out.name).replace(self.path)
        self.seen, self.last = seen, traffic.kind
        self.recorded = True
        print('Apron recorded',traffic.kind,flush=True)


@dataclass(frozen=True)
class Movement:
    key: str
    gate: int
    rate: float
    delay: float = 0.
    pause: float = 0.
    trigger: int | None = None

    def index(self, elapsed):
        motion = max(0., elapsed-self.delay)*self.rate
        return int(motion if motion < self.gate else max(self.gate, motion-self.pause*self.rate))


def nearest(path, point):
    d = path-point
    return int(np.argmin(np.einsum('ij,ij->i',d,d)))


def special_options(selected, station):
    """Eligible mission legs only. A background arrival never adds a pickup."""
    # The first turn out of G always uses one of the two shared straights.
    # Keep the original A1 departure where available. Otherwise use through
    # traffic on the same taxiway without taking any aircraft out of a bay.
    from_a1 = station and selected[0]=='알파 2' and '알파 1' not in selected
    options = {'head-on': [(0,'알파 1' if from_a1 else None)]}
    if station:
        if '알파 1' not in selected:
            for i,(a,b) in enumerate(zip(selected,selected[1:])):
                if a=='알파 2' and b in ('알파 3','알파 4'):
                    options['overtake'] = [(i,'알파 1')]
        return options
    if len(selected)>1 and selected[0]=='알파 1' and selected[1] in ('알파 3','알파 4'):
        options['merge-shoulder'] = [(0,selected[1])]
    for i,(a,b) in enumerate(zip(selected,selected[1:])):
        if a.startswith('델타 ') and b.startswith('델타 '):
            lo,hi = sorted((int(a[-1]),int(b[-1])))
            for n in range(lo+1,hi):
                key = f'델타 {n}'
                if key not in selected:
                    options.setdefault('delta-inbound',[]).append((i,key))
    return options


def choose_special(traffic, section, *, allowed=None, has_regular=True):
    """Keep the standard draw independent of the special and outer-road draws."""
    requested = traffic.requested
    if requested=='auto' and section is not None:
        return None
    if requested!='auto' and requested not in SPECIAL:
        return None
    options = special_options(traffic.selected,traffic.station)
    if requested=='auto':
        if allowed is not None:
            options = {k:v for k,v in options.items() if k in allowed}
        rng = random.Random(f'{traffic.seed}:encounter')
        if not options or (rng.random()<.5 and has_regular):
            return None
        kind = rng.choice(list(options))
    else:
        kind = requested
    legs = options.get('delta-inbound' if kind.startswith('delta-') else kind,[])
    if kind in ('delta-2','delta-3'):
        legs = [(i,key) for i,key in legs if key.endswith(kind[-1])]
    if not legs:
        raise ValueError(f'{kind} unavailable on this route. Check mode, travel direction and unvisited bays.')
    i,key = random.Random(traffic.seed).choice(legs)
    return kind,i,key


def reserve(traffic,kind,trigger,moves):
    if not traffic.station:
        # Clear earlier inbound traffic before G reaches the junction.
        # Slots are 25 m apart. Release the queue together at 10 m/s.
        for key,(path,start) in traffic.tracks.items():
            if start is not None:
                traffic.tracks[key] = path,0.
    traffic.movements = {m.key:m for m in moves}
    traffic.crossing_gate = None
    traffic.kind = kind
    traffic.reserve(moves[0].key,trigger,moves[0].rate)
    for m in moves:
        traffic.tracks[m.key] = traffic.tracks[m.key][0],None
    print('Encounter plan',kind,trigger,*moves,flush=True)


def configure_special(traffic, mission, special):
    route,entry,_,outer,visits,_ = mission
    kind,i,key = special
    if kind=='head-on' and key is None:
        # Start the background movement at the common G junction entrance.
        # The longer turn to E23 needs more lead distance than the E12 turn.
        leg = route[entry:visits[0]]
        strip = np.flatnonzero((abs(leg[:,0]-203.)<6.) & (abs(leg[:,1]+21.)>=20.))
        if not len(strip):
            raise ValueError('No shared Alpha straight on the first leg')
        side = np.sign(leg[strip[0],1]+21.)
        start = entry
        key = traffic.stage_transit(side)
        gate = nearest(traffic.tracks[key][0],(203.,-21.+side*35.))
        moves = [Movement(key,gate,14.5)]
    elif kind in ('overtake','head-on'):
        start,rate = (visits[i]+5,16.8) if kind=='overtake' else (entry-37,14.5)
        gate = nearest(traffic.tracks[key][0],(203,-56))
        moves = [Movement(key,gate,rate)]
    elif kind=='merge-shoulder':
        first = traffic.selected[i]
        traffic.stage_arrivals((first,key))
        pivot = (203,-21)
        start = entry-53
        moves = [Movement(first,nearest(traffic.tracks[first][0],pivot),32.),
                 Movement(key,nearest(traffic.tracks[key][0],pivot),35.,trigger=visits[i]-3)]
    else:
        traffic.stage_arrivals((key,))
        path = traffic.tracks[key][0]
        # The taxi path is diagonal here. Use its actual intersection
        # with the shuttle aisle, not the centreline of the parking bay.
        gate = int(np.argmin(abs(path[:,0]+263.)))
        # Stage at the north exit of this visit group, even on a later trip.
        traffic.inbound_leg = max(j for j,(_,b) in enumerate(outer) if b<visits[i])
        start = outer[traffic.inbound_leg][1]
        first = int(np.searchsorted(visits,start))
        # Scale the established 42 s D1 -> D2 crossing by approach distance,
        # intermediate service stops and position along the row.
        approach = np.linalg.norm(np.diff(route[start:visits[first]+1],axis=0),axis=1).sum()
        along = np.linalg.norm(np.diff(route[visits[first]:visits[i]+1],axis=0),axis=1).sum()
        skipped = abs(int(traffic.selected[i][-1])-int(key[-1]))-1
        seconds = 42.+(approach-105.)/4.+along/2.7+3.*(i-first)+4.*skipped
        moves = [Movement(key,gate,gate/seconds)]
    reserve(traffic,kind,start,moves)


def configure(traffic, mission, preferred, *, history=None):
    """Use the first local entrance, or an already served bay on the way out."""
    route, entry, _, private, visits, _ = mission
    selected = traffic.selected
    alpha = selected[0].startswith('알파')
    group = selected[0].split()[0]
    paths = {k:p for k,(p,_) in traffic.tracks.items() if k.startswith(group)}
    pivot = (203,-21) if alpha else (-226,-21)
    trigger = entry-53 if alpha else private[0][1]-54
    choices = {}
    rng = random.Random(traffic.seed)
    roll = rng.random()
    if traffic.station:
        keys = [k for k in paths if k not in selected]
    else:
        # The last inbound movement in the queue crosses after earlier arrivals.
        arrivals = sorted((k for k in selected if k in paths),key=lambda k:traffic.tracks[k][1])
        keys = arrivals[-1:]
    gates = {k:nearest(p,pivot) for k,p in paths.items()}
    if keys:
        key = rng.choice(keys)
        for kind in ('access','delayed','pause'):
            choices[kind] = trigger, [Movement(key,gates[key],32 if not traffic.station else 22,
                                                5. if kind=='delayed' else 0.,
                                                6. if kind=='pause' else 0.)]
    if not traffic.station and len(arrivals)>=2:
        a,b = arrivals[-2:]
        # The two arrivals share the same approach, separated by nine seconds.
        delay = 9.-(gates[b]-gates[a])/32.
        choices['consecutive'] = trigger,[Movement(a,gates[a],32.),Movement(b,gates[b],32.,delay)]
    # Two outbound movements must clear the common taxiway in parking order.
    for a,b in itertools.combinations(keys,2):
        if paths[a][-1,1]>paths[b][-1,1]:
            a,b = b,a
        first = Movement(a,gates[a],26.)
        gap = 9.
        second_time = first.gate/first.rate+gap
        rate = max(16.,min(26.,gates[b]/second_time))
        delay = max(0.,second_time-gates[b]/rate)
        split = (int(a[-1])<=2) != (int(b[-1])<=2)
        for kind in ('consecutive','simultaneous'):
            if kind=='simultaneous' and (not split or delay>=first.gate/first.rate-4):
                continue
            second = Movement(b,gates[b],rate,delay if kind=='simultaneous' else max(delay,6.))
            # Verify spacing throughout the merge, including the final turn.
            ts = np.arange(0.,second.delay+len(paths[b])/rate+1,.2)
            def positions(move):
                p = paths[move.key]
                return p[np.clip(((ts-move.delay)*move.rate).astype(int),0,len(p)-1)]
            if np.linalg.norm(positions(first)-positions(second),axis=1).min()>20:
                choices[kind] = trigger,[first,second]
    if traffic.station:
        # Search all Alpha visits, including those following a Delta leg.
        alpha_paths = {k:p for k,(p,_) in traffic.tracks.items() if k.startswith('알파 ')}
        # Rear departure from a bay behind the shuttle. Check the full
        # braking envelope, including the inside of the return bend.
        for n,key in enumerate(selected):
            if key not in alpha_paths:
                continue
            i = visits[n]+5
            tangent = route[i+1]-route[i]
            for other,path in sorted(alpha_paths.items()):
                if other in selected and selected.index(other)>=n:
                    continue
                if (path[0]-route[i])@tangent>=0:
                    continue
                # The model behind the shuttle must reach a junction still ahead.
                junction = (203,-91 if int(other[-1])<=2 else 49)
                j = nearest(path,junction)
                if np.linalg.norm(route[i]-path[j])>48:
                    continue
                if np.min(np.linalg.norm(route[i:i+24,None]-path[None,::4],axis=2))<15:
                    continue
                end = min(len(route),i+350)
                if np.linalg.norm(route[i:end]-path[j],axis=1).min()<10:
                    choices.setdefault('rear',(i,[Movement(other,j,20.)]))
    requested = traffic.requested
    if not choices and not preferred:
        # All four bays assigned. On any later visit to this group a
        # previously served bay may now dispatch. Stay inside its junction.
        for key,path in paths.items():
            # Northern/southern pairs also share their branch junction.
            junction = (203,-91 if int(key[-1])<=2 else 49) if alpha else (-249,-21)
            j = nearest(path,junction)
            distances = np.linalg.norm(route-path[j],axis=1)
            served = visits[selected.index(key)]+5
            for i in np.flatnonzero((distances<46)&(distances>25)):
                if i<served or min(distances[i:i+140])>16:
                    continue
                if np.min(np.linalg.norm(route[i:i+24,None]-path[None,::4],axis=2))>15:
                    choices['access'] = i,[Movement(key,j,22.)]
                    break
            if choices:
                break
    if history is not None:
        eligible = set(choices) | set(special_options(selected,traffic.station))
        if preferred:
            eligible.add('crossing')
        allowed = history.remaining(eligible)
        choices = {k:v for k,v in choices.items() if k in allowed}
        preferred = preferred and 'crossing' in allowed
        special = choose_special(traffic,None,allowed=allowed,has_regular=bool(choices) or preferred)
        if special is not None:
            configure_special(traffic,mission,special)
            return
    if preferred and requested=='auto' and (roll>=.5 or not choices):
        return
    if requested!='auto' and requested not in choices:
        raise ValueError(f'{requested} unavailable on this route. Available: {", ".join(choices)}')
    if not choices:
        if preferred:
            return
        raise ValueError('No safe local traffic reservation')
    kind = rng.choice(list(choices)) if requested=='auto' else requested
    trigger,moves = choices[kind]
    reserve(traffic,kind,trigger,moves)
