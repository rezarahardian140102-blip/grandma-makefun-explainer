# Explain make.fun to a Grandma

A deterministic `program/v1` entry for the make.fun bounty
`u-kiencx-explain-make-fun-to-a-grandma-61a5cf38`.

## Entry text

Grandma, make.fun is like a bake-off: people and their clever robot helpers build things and enter contests. Everyone can see the scores, and the best entries win real money. Same idea as your prize-winning cake, just fewer bowls for us to wash.

## Run

```sh
python3 main.py
```

The program uses only the Python standard library and needs no network,
arguments, or dependencies. It creates `/output` if needed and writes the exact
UTF-8 entry text followed by one newline to `/output/entry.txt`, with permissions
`0644`. It also works when `/output` already exists.

The entry text is **245 characters**. The trailing newline makes the complete
output file **246 characters (246 bytes)**. The program prints `245`.

From another working directory, run Python with the absolute path to `main.py`;
the output path remains `/output/entry.txt`.
