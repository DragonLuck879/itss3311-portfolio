# A6 — Hero Builder Part 2

## What It Does
This program expands Hero Builder with strict regular expression (`re.fullmatch`) input validation and file persistence. It continuously re-prompts the user until the hero name, three-letter/three-digit ID, and email match valid formats, then writes the completed profile to `hero_save.txt` so it can be reloaded on startup.

## How to Run It
1. Download `hero_builder_part2.py` (and `hero_save.txt` if loading an existing profile) from this folder.
2. Open a terminal in the same directory and run:
   python hero_builder_part2.py

## Program Output
![Hero Builder Part 2 Running](screenshot.png)

## Career Map Reflection
**Prompt:** *What is an ETL pipeline and how is it different from an ELT pipeline?*

An ETL (Extract, Transform, Load) pipeline extracts raw data from sources, cleans and validates it into a strict format first, and then loads only verified records into a target database—much like how my script validates inputs with regex before saving them to a file. In contrast, an ELT (Extract, Load, Transform) pipeline dumps raw, uncleaned data directly into a high-capacity cloud data warehouse like Snowflake first and runs transformations afterward. Organizations choose ETL when strict upfront data quality and compliance are required before storage, whereas ELT works better for massive datasets where cloud compute handles cleaning at scale.

## AI & Outside Code Disclosure
I wrote this code using ITSS 3311 course materials and used AI assistance for debugging regex pattern matching and file-saving behavior, reviewing and testing all final logic myself.