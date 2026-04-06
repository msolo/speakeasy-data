#!/usr/bin/env python3

import json

with open("./turk-aac.jsonl", "w") as fout:
    for set_name in ("train", "test", "dev"):
        inp = f"aac_comm/sent_{set_name}_aac.txt"
        for i, l in enumerate(open(inp)):
            l = l.strip()
            # Mimic the format we have for the original Turk dialog set,
            # even though everything here has exactly 1 turn.
            turns = [l]
            fout.write(json.dumps({"set": set_name, "turns": turns}))
            fout.write("\n")
