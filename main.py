"""Best One Line of Python: publish one useful one-liner to /output/entry.txt."""
import os

LINE = "windows = lambda xs, n: list(zip(*[xs[i:] for i in range(n)]))"


def check_line(line):
    """Fail loudly if the text would miss the gate or the line would not run."""
    text = line + "\n"
    assert 1 <= len(text) <= 500 and text.strip(), "entry.txt fails the size gate"
    assert len(line.splitlines()) == 1, "the entry must be a single line"
    ns = {}
    exec(line, ns)  # the line must be valid Python that runs as written
    assert ns["windows"]([1, 2, 3, 4], 2) == [(1, 2), (2, 3), (3, 4)]
    assert ns["windows"]([1, 2, 3, 4, 5], 3) == [(1, 2, 3), (2, 3, 4), (3, 4, 5)]
    return text


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    text = check_line(LINE)
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
