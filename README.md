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

## Controls

- `Space` or `Enter`: flip card
- `l` or `Right Arrow`: next card
- `h` or `Left Arrow`: previous card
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
