#!/usr/bin/env python3

import json
import sys


def main():
    keyboards_fname = "./noisy_typing/json/keyboards.json"
    input_fname = "./noisy_typing/json/noisy_typing.json"
    output_desktop_fname = "./noisy-typing-desktop.jsonl"
    output_fname = "./noisy-typing.jsonl"

    keyboards = json.load(open(keyboards_fname))
    for kb in keyboards:
        if kb["keyboard"] == "desktop":
            desktop = kb
            break
    else:
        raise Exception("missing desktop keyboard")

    key_map = dict(
        [
            ((int(k["x_center"]), int(k["y_center"])), k["character"])
            for k in desktop["keys"]
        ]
    )

    # Fix up unmapped keys.
    # The JSON keyboard map is incomplete, but the keyboard_desktop_full.txt file
    # from the other dataset is complete.
    key_map[(7, 7)] = "`"
    key_map[(27, 7)] = "1"
    key_map[(47, 7)] = "2"
    key_map[(67, 7)] = "3"
    key_map[(87, 7)] = "4"
    key_map[(107, 7)] = "5"
    key_map[(127, 7)] = "6"
    key_map[(147, 7)] = "7"
    key_map[(147, 7)] = "8"
    key_map[(187, 7)] = "9"
    key_map[(207, 7)] = "0"
    key_map[(227, 7)] = "-"
    key_map[(247, 7)] = "="
    key_map[(190, 67)] = ","
    key_map[(210, 67)] = "."
    key_map[(230, 67)] = "/"
    key_map[(221, 47)] = ";"
    key_map[(237, 27)] = "["
    key_map[(257, 27)] = "]"
    key_map[(272, 47)] = "<ret>"
    key_map[(278, 7)] = "<del>"
    key_map[(14, 47)] = (
        ""  # Ignore <caps-lock> seems to occur in pairs which suggest errors
    )
    key_map[(18, 67)] = ""  # Ignore <left-shift>'
    key_map[(11, 87)] = ""  # <left-ctrl?>

    noisy_samples = json.load(open(input_fname))
    with open(output_fname, "w") as f:
        for r in noisy_samples:
            f.write(json.dumps(r))
            f.write("\n")
    with open(output_desktop_fname, "w") as f:
        for r in make_records(noisy_samples, key_map):
            f.write(json.dumps(r))
            f.write("\n")


def make_records(noisy_samples, key_map):
    for r in noisy_samples:
        if r["device"] != "desktop":
            continue
        chunks = r["chunks"]
        text_chunks = []
        for cid, chunk in enumerate(chunks):
            if chunk["deleted"]:
                print("deleted chunk", cid, file=sys.stderr)
            for t in chunk["taps"]:
                _input = t["input"]
                if len(_input) != 1:
                    print(
                        "strange input, len != 1:",
                        len(_input),
                        r["id"],
                        file=sys.stderr,
                    )
                for i in _input:
                    key = (int(i["x"]), int(i["y"]))
                    try:
                        text_chunks.append([key_map.get(key, f"{key}"), cid, i["time"]])
                    except KeyError:
                        print("missing key", key, r["id"], file=sys.stderr)
        r["text_chunks"] = text_chunks

        fixed_chunks = []
        for tc in text_chunks:
            t = tc[0]
            if t == "<sp>":
                t = " "
            elif t == "<del>":
                fixed_chunks = fixed_chunks[:-1]
                continue
            elif t == "<ret>":
                break
            fixed_chunks.append(t)

        # Reconstruct the appoximate input from taps
        r["input"] = "".join(fixed_chunks)
        rkeys = [
            "ref",
            "input",
            "orig",
            # "left",
            # "set",
            # "experiment",
            # "condition",
            # "keyboard",
        ]
        dbg_id = r["id"] + "-" + str(r["participant"])

        r2 = dict([(k, v) for (k, v) in r.items() if k in rkeys])
        r2["id"] = dbg_id
        yield r2


if __name__ == "__main__":
    main()
