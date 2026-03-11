#!/usr/bin/env python3
"""Sparkline — inline bar charts from numbers."""
import sys
TICKS = "▁▂▃▄▅▆▇█"
def sparkline(numbers):
    if not numbers: return ""
    lo, hi = min(numbers), max(numbers)
    rng = hi - lo or 1
    return "".join(TICKS[min(len(TICKS)-1, int((n-lo)/rng * (len(TICKS)-1)))] for n in numbers)
if __name__ == "__main__":
    if len(sys.argv) > 1:
        nums = [float(x) for x in sys.argv[1:]]
    else:
        nums = [1,5,22,13,53,5,11,2,33,45,18,7]
    print(sparkline(nums))
    print(f"min={min(nums):.1f} max={max(nums):.1f} avg={sum(nums)/len(nums):.1f}")
