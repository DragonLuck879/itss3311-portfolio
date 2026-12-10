# FILE HEADER
# =========================================================
# ITSS 3311 - Assignment 6: Hero Builder Part 2
# Student Name: Mrinal Kandhalu
# Date: October 10, 2026
# File: hero_builder_part2.py
#
# Description:
# Extends A5's Hero Builder with regex-validated input and
# file-based save/load for a single hero.
# Uses: regex (re), file I/O (open), functions from A5
# =========================================================
import re
import random

# =========================================================
# Functions brought forward from Assignment 5
# =========================================================

# Step 1 from A5: create_hero()
# Creates a hero with a required name and an optional role that defaults to "Warrior".
def create_hero(name, role="Warrior"):
    # Return a formatted character description string without printing internally,
    # keeping the function decoupled from presentation.
    return f"{name} the {role}"


# Step 2 from A5: roll_damage()
# Calculates weapon damage using a random roll (1-10) plus an optional bonus defaulting to 0.
def roll_damage(weapon, bonus=0):
    # Roll a random base damage between 1 and 10
    base = random.randint(1, 10)
    # Compute total damage and return both the numeric total and a description string
    # so the caller can use the total for game mechanics or print the message.
    total = base + bonus
    return total, f"{weapon} deals {base} + {bonus} bonus = {total} damage!"


# Step 3 from A5: level_up()
# Determines character progression based on current level and XP earned (defaulting to 50 XP).
def level_up(current_level, xp_earned=50):
    # Calculate required XP threshold, which scales with current level (current_level * 100)
    xp_needed = current_level * 100
    # Advance to the next level if earned XP meets or exceeds the threshold;
    # otherwise, maintain the current level.
    if xp_earned >= xp_needed:
        return current_level + 1
    else:
        return current_level


# =========================================================
# Step 1: Validation Functions
# =========================================================

# Checks a name using regex: letters and spaces only.
# Pattern [A-Za-z ]+ ensures one or more alphabetic characters or spaces.
def is_valid_name(name):
    return bool(re.fullmatch(r"[A-Za-z ]+", name))


# Checks a hero ID using regex: must be exactly 3 letters followed by 3 digits.
# Pattern [A-Za-z]{3}\d{3} enforces the 3-letter, 3-digit format (e.g., ZAR123).
def is_valid_id(code):
    return bool(re.fullmatch(r"[A-Za-z]{3}\d{3}", code))


# Checks an email address using regex: standard format something@something.something.
# Matches valid username characters, @ symbol, domain name, and domain extension.
def is_valid_email(email):
    return bool(re.fullmatch(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]+", email))


# =========================================================
# Step 4: Load on Startup
# =========================================================
# Before creating a new hero, check for a saved hero in hero_save.txt.
# If the file does not exist, catch FileNotFoundError and proceed to creation.
loaded = False
try:
    with open("hero_save.txt", "r") as f:
        line = f.read().strip()
    choice = input("Saved hero found. Load it? (Y/N): ")
    if choice.strip().upper() == "Y":
        # Split the comma-separated line (name, role, hero_id, email)
        # and print a welcome-back message using the pieces
        name, role, hero_id, email = line.split(",")
        print(f"Welcome back, {name} the {role}! (ID: {hero_id}, Email: {email})")
        loaded = True
except FileNotFoundError:
    print("No saved hero found. Let's create one!")

# Only ask for a new hero if loaded is still False
if not loaded:
    # =====================================================
    # Step 2: Collect and Validate Hero Info
    # =====================================================
    # Ask for a name; loop until valid
    name = input("Enter hero name: ")
    while not is_valid_name(name):
        print("Invalid name -- letters and spaces only. Try again.")
        name = input("Enter hero name: ")

    # Repeat validation loop for hero ID (3 letters + 3 digits)
    hero_id = input("Enter hero ID (3 letters + 3 digits, e.g. ZAR123): ")
    while not is_valid_id(hero_id):
        print("Invalid ID -- 3 letters followed by 3 digits. Try again.")
        hero_id = input("Enter hero ID (3 letters + 3 digits, e.g. ZAR123): ")

    # Repeat validation loop for guild email
    email = input("Enter guild email: ")
    while not is_valid_email(email):
        print("Invalid email format -- must be something@something.something. Try again.")
        email = input("Enter guild email: ")

    # =====================================================
    # Step 3: Create, Save, and Report
    # =====================================================
    # Call create_hero() with the validated name (default role is Warrior)
    role = "Warrior"
    hero_desc = create_hero(name, role)
    description = f"{hero_desc} has entered the realm!"
    print(description)

    # Write name, role, hero_id, and email separated by commas to hero_save.txt
    with open("hero_save.txt", "w") as f:
        f.write(f"{name},{role},{hero_id},{email}")
    print("Hero saved!")
