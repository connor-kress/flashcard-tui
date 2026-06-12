import argparse
import curses
import json
import random
import sys
import textwrap
from pathlib import Path


def section_label(file_path, root=None):
    path = Path(file_path)
    if root is not None:
        path = path.relative_to(root)

    return " / ".join(path.with_suffix("").parts)


def load_card_file(path, label):
    try:
        data = json.loads(Path(path).read_text(encoding="utf-8"))
    except FileNotFoundError:
        raise SystemExit(f"Card file not found: {path}")
    except json.JSONDecodeError as exc:
        raise SystemExit(f"Invalid JSON in {path}: {exc}")

    if not isinstance(data, list):
        raise SystemExit("Card file must contain a JSON array of cards.")

    cards = []
    for index, card in enumerate(data, start=1):
        if not isinstance(card, dict):
            raise SystemExit(f"Card {index} must be an object.")

        if set(card) != {"front", "back"}:
            raise SystemExit(f"Card {index} must contain only 'front' and 'back' fields.")

        front = card.get("front")
        back = card.get("back")
        if not isinstance(front, str) or not isinstance(back, str):
            raise SystemExit(f"Card {index} must have string 'front' and 'back' fields.")

        cards.append({"front": front, "back": back, "section": label})

    if not cards:
        raise SystemExit("Card file must contain at least one card.")

    return cards


def load_cards(path):
    path = Path(path)

    if path.is_dir():
        json_files = sorted(path.rglob("*.json"))
        if not json_files:
            raise SystemExit(f"No JSON card files found in directory: {path}")

        cards = []
        for json_file in json_files:
            cards.extend(load_card_file(json_file, section_label(json_file, path)))

        return cards

    return load_card_file(path, section_label(path))


def draw_wrapped(stdscr, text, start_y, width):
    lines = []
    for paragraph in text.splitlines() or [""]:
        wrapped = textwrap.wrap(paragraph, width=width) if paragraph else [""]
        lines.extend(wrapped)

    height, _ = stdscr.getmaxyx()
    visible_lines = lines[: max(0, height - start_y - 2)]
    for offset, line in enumerate(visible_lines):
        stdscr.addstr(start_y + offset, 2, line[:width])

    if len(lines) > len(visible_lines):
        stdscr.addstr(height - 2, 2, "Text clipped; resize terminal to see more.", curses.A_DIM)


def run_tui(stdscr, cards):
    curses.curs_set(0)
    stdscr.keypad(True)

    index = 0
    showing_back = False

    while True:
        stdscr.erase()
        height, width = stdscr.getmaxyx()

        if height < 8 or width < 30:
            stdscr.addstr(0, 0, "Terminal too small.")
            stdscr.refresh()
            key = stdscr.getch()
            if key in (ord("q"), ord("Q")):
                return
            continue

        gone_through = index + 1
        remaining = len(cards) - gone_through
        menu = (
            f"Card {gone_through}/{len(cards)} | "
            f"Remaining: {remaining} | "
            "Space/Enter: flip | l/Right: next | h/Left: previous | q: quit"
        )

        stdscr.addstr(0, 0, menu[: width - 1], curses.A_REVERSE)
        stdscr.hline(1, 0, "-", width)

        side = "Back" if showing_back else "Front"
        stdscr.addstr(3, 2, f"{side} | {cards[index]['section']}", curses.A_BOLD)
        draw_wrapped(stdscr, cards[index]["back" if showing_back else "front"], 5, width - 4)

        stdscr.refresh()
        key = stdscr.getch()

        if key in (ord("q"), ord("Q")):
            return
        if key in (ord(" "), ord("\n"), curses.KEY_ENTER, 10, 13):
            showing_back = not showing_back
        elif key in (ord("l"), ord("L"), curses.KEY_RIGHT):
            if index < len(cards) - 1:
                index += 1
                showing_back = False
        elif key in (ord("h"), ord("H"), curses.KEY_LEFT):
            if index > 0:
                index -= 1
                showing_back = False


def parse_args(argv):
    parser = argparse.ArgumentParser(description="A simple terminal flashcard viewer.")
    parser.add_argument("card_path", help="JSON file or directory containing flashcards")
    parser.add_argument("--random", action="store_true", help="show cards in random order")
    return parser.parse_args(argv)


def main(argv=None):
    args = parse_args(argv or sys.argv[1:])
    cards = load_cards(args.card_path)

    if args.random:
        random.shuffle(cards)

    curses.wrapper(run_tui, cards)


if __name__ == "__main__":
    main()
