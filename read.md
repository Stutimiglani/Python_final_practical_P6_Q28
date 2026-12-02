# Contact Book with CSV Import, Validation & Export

## Python Application Programming – End Term Practical

### Student Details
- **Name:** Stuti Miglani
- **Registration ID:** GF202570282
- **Course:** B.Tech – Computer Science Engineering (Artificial Intelligence)
- **University:** Shoolini University
- **Subject Code:** CSU1162
- **Group:** P6
- **Question Set:** P6-Q28

## Problem Statement
To develop a Contact Book using Python that reads contacts from two CSV files, validates phone numbers, merges duplicate contacts, combines tags, and exports cleaned contact data into a CSV file.

## Features
- Reads contacts from two CSV files.
- Normalizes phone numbers.
- Validates phone numbers using custom exception handling.
- Rejects invalid phone numbers and records them in `rejected.txt`.
- Detects duplicate contacts and merges their tags.
- Converts names into Title Case.
- Exports sorted contacts into `contacts_clean.csv`.

## Files Included
| File Name | Description |
|---|---|
| `GF202570282_P6-Q28.py` | Main Python program |
| `counsellor_a.csv` | First input CSV file |
| `counsellor_b.csv` | Second input CSV file |
| `contacts_clean.csv` | Final cleaned contact data |
| `rejected.txt` | Records of rejected contacts |

## Expected Execution Output
- Contacts Read: 8
- Rejected: 2
- Duplicates Merged: 2
- Contacts Exported: 4

## Technologies Used
- Python
- CSV Module
- Exception Handling
- File Handling
- Dictionaries and Sets

## How to Run
1. Download or clone this repository.
2. Open the project folder.
3. Run the Python file:

   `python GF202570282_P6-Q28.py`

4. The program generates the cleaned CSV file and rejected records file.

## GitHub Repository
This repository contains the source code and supporting files for the Python Application Programming end-term practical.
