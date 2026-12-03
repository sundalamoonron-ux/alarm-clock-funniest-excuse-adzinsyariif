#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse (u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3).

Writes a single line -- the funniest excuse an alarm clock gives for letting
its owner sleep in -- to /output/entry.txt, validating the gate (UTF-8,
1-100 chars, not only whitespace) before writing.

Chosen line (audit of 8 candidates, pairwise on wit / surprise / clock
personality / freshness): the owner's sleep-mumble becomes an order the
clock must obey -- one tight wordplay, setup -> punchline, everyday
subject, the clock as a loyal employee who blames the boss.

Candidates audited (all on-subject, single line, <=100 chars):
 1. "I overslept too. Turns out even clocks need an alarm clock." (clean
    twist, but the punch is a shrug, not a turn; loses to 8)
 2. "Sorry -- I hit snooze on myself. Your dreams looked more important
    than your job." (fun image, but "sorry" is a generic apology; loses
    to 8 on personality)
 3. "I did ring, but your dreams filed a noise complaint and I lost the
    case." (cute, but the punch needs a second beat to land; loses to 8)
 4. "I rang three times. You called me annoying in your sleep, so I
    quit." (good personality, but "so I quit" is a stock quitting gag;
    loses to 8 on freshness)
 5. "My snooze button unionised. I rang once, they voted me down."
    (fresh premise, but the setup eats the punch; loses to 8)
 6. "I rang, but you were dreaming about a meeting -- I didn't want to
    interrupt your boss." (relatable, but the twist is gentle; loses
    to 8)
 7. "I did ring. You sleep-talked 'snooze' and I obeyed -- I'm not paid
    to argue." (close: strong voice, but "not paid to argue" is a
    familiar one-liner ending; loses to 8 on the tighter boss twist)
 8. "I rang. You mumbled 'five more minutes' in your sleep -- I take
    orders from my boss." (CHOSEN: beats 7 on the sharper punch -- the
    sleep-mumble is an order from the boss -- beats 2 on voice, beats
    4 on freshness, beats 1 on landing the joke in one read)
"""

import os

LINE = (
    "I rang. You mumbled 'five more minutes' in your sleep -- "
    "I take orders from my boss."
)


def main() -> None:
    line = LINE.strip()
    if not line or "\n" in line or "\r" in line:
        raise SystemExit("entry line must be a single non-empty line")
    if not (1 <= len(line) <= 100):
        raise SystemExit(f"entry line is {len(line)} chars, must be 1-100")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    # The grader reads outputs as another user: leave it world-readable.
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
