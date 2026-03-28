#!/usr/bin/env python3
"""Terminal sparkline charts."""
import sys

TICKS = '▁▂▃▄▅▆▇█'

def sparkline(values):
    if not values: return ''
    mn, mx = min(values), max(values)
    rng = mx - mn or 1
    return ''.join(TICKS[min(int((v-mn)/rng * (len(TICKS)-1)), len(TICKS)-1)] for v in values)

def bar_chart(labels, values, width=40):
    mx = max(values) or 1
    for label, val in zip(labels, values):
        bar_len = int(val / mx * width)
        print(f"  {label:>12} {'█' * bar_len} {val}")

if __name__ == '__main__':
    if sys.argv[1:] and sys.argv[1] == '--bar':
        pairs = [a.split('=') for a in sys.argv[2:]]
        labels = [p[0] for p in pairs]
        values = [float(p[1]) for p in pairs]
        bar_chart(labels, values)
    else:
        if len(sys.argv) > 1:
            values = list(map(float, sys.argv[1].split(',')))
        else:
            values = list(map(float, sys.stdin.read().split()))
        line = sparkline(values)
        print(line)
        print(f"Min: {min(values):.2f}  Max: {max(values):.2f}  Avg: {sum(values)/len(values):.2f}")
