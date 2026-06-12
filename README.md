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
```

## Controls

- `Space` or `Enter`: flip card
- `n` or `Right Arrow`: next card
- `p` or `Left Arrow`: previous card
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
