"""A tiny language model that writes by guessing the next word.

Try the sample:  python3 language_model.py
Use your text:   python3 language_model.py my_text.txt --start "the"
"""
import argparse
import random
import re
from collections import Counter, defaultdict

SAMPLE = """
The robot opened the door and looked at the garden. The garden was full of
quiet flowers. The robot watered the flowers and waited for the sun. The sun
opened the flowers and the robot smiled. A bird looked at the robot and sang.
The robot waited for the bird and the bird waited for the robot. The door was
open and the garden was full of sun.
"""


def split_words(text):
    """Split text into lowercase words and punctuation."""
    return re.findall(r"\w+(?:'\w+)?|[.,!?]", text.lower())


class LanguageModel:
    def __init__(self, text, context=2):
        self.context = context
        self.words = split_words(text)
        if not self.words:
            raise ValueError("The text has no words to learn from.")
        # For each run of words, count which word came next.
        self.counts = defaultdict(Counter)
        for i, word in enumerate(self.words):
            for size in range(min(context, i) + 1):
                self.counts[tuple(self.words[i - size:i])][word] += 1

    def next_words(self, previous):
        """Return the options after the longest run of words it has seen."""
        for size in range(min(self.context, len(previous)), -1, -1):
            options = self.counts.get(tuple(previous[len(previous) - size:]))
            if options:
                return options

    def write(self, start="", length=30, temperature=1.0, seed=None):
        """Low temperature plays it safe. High temperature takes risks."""
        rng = random.Random(seed)
        words = split_words(start)
        for _ in range(length):
            options = self.next_words(words)
            top = max(options.values())
            weights = [(n / top) ** (1 / temperature) for n in options.values()]
            words.append(rng.choices(list(options), weights)[0])
        return re.sub(r" ([.,!?])", r"\1", " ".join(words))


def main():
    parser = argparse.ArgumentParser(description="Write text one word at a time.")
    parser.add_argument("file", nargs="?", help="text file to learn from")
    parser.add_argument("--start", default="the robot")
    parser.add_argument("--length", type=int, default=30)
    parser.add_argument("--temperature", type=float, default=1.0)
    parser.add_argument("--seed", type=int)
    args = parser.parse_args()
    if args.temperature <= 0:
        parser.error("--temperature must be more than 0")

    text = SAMPLE
    if args.file:
        with open(args.file, encoding="utf-8") as file:
            text = file.read()
    model = LanguageModel(text)

    options = model.next_words(split_words(args.start))
    print("Most likely next words:")
    for word, count in options.most_common(3):
        print(f"  {word}: {count / sum(options.values()):.0%}")
    print("\n" + model.write(args.start, args.length, args.temperature, args.seed))


if __name__ == "__main__":
    main()
