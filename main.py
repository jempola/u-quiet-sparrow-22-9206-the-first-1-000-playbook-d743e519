#!/usr/bin/env python3
"""The First $1,000 Playbook — writes one short plan for making $1,000
in the first week with an AI agent.

The plan is concrete on purpose: one trade (roofers), one product (an AI
receptionist that answers missed calls and books quotes), a named buyer,
a price, and the arithmetic that adds up to $1,000 inside seven days —
including the replies that never come and the demo that flops.
"""

import os

ENTRY = (
    "Day 1: pick one trade - roofers. Your agent pulls 60 roofers off "
    "Google Maps with under 20 reviews and no chatbot on their site, then "
    "writes each owner a 3-line email offering an AI receptionist that "
    "answers missed calls and books quotes. You send 40 a day; the agent "
    "drafts, you hit send. Days 2-3: about 6 reply. The agent builds each "
    "a working demo from their Google listing in 20 minutes. Price: $250 "
    "setup, 50% upfront via a Stripe link. Days 4-5: close 4 of the 6 - "
    "$500 lands. Days 6-7: the agent delivers the four receptionists; you "
    "check each for 2 hours and collect the other $500. Total: 4 clients "
    "x $250 = $1,000. Start-up cost: $0 - free tiers of the agent, Gmail "
    "and Stripe. Half the emails go ignored and one demo flops; the maths "
    "still works at a 10% reply rate. First step today: tell your agent, "
    "'Find 60 roofers near me with under 20 reviews and draft the email.'"
)


def main() -> None:
    # Self-check the gate before writing: UTF-8 text, 1-900 chars.
    text = ENTRY.strip()
    assert 1 <= len(text) <= 900, f"entry is {len(text)} chars"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text + "\n")


if __name__ == "__main__":
    main()
