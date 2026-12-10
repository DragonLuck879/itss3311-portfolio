# FILE HEADER
# =========================================================
# ITSS 3311 - Assignment 5: Hero Builder Toolkit
# Student Name: Mrinal Kandhalu
# Date: October 1, 2026
# File: hero_builder.py
#
# Description:
# A menu-driven RPG toolkit: create a hero, roll for damage,
# and level up. No recursion anywhere in this program.
# Uses: functions, parameters, default parameters, return values
# =========================================================
import random

# Step 1: create_hero()
# Creates a hero with a required name and an optional role that defaults to "Warrior".
def create_hero(name, role="Warrior"):
    # Return a formatted character description string without printing internally,
    # keeping the function decoupled from presentation.
    return f"{name} the {role}"

# Step 2: roll_damage()
# Calculates weapon damage using a random roll (1-10) plus an optional bonus defaulting to 0.
def roll_damage(weapon, bonus=0):
    # Roll a random base damage between 1 and 10
    base = random.randint(1, 10)

    # Compute total damage and return both the numeric total and a description string
    # so the caller can use the total for game mechanics or print the message.
    total = base + bonus
    return total, f"{weapon} deals {base} + {bonus} bonus = {total} damage!"

# Step 3: level_up()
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

# Step 4: The Menu Loop
# Continuously display options and process user actions until the player quits.
playing = True
while playing:
    print("1) Create a Hero")
    print("2) Roll for Damage")
    print("3) Level Up")
    print("Q) Quit")
    choice = input("Choose an option: ")

    if choice == "1":
        # Create Hero: Prompt for name and ask whether to use the default role or a custom role.
        name = input("Enter hero name: ")
        use_default = input("Use default role (Warrior)? (Y/N): ")
        if use_default.strip().upper() == "Y":
            hero = create_hero(name)
        else:
            role = input("Enter role: ")
            hero = create_hero(name, role)
        print(f"{hero} has entered the realm!\n")

    elif choice == "2":
        # Roll Damage: Prompt for weapon and ask whether to apply a custom bonus or the default 0.
        weapon = input("Enter weapon: ")
        use_default = input("Use default bonus (0)? (Y/N): ")
        if use_default.strip().upper() == "Y":
            total_damage, message = roll_damage(weapon)
        else:
            bonus = int(input("Enter bonus: "))
            total_damage, message = roll_damage(weapon, bonus)
        print(f"{message}\n")

    elif choice == "3":
        # Level Up: Prompt for current level and evaluate progression with default or custom XP.
        current_level = int(input("Enter current level: "))
        use_default = input("Use default XP gain (50)? (Y/N): ")
        if use_default.strip().upper() == "Y":
            new_level = level_up(current_level)
        else:
            xp_earned = int(input("Enter XP earned: "))
            new_level = level_up(current_level, xp_earned)

        if new_level > current_level:
            print(f"Congratulations! Leveled up to level {new_level}!\n")
        else:
            print(f"Not enough XP to level up. Still level {current_level}.\n")

    elif choice.upper() == "Q":
        # Exit the toolkit loop gracefully
        print("Farewell, adventurer!")
        playing = False
    else:
        print("Invalid choice, please select 1, 2, 3, or Q.\n")
