#!/usr/bin/env python3
"""Sparkline — inline charts from numeric data."""
import sys
CHARS="▁▂▃▄▅▆▇█"
def sparkline(values):
    if not values: return ""
    mn,mx=min(values),max(values); rng=mx-mn or 1
    return "".join(CHARS[min(len(CHARS)-1,int((v-mn)/rng*(len(CHARS)-1)))] for v in values)
def bar_chart(labels, values, width=40):
    mx=max(values) or 1
    for label, val in zip(labels, values):
        bar="█"*int(val/mx*width); print(f"  {label:>15} {bar} {val}")
def cli():
    if len(sys.argv)<2: print("Usage: sparkline 1 2 3 4 5 | sparkline --bar L1:V1 L2:V2"); sys.exit(1)
    if sys.argv[1]=="--bar":
        pairs=[a.split(":") for a in sys.argv[2:]]
        bar_chart([p[0] for p in pairs],[float(p[1]) for p in pairs])
    else:
        vals=[float(x) for x in sys.argv[1:]]
        print(f"  {sparkline(vals)}")
        print(f"  min={min(vals)} max={max(vals)} avg={sum(vals)/len(vals):.1f}")
if __name__=="__main__": cli()
