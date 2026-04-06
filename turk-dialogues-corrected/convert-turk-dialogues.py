#!/usr/bin/env python3

import csv
import json
import os
import subprocess

# Handle corrections from the the SpeakFaster project because they fix a few grammatical and spelling mistakes.
if not os.path.exists("./turk-dialogues-corrected.txt"):
    subprocess.check_call(
        [
            "python3",
            "./correct_turk_dialogues.py",
            "--input_path",
            "./turk/turk-dialogues.txt",
            "--output_path",
            "./turk-dialogues-corrected.txt",
        ]
    )

# NOTE: we use the unfiltered feed. I don't understand the filtering
# methodology and there is no documentation I can find about it.
f = csv.reader(open("./turk-dialogues-corrected.txt"), delimiter="\t")
next(f)  # skip header
with open("./turk-dialogues-corrected.jsonl", "w") as fout:
    for i, r in enumerate(f):
        set_name = r[0]
        _id = r[1]
        turns = r[2:]
        fout.write(json.dumps({"set": set_name, "id": _id, "turns": turns}))
        fout.write("\n")
