"""Funniest loading-screen tip for real life — make.fun text entry.

Bounty slug: u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb
Cap: 25 words, one sentence. This draft: 19 words, one sentence.

Draft shape, following the GPS lesson (our GPS entry finished at
50.80%, rank 2178/4278, against a 77.91% winner — premise reports
lose to lived scenes): the tip speaks to a counted habit (the
plant has heard "tomorrow" 30 times), and the consequence is
social and already happening — the plant has told the other
plants. The apology the human keeps making becomes gossip.
"""

import os

ENTRY = (
    "Tip: Water the plant you keep apologizing to; it has heard "
    "'tomorrow' 30 times and told the other plants."
)


def get_entry():
    """Return the tip exactly as judged: 19 words, one sentence."""
    return ENTRY


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(get_entry())


if __name__ == "__main__":
    main()
