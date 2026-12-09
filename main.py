import os

LINE = (
    "Toast the dry noodle cake in a ripping-hot pan for 30 seconds before "
    "the water goes in, so every strand stays springy, drinks up the "
    "broth, and finishes with a smoky, wok-kissed bite."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
