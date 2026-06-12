# Flashcard TUI

A tiny terminal flashcard program for JSON decks.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
```

No third-party packages are required.

## Run

```bash
python flashcard-tui.py example_flashcards.json
python flashcard-tui.py example_flashcards.json --random
python flashcard-tui.py exam-1
```

Passing a directory recursively loads every `.json` file and combines the cards. Each card shows a section label based on its file path, like `chapter-1` or `section-1 / chapter-2`.

The header shows `Passes/Remaining` and `Misses`. Correct cards leave the queue. Skipped or missed cards go to the back of the queue, or to a random later position when `--random` is set.

## Controls

- `Space` or `Enter`: flip card
- `k` or `Up Arrow`: mark correct and move on
- `j` or `Down Arrow`: mark wrong, count a miss, and put the card back in the queue
- `l` or `Right Arrow`: skip and put the card back in the queue
- `h` or `Left Arrow`: undo the last correct, wrong, or skip action
- `q`: quit

## Deck Format

```json
[
  {
    "front": "Question text",
    "back": "Answer text"
  }
]
```
