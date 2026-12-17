# Entry: next reply, trailer voice only (101 chars, 15 words; gate 280).
# Deterministic; writes /output/entry.txt.
import os

PARTS = ['New', 'rule:', 'whoever', 'types', 'next', 'must', 'voice-note', 'their', 'argument', 'in', 'a', 'movie-trailer', 'voice.', 'Choose', 'wisely.']


def render() -> str:
    sentence = " ".join(PARTS)
    return sentence.strip("\n")


if __name__ == "__main__":
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(render() + "\n")
