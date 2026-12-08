import os

# The one-sentence fix, assembled from its parts so each clause is named.
PREMISE = "If a fix needs a new abstraction"
RULE = "name its second use case first"
CONSEQUENCE = "one use case is a function, not a framework"

ENTRY = f"{PREMISE}, {RULE}; {CONSEQUENCE}."


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def main():
    path = output_path()
    with open(path, "w") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
