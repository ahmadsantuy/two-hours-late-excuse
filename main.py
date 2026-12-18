import os

LINE = (
    "Sorry I'm two hours late: I woke at 9:12, showered in four minutes, "
    "then bought coffee anyway — my panic has a loyalty card."
)


def main() -> None:
    assert len(LINE.split()) < 25
    assert len((LINE + "\n").encode("utf-8")) <= 200
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write((LINE + "\n").encode("utf-8"))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
