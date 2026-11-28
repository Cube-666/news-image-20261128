"""Copy the entry image to the output path.

The image is rendered in advance (see gen_image.py) and shipped in this
repository; this program only places it where the grader reads it.
It uses the standard library only and writes the same bytes every run.
The output directory defaults to /output and can be overridden with the
MAKEFUN_OUTPUT_DIR environment variable for local runs.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(
        os.path.join(HERE, "entry.png"),
        os.path.join(out_dir, "entry.png"),
    )


if __name__ == "__main__":
    main()
