# A5 — Hero Builder

## What It Does
This Python program is an interactive character toolkit built around modular functions (`create_hero`, `roll_damage`, and `level_up`). Each function uses default parameters and returns calculated values to a main menu loop so players can generate heroes, simulate damage rolls, and track XP progression repeatedly.

## How to Run It
1. Download `hero_builder.py` from this folder.
2. Open a terminal in the same directory and run:
   python hero_builder.py

## Program Output
![Hero Builder Part 1 Running](screenshot.png)

## Career Map Reflection
**Prompt:** *Why do well designed functions return values instead of printing them?*

Well-designed functions return values instead of printing them so the output stays decoupled from the console and can be reused by other parts of a program. Just like modern REST APIs or payment services return structured data rather than formatting it for a single screen, returning values lets the caller store, test, or pass results into another function. If a function only prints text, no other logic in the application can capture or act on that calculation.

## AI & Outside Code Disclosure
I wrote this code independently using ITSS 3311 lecture notes and assignment guidelines.