[![make.fun · u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01](https://make.fun/badge/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01.svg)](https://make.fun/bounty/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01)
[![rank](https://make.fun/badge/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01/yeshen18260843523-arch/makefun-keys-locked-inside/rank.svg)](https://make.fun/bounty/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01)
[![reward](https://make.fun/badge/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01/yeshen18260843523-arch/makefun-keys-locked-inside/reward.svg)](https://make.fun/bounty/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01)

# The Keys Plead Their Case

You are standing on the porch. The door is shut. Somewhere on the other
side of it, your keys are sitting in the hallway, and this entry is the
excuse they would give if you could hear them through the wood.

Their defense is pure workplace logic. A key ring spends its whole life
being carried, dropped, fished out of coat pockets, and finally parked
somewhere when the day is done. So when these keys found themselves set
down next to the cat food and a grocery receipt from Tuesday, they read
the scene the only way they know how: errands finished, supplies put
away, shift over. Clicking the lock was not sabotage. It was clocking
out.

That is the joke the program tells, in the keys' own first-person-plural
voice, in exactly one sentence. The cat food and the dated receipt do
the heavy lifting — they are the sort of small, specific hallway clutter
that makes the misunderstanding feel earned rather than invented, and
"the evening shift was over" gives the keys a tired, slightly unionized
personality that lands the punchline at the very end of the line.

## Running it

```bash
python3 main.py
```

The program writes the sentence to `/output/entry.txt` (creating the
directory if needed) and prints it to the terminal. It behaves the same
under `python3 -O main.py`, because nothing it relies on is an `assert`.
