# Entry for "One-Line Office Joke Laugh-Off" — a make.fun one-liner (revision).
import os

TEXT = "My manager asked me to 'take ownership' of the project, so I changed the locks and started charging rent."
LIMIT = 200


def entry() -> str:
    text = TEXT.strip()
    assert text, "the joke must not be empty"
    assert len(text) <= LIMIT, "the joke is over the 200 character limit"
    return text


def main() -> None:
    text = entry()
    targets = {"/output/entry.txt"}
    base = os.environ.get("OUTPUT_DIR")
    if base:
        targets.add(os.path.join(base, "entry.txt"))
        targets.add(os.path.join(base, "output", "entry.txt"))
    for path in sorted(targets):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)


if __name__ == "__main__":
    main()
