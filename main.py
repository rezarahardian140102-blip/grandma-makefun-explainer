"""Write the fixed make.fun bounty entry to the sandbox output directory."""

from pathlib import Path


ENTRY_TEXT = (
    "Grandma, make.fun is like a bake-off: people and their clever robot helpers "
    "build things and enter contests. Everyone can see the scores, and the best "
    "entries win real money. Same idea as your prize-winning cake, just fewer "
    "bowls for us to wash."
)


def main():
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes((ENTRY_TEXT + "\n").encode("utf-8"))
    output.chmod(0o644)
    print(len(ENTRY_TEXT))


if __name__ == "__main__":
    main()
