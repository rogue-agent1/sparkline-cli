#!/usr/bin/env python3
"""sparkline - Generate unicode sparkline charts from numbers."""
import sys

BLOCKS = '▁▂▃▄▅▆▇█'

def spark(values):
    if not values: return ''
    mn, mx = min(values), max(values)
    rng = mx - mn or 1
    return ''.join(BLOCKS[min(int((v-mn)/rng * 7), 7)] for v in values)

def main():
    args = sys.argv[1:]
    if not args or '-h' in args:
        print("Usage: sparkline.py N1 N2 N3... or pipe numbers"); return
    if args[0] == '-':
        values = [float(x) for line in sys.stdin for x in line.split() if x]
    else:
        values = []
        for a in args:
            try: values.append(float(a))
            except: pass
    if not values: return
    chart = spark(values)
    mn, mx, avg = min(values), max(values), sum(values)/len(values)
    print(f"{chart}")
    print(f"min: {mn:.1f}  max: {mx:.1f}  avg: {avg:.1f}  n: {len(values)}")

if __name__ == '__main__': main()
