#!/usr/bin/env python3
"""sparkline - Terminal sparkline charts."""
import argparse, sys

TICKS = "▁▂▃▄▅▆▇█"

def sparkline(values):
    if not values: return ""
    mn, mx = min(values), max(values)
    if mn == mx: return TICKS[4] * len(values)
    return "".join(TICKS[min(int((v-mn)/(mx-mn)*7), 7)] for v in values)

def bar_chart(values, labels=None, width=40):
    mx = max(values) if values else 1
    for i, v in enumerate(values):
        label = labels[i] if labels and i < len(labels) else str(i)
        bar = "█" * int(v / mx * width)
        print(f"{label:>10s} │{bar} {v}")

def main():
    p = argparse.ArgumentParser(description="Sparkline charts")
    p.add_argument("values", nargs="*", type=float)
    p.add_argument("-f", "--file", help="Read values from file")
    p.add_argument("--bar", action="store_true")
    p.add_argument("-l", "--labels", nargs="*")
    args = p.parse_args()
    if args.file:
        values = [float(x) for x in open(args.file).read().split()]
    elif args.values:
        values = args.values
    else:
        values = [float(x) for x in sys.stdin.read().split()]
    if args.bar:
        bar_chart(values, args.labels)
    else:
        print(sparkline(values))
        print(f"min={min(values):.1f} max={max(values):.1f} avg={sum(values)/len(values):.1f}")

if __name__ == "__main__":
    main()
