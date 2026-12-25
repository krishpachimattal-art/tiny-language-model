# Tiny Language Model

A small program that writes text by guessing the next word, one word at a time.
Chatbots work on the same basic idea at a vastly larger scale.

## Run it

You need Python 3 and nothing else.

```bash
python3 language_model.py
```

It shows the most likely next words, then writes something. Learn from your own
text file instead:

```bash
python3 language_model.py my_text.txt --start "the" --length 50
```

Longer files give better results. Try a book from Project Gutenberg.

## Turn up the randomness

```bash
python3 language_model.py --temperature 0.2   # safe and repetitive
python3 language_model.py --temperature 2     # surprising and messy
```

Many AI tools have a temperature setting that works in a similar way.

## How it works

1. Read the text and split it into words.
2. For each word or pair of words, count what came next.
3. To write, look at the last two words and pick a next word using those counts.
4. Add it to the text and repeat.

## How real chatbots differ

| | This program | A large language model |
|---|---|---|
| Looks back | 2 words | Thousands of words or more |
| Learns by | Counting | Training a neural network |
| New phrases | Only words it has seen together | Can handle new combinations |

This also shows why AI can be wrong. The program picks words that are likely to
come next. It has no idea whether the sentence is true.
