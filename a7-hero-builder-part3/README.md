# A7 — Hero Builder Part 3

## What It Does
This version hardens Hero Builder against runtime crashes using structured `try`, `except`, `else`, and `finally` blocks alongside custom `raise` checks for bad inputs, missing save files, and zero-round division edge cases. It also includes an automated `assert` test suite and a documented `DEBUG NOTE` verifying that every function handles edge cases reliably.

## How to Run It
1. Download `herobuilderpart3.py` from this folder.
2. Open a terminal in the same directory and run:
   python herobuilderpart3.py

## Program Output
![Hero Builder Part 3 Running](screenshot.png)

## Career Map Reflection
**Prompt:** *When should code raise an exception, and when should it use an assertion?*

Code should raise an exception (`raise` / `try-except`) to handle expected runtime problems caused by external factors—such as a user typing letters instead of a number or a save file missing from disk—so the application recovers gracefully without crashing. Assertions (`assert`), on the other hand, are internal sanity checks used during development and testing to catch programmer bugs and verify conditions that should never happen if the code is written properly. In production software, exceptions protect the live user experience while assertions act as automated tests inside CI/CD pipelines before code ships.

## AI & Outside Code Disclosure
I wrote this code using ITSS 3311 course materials and used AI assistance for debugging edge-case tests and refining debug note wording, verifying all assertions myself.