"""Greedy 15-minute EV charging scheduler using synthetic arrivals and needs."""
from dataclasses import dataclass
@dataclass
class Vehicle:
    name:str; need_kwh:float; departure_slot:int; max_kw:float

VEHICLES=[Vehicle("EV-A",18,16,11),Vehicle("EV-B",24,24,7),Vehicle("EV-C",10,12,11),Vehicle("EV-D",30,32,7)]

def schedule(vehicles, site_limit_kw=22, slots=32, step_h=.25):
    remaining={v.name:v.need_kwh for v in vehicles}; plan={v.name:[] for v in vehicles}
    for slot in range(slots):
        available=site_limit_kw
        # earliest departure first to favor urgent sessions
        for v in sorted(vehicles,key=lambda x:x.departure_slot):
            power=min(v.max_kw,available,remaining[v.name]/step_h) if slot<v.departure_slot else 0
            plan[v.name].append(power); remaining[v.name]-=power*step_h; available-=power
    return plan,remaining

def main():
    plan,left=schedule(VEHICLES)
    for v in VEHICLES:
        energy=sum(plan[v.name])*.25
        print(f"{v.name}: {energy:.1f}/{v.need_kwh:.1f} kWh delivered; {left[v.name]:.1f} kWh unmet by departure")
    peak=max(sum(plan[v.name][s] for v in VEHICLES) for s in range(32))
    print(f"Site cap 22 kW; scheduled peak {peak:.1f} kW")
if __name__=="__main__":main()
