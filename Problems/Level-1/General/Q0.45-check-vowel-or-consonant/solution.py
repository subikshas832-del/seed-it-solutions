"""
Problem: Q0.45 - Check Vowel or Consonant
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-18
Language: python
"""

a = input().strip().lower()
if a=='a'or a=='e'or a=='i'or a=='o'or a=='u':
  print("Vowel")
else:
  print("Consonant")
