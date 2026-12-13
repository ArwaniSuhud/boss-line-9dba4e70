import os

LINE = (
    "My deck went out at 11:47 p.m. with my name on it and came back "
    "at the 9 a.m. all-hands as your 'overnight breakthrough' — bold "
    "of you to steal it without even renaming the file, boss."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, mode=0o755, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
