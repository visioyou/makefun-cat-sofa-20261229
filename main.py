"""The Cat Who Definitely Didn't Touch the Sofa.

The entry is a single image (entry.png, sitting next to this file): a cat
caught beside a shredded sofa, looking innocent. This program simply copies
that image to /output/entry.png, creating the output folder first if needed.
"""

import os
import shutil

OUTPUT_PATH = "/output/entry.png"


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    shutil.copyfile(source, OUTPUT_PATH)


if __name__ == "__main__":
    main()
