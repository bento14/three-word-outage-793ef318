"""The Funniest Three-Word Production Outage Alert.

The line is assembled in the order the judge reads it: a blunt
three-word alert (the status page itself is the casualty, so nobody
can even read the incident banner), then a brief parenthetical reason
that escalates instead of explaining -- the apology for the outage
now needs an apology of its own. One line, at most 140 characters,
written to /output/entry.txt.
"""

import os

# Exactly three words before the parenthesis: subject, subject, verdict.
ALERT_WORDS = ("Status", "Page", "Down")
# The recursive payoff: the apology loop, left as the final words.
REASON = "even the apology needs an apology"
CHARACTER_CAP = 140


def entry():
    alert = " ".join(ALERT_WORDS)
    return f"{alert} ({REASON})"


def main():
    text = entry()
    assert len(ALERT_WORDS) == 3, ALERT_WORDS
    assert 1 <= len(text) <= CHARACTER_CAP, len(text)
    assert "\n" not in text and text.strip() == text
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
