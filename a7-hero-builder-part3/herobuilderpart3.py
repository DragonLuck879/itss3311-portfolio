# =========================================================
# ITSS 3311 - Assignment 7: Hero Builder Part 3
# Student Name: Mrinal Kandhalu
# Date: 11/04/2026
# File: hero_builder_part3.py
#
# Description:
# Crash-proofing Hero Builder using try/except blocks and
# internal assert checks, and verifying edge cases with test functions.
#
# DEBUG NOTE:
# - Bug hit: When testing the negative total in test_average_negative_total,
#   putting 'assert False' inside the try block made the test always pass
#   because my own except caught the AssertionError before it failed.
# - How I found it: I remembered learning in a lecture that catching
#   AssertionError inside the try will catch your own test asserts.
# - How I fixed it: Used a boolean flag (raised = False) and flipped it
#   to True inside the except AssertionError block, then asserted the flag outside.
# =========================================================

import random

SAVE_FILE = "hero_save.txt"


# --- Functions from A5 ---

def roll_damage(weapon, bonus):
    # Internal developer logic check (bad code bug -> assert)
    assert bonus >= 0, "Bonus can't be negative"
    
    base_dmg = random.randint(1, 10)
    total_dmg = base_dmg + bonus
    msg = f"{weapon} deals {base_dmg} + {bonus} bonus = {total_dmg} damage!"
    return total_dmg, msg


def level_up(current_level, xp):
    # 100 XP per level gained
    return current_level + (xp // 100)


# --- Input Validation ---

def get_level():
    # Keep looping until valid 1-20 integer is entered
    # Exception handling used here because user input should never use assert
    while True:
        try:
            level = int(input("Enter hero level (1-20): "))
            if level < 1 or level > 20:
                raise ValueError
            return level
        except ValueError:
            print("Invalid level. Enter a whole number from 1 to 20.")


def get_rounds():
    # 0 is allowed (hero fled), but negative numbers are rejected
    while True:
        try:
            rounds = int(input("Rounds fought (0 if the hero fled): "))
            if rounds < 0:
                raise ValueError
            return rounds
        except ValueError:
            print("Invalid rounds. Enter a whole number, 0 or more.")


# --- Damage Calculation ---

def average_damage(total, rounds):
    # Bugs in internal game math get assert, actual zero division gets try/except
    assert total >= 0, "Total damage can't be negative"
    try:
        return total / rounds
    except ZeroDivisionError:
        return 0


# --- File I/O ---

def load_hero(filename):
    hero = None
    try:
        with open(filename, "r") as f:
            line = f.read().strip()
        # Unpacks data; raises ValueError if file is corrupted/missing fields
        name, role, hero_id, email = line.split(",")
    except FileNotFoundError:
        print("No saved hero found. Using a guest hero.")
    except ValueError:
        print("Save file is damaged. Using a guest hero.")
    else:
        hero = {"name": name, "role": role}
    finally:
        print("Guild records check complete.")
    return hero


# --- Battle & Reporting ---

def run_battle(weapon, bonus, rounds):
    total = 0
    for n in range(1, rounds + 1):
        damage, message = roll_damage(weapon, bonus)
        print(f"Round {n}: {message}")
        total += damage
    return total


def print_report(hero, level, rounds, total, average, new_level):
    print()
    print("===== BATTLE REPORT =====")
    print(f"Hero: {hero['name']} the {hero['role']}")
    print(f"Level: {level}")
    print(f"Rounds fought: {rounds}")
    print(f"Total damage: {total}")
    print(f"Average damage per round: {average:.1f}")
    if new_level > level:
        print(f"LEVEL UP! {hero['name']} is now level {new_level}!")
    print("=========================")


# --- Unit Tests ---

def test_average_normal():
    assert average_damage(30, 3) == 10


def test_average_zero_rounds():
    assert average_damage(25, 0) == 0


def test_average_negative_total():
    raised = False
    try:
        average_damage(-5, 2)
    except AssertionError:
        raised = True
    assert raised, "Negative total should have raised AssertionError"


def test_level_up():
    assert level_up(1, 100) == 2   # exact XP boundary
    assert level_up(1, 50) == 1    # under threshold


def run_tests():
    test_average_normal()
    test_average_zero_rounds()
    test_average_negative_total()
    test_level_up()
    print("All tests passed!")


# --- Main ---

def main():
    run_tests()
    print("\nWelcome to Hero Builder Part 3: Battle Report!")
    
    hero = load_hero(SAVE_FILE)
    if hero is None:
        hero = {"name": "Guest", "role": "Warrior"}
        
    level = get_level()
    rounds = get_rounds()
    bonus = level // 5
    
    total = run_battle("Sword", bonus, rounds)
    average = average_damage(total, rounds)
    new_level = level_up(level, total * 10)
    
    print_report(hero, level, rounds, total, average, new_level)


if __name__ == "__main__":
    main()