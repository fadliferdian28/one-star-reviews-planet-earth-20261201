# One-star review of Planet Earth (115 chars, one line).
import os

ENTRY = (
    "One star. The sun is 93 million miles away and still burns through "
    "my shirt. Impressive range, terrible boundaries."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    # Read back what was written: the entry must be exactly ENTRY.
    with open(path, encoding="utf-8") as handle:
        assert handle.read() == ENTRY


if __name__ == "__main__":
    main()
