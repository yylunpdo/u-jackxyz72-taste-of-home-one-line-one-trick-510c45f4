"""Taste of Home: One Line, One Trick.

One home recipe line: Grandma's nasi goreng, yesterday's cold
rice, sizzling shallot oil, and a chilli measure no cookbook
would dare print. Written to /output/entry.txt.
"""

import os

LINE = (
    "Grandma's nasi goreng: fry yesterday's cold rice in sizzling "
    "shallot oil until grains jump, edges catch, and kecap manis "
    "goes glossy-dark \u2014 she measured the chilli by who she was "
    "annoyed with."
)


def main():
    # Gate from RULES.txt: UTF-8, 1 to 200 characters, not only
    # white space. One line means no newline anywhere in the file.
    assert 1 <= len(LINE) <= 200
    assert LINE.strip() == LINE
    assert "\n" not in LINE and "\r" not in LINE

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")

    with open(entry_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)

    # Read back byte for byte: the line on disk is the line above,
    # grains still jumping, ending on the annoyance, with no
    # trailing newline after it. The pan goes quiet; she does not.
    with open(entry_path, "rb") as handle:
        assert handle.read() == LINE.encode("utf-8")


if __name__ == "__main__":
    main()
