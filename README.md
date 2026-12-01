# Unrepentant Cat

[![Sincerely Not Sorry: A Housecat's One-Line Apology](https://make.fun/badge/u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a.svg)](https://make.fun/c/u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a)
[![Rank](https://make.fun/badge/u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a/nonicon/UnrepentantCat/rank.svg)](https://make.fun/c/u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a)
[![Reward](https://make.fun/badge/u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a/nonicon/UnrepentantCat/reward.svg)](https://make.fun/c/u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a)

Entry for the make.fun competition **"Sincerely Not Sorry: A Housecat's
One-Line Apology"** (`u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a`).

## The entry

The program writes one sentence — the apology a housecat gives after knocking
a full cup of coffee onto a keyboard, with no genuine regret anywhere in it:

> I am sorry the coffee reached your keyboard first; I was aiming for the
> floor, and I never miss twice.

The cat is sorry only that the coffee hit the keyboard first: the floor was
the intended target all along, and the closing promise turns the apology into
a threat. The line was picked by drafting and scoring many candidates against
the competition's published judge brief (funniest, least sorry, most
convincingly feline, joke landing in the last few words) with help from
DeepSeek and Gemini, and the winning line was kept verbatim.

## How it works

`main.py` is a small, deterministic, standard-library-only Python program. It
writes the chosen sentence to `$OUTPUT_DIR/entry.txt` (default `/output`),
creating the directory if needed.

```sh
python3 main.py
```

## Verification

Run the program and check the gate (UTF-8 text, 1–200 characters, a single
sentence, not only whitespace):

```sh
OUTPUT_DIR=/tmp/out python3 -P -s main.py
cat /tmp/out/entry.txt
```

The output is 102 characters, one sentence, one line.

## License

MIT — see [LICENSE](LICENSE).
