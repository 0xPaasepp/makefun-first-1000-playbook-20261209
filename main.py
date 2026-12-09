#!/usr/bin/env python3
"""The First $1,000 Playbook - writes one short plan to entry.txt.

The plan: sell an AI missed-call texter to local trades. The agent does
the research (find 200 businesses with no online booking), the outreach
(personalised pitches by email and DM), and the build (one bot per client
in an hour from the price list and FAQs). The human demos, tests,
and closes. The arithmetic is shown in full, fees included: 4 sales at
$250 is $1,000 gross, about $970 net after Stripe, with the fifth sale
or a $275 price as the slack that clears $1,000 after fees. Verified:
the plan is 894 characters, inside the 1-900 gate.

Pure stdlib, no input, no network, deterministic: the same text every run.
"""
import os

PLAN = (
    "Sell an AI missed-call texter to local trades - your first $1,000 in 7 days.\n"
    "Day 1: your agent pulls 200 plumbers, dentists and salons with no online "
    "booking (Google Maps) and writes each a 2-line pitch. Start-up cost: $0, "
    "free tiers only.\n"
    "Days 2-3: the agent emails and DMs the pitches. Expect 10% to reply, 5% "
    "to book a call: 200 pitches, 20 replies, 10 calls.\n"
    "Days 3-4: on each 15-minute call, demo the bot answering a missed call "
    "live. Price: $250 setup, $125 upfront by card, $125 on delivery.\n"
    "Days 4-7: the agent builds each bot in an hour from the business's price "
    "list and FAQs; you test it, client pays the balance.\n"
    "The maths: close 4 of 10 calls and 4 x $250 = $1,000. Stripe takes about "
    "$7.55 per $250 payment, so net is about $970 - close a fifth client, or "
    "charge $275, to clear $1,000 after fees.\n"
    "Start today: list 20 businesses with no booking button; the agent drafts "
    "pitch one."
)

MAX_CHARS = 900


def main():
    # Gate check, same as the scorer's: 1-900 chars, not only whitespace.
    assert 1 <= len(PLAN) <= MAX_CHARS, "plan must be 1-900 chars, got %d" % len(PLAN)
    assert PLAN.strip(), "plan must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(PLAN)
    print("wrote %d chars to %s" % (len(PLAN), path))


if __name__ == "__main__":
    main()
