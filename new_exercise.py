#!/usr/bin/env python3
"""Generate a new numbered exercise directory."""

import os
import sys
import shutil

EXERCISES_DIR = os.path.dirname(os.path.abspath(__file__))
TEMPLATES_DIR = os.path.join(EXERCISES_DIR, "templates")


def main():
    number = input("Exercise number: ").strip()
    if not number:
        print("No number provided, aborting.")
        sys.exit(1)

    dirname = f"{int(number):03d}"
    dirpath = os.path.join(EXERCISES_DIR, dirname)

    if os.path.exists(dirpath):
        print(f"{dirname}/ already exists, aborting.")
        sys.exit(1)

    os.makedirs(dirpath)

    for filename in os.listdir(TEMPLATES_DIR):
        shutil.copy(os.path.join(TEMPLATES_DIR, filename), dirpath)

    print(f"Created {dirname}/ → {dirpath}")


if __name__ == "__main__":
    main()
