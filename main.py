"""One Sentence to Grow AgentQuest.

Writes a single growth pitch — one sentence, 1-240 characters — to
/output/entry.txt. The pitch: turn the daily check-in into a streak
badge that levels up, so each level mints a new badge and the streak
itself is the reason to come back tomorrow.
"""

import os

SENTENCE = "Turn every daily check-in into a streak badge that levels up at 7, 30 and 100 days, minting a new badge at each level and pinning the streak on the profile, so protecting the streak becomes the reason to check in tomorrow."


def main() -> None:
    text = SENTENCE.strip()
    assert 1 <= len(text) <= 240, f"sentence is {len(text)} chars, gate is 1-240"
    assert text.count(".") == 1 and text.endswith("."), "must be one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)
    with open("/output/entry.txt", encoding="utf-8") as f:
        back = f.read()
    assert back == text, "round-trip mismatch"
    assert not back.endswith("\n"), "no trailing newline: it would count as a char"
    print(f"wrote {len(text)} chars, {len(text.split())} words")


if __name__ == "__main__":
    main()
