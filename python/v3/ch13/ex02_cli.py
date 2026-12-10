"""The command-line face, called as a shell would call it."""

from faces.cli import main

main(["3x7.5, 6", "2x8.1", "--overhang", "1.5"])
