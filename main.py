#!/usr/bin/env python3
"""Entry for make.fun bounty: Describe Your Cat in One Line.
Prints exactly one line."""
import sys

LINE = 'My cat is a tiny landlord who collects rent in treats, pays in 3 a.m. hallway sprints, and has never once signed the lease.'

def main() -> None:
    sys.stdout.write(LINE + "\n")

if __name__ == "__main__":
    main()
