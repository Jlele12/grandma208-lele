#!/usr/bin/env python3
"""Explain Your Job to Grandma in One Line (u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9).

One line, 199 characters max, answering the brief in one clean shot. No
network, no randomness: every run writes the same text so both graded runs
match byte for byte.
"""
import pathlib

LINE = (
    "I teach computers to answer questions so people like you don't have to wait on hold — they just still call you instead."
)

out = pathlib.Path("/output")
out.mkdir(parents=True, exist_ok=True)
entry_path = out / "entry.txt"
entry_path.write_text(LINE + "\n", encoding="utf-8")
print(LINE)
