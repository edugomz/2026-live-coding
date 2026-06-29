#!/usr/bin/env python3
"""Generate a new numbered exercise directory."""

import os
import sys
import json

EXERCISES_DIR = os.path.dirname(os.path.abspath(__file__))

MAIN_TEMPLATE = '''\


def solve():
    pass



def test():
    assert solve() == None, "test 1"
    print("all tests passed")


if __name__ == "__main__":
    test()
'''

EXCALIDRAW_TEMPLATE = {
    "type": "excalidraw",
    "version": 2,
    "source": "https://excalidraw.com",
    "elements": [],
    "appState": {
        "gridSize": None,
        "viewBackgroundColor": "#ffffff"
    },
    "files": {}
}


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

    with open(os.path.join(dirpath, "main.py"), "w") as f:
        f.write(MAIN_TEMPLATE)

    with open(os.path.join(dirpath, "problem.excalidraw"), "w") as f:
        json.dump(EXCALIDRAW_TEMPLATE, f, indent=2)

    print(f"Created {dirname}/ → {dirpath}")


if __name__ == "__main__":
    main()
