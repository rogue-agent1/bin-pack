#!/usr/bin/env python3
"""bin_pack - Bin packing: first-fit, best-fit, first-fit decreasing."""
import sys, json

def first_fit(items, bin_capacity):
    bins = []
    for item in items:
        placed = False
        for b in bins:
            if b["remaining"] >= item:
                b["items"].append(item); b["remaining"] -= item; placed = True; break
        if not placed:
            bins.append({"items": [item], "remaining": bin_capacity - item})
    return bins

def best_fit(items, bin_capacity):
    bins = []
    for item in items:
        best_idx = -1; best_rem = bin_capacity + 1
        for i, b in enumerate(bins):
            if b["remaining"] >= item and b["remaining"] - item < best_rem:
                best_idx = i; best_rem = b["remaining"] - item
        if best_idx >= 0:
            bins[best_idx]["items"].append(item); bins[best_idx]["remaining"] -= item
        else:
            bins.append({"items": [item], "remaining": bin_capacity - item})
    return bins

def first_fit_decreasing(items, bin_capacity):
    return first_fit(sorted(items, reverse=True), bin_capacity)

def report(name, bins, cap):
    used = sum(cap - b["remaining"] for b in bins)
    total = len(bins) * cap
    print(f"  {name}: {len(bins)} bins, utilization {used/total*100:.1f}%")

def main():
    items = [7, 5, 3, 8, 4, 2, 6, 1, 9, 3, 5, 7, 2, 4, 6]
    cap = 10
    print(f"Bin packing demo (cap={cap}, {len(items)} items)\n")
    for name, fn in [("First Fit", first_fit), ("Best Fit", best_fit), ("FFD", first_fit_decreasing)]:
        bins = fn(list(items), cap)
        report(name, bins, cap)
    # Lower bound
    lb = sum(items) / cap
    print(f"\n  Lower bound: {lb:.1f} bins")
    print(f"  Best result: {min(len(first_fit(items,cap)), len(best_fit(items,cap)), len(first_fit_decreasing(items,cap)))} bins")

if __name__ == "__main__":
    main()
