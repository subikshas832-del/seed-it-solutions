"""
Problem: Q0.18 - Format Float with Variable Precision
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-17
Language: python
"""

parts = input().split()
val = float(parts[0])
k = int(parts[1])
print(f"{val:.{k}f}")
