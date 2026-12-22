import os

LINE = (
    "The delivery guy has seen me in these three days running; "
    "changing now would make it weird."
)


def main():
    # One witness, three days: the excuse is social continuity, not laundry.
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
