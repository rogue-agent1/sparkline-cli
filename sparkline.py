#!/usr/bin/env python3
"""sparkline - Generate sparkline charts from numbers. Zero deps."""
import sys
TICKS = "▁▂▃▄▅▆▇█"
def spark(numbers):
    mn, mx = min(numbers), max(numbers)
    rng = mx - mn or 1
    return "".join(TICKS[min(int((n-mn)/rng*(len(TICKS)-1)), len(TICKS)-1)] for n in numbers)
def main():
    if len(sys.argv) > 1:
        nums = [float(x) for x in sys.argv[1:]]
    else:
        nums = [float(l.strip()) for l in sys.stdin if l.strip()]
    print(spark(nums))
    print(f"min={min(nums):.1f} max={max(nums):.1f} avg={sum(nums)/len(nums):.1f}")
if __name__ == "__main__": main()
