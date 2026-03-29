import sys, argparse

TICKS = "▁▂▃▄▅▆▇█"

def sparkline(values, width=0):
    if not values: return ""
    mn, mx = min(values), max(values)
    rng = mx - mn or 1
    if width and len(values) > width:
        step = len(values) / width
        values = [values[int(i * step)] for i in range(width)]
    return "".join(TICKS[min(int((v - mn) / rng * 7), 7)] for v in values)

def main():
    p = argparse.ArgumentParser(description="Sparkline chart generator")
    p.add_argument("values", nargs="*", type=float)
    p.add_argument("-w", "--width", type=int, default=0)
    p.add_argument("--stats", action="store_true")
    args = p.parse_args()
    vals = args.values or [float(x) for x in sys.stdin.read().split()]
    print(sparkline(vals, args.width))
    if args.stats:
        print(f"min={min(vals):.2f} max={max(vals):.2f} avg={sum(vals)/len(vals):.2f} n={len(vals)}")

if __name__ == "__main__":
    main()
