"""
hangman.py
----------
Classic Hangman word-guessing game.

Features:
  - Three difficulty levels (Easy / Medium / Hard) with different word pools
  - Hint system — reveals one random unrevealed letter (limited uses)
  - Colored terminal output (green correct, red wrong, yellow hint)
  - ASCII art gallows that builds as wrong guesses accumulate
  - Letter tracking — shows guessed letters and remaining attempts
  - Play again prompt after each round
  - Score tracking across multiple rounds

Run:
    python hangman.py
"""

import random
import os

# ── Colour codes (work on all major terminals) ─────────────────────────────────
class Color:
    RED    = "\033[91m"
    GREEN  = "\033[92m"
    YELLOW = "\033[93m"
    CYAN   = "\033[96m"
    BOLD   = "\033[1m"
    RESET  = "\033[0m"

# ── Word pools by difficulty ───────────────────────────────────────────────────
WORD_POOLS = {
    "easy": [
        "cat", "dog", "sun", "hat", "car", "cup", "bed", "map",
        "fan", "box", "key", "pen", "bag", "arm", "eye", "sky"
    ],
    "medium": [
        "python", "castle", "bridge", "jungle", "planet", "violin",
        "camera", "garden", "ocket", "travel", "bottle", "market",
        "finger", "pillow", "window", "rabbit", "mirror", "candle"
    ],
    "hard": [
        "saxophone", "algorithm", "philosophy", "entrepreneur", "metamorphosis",
        "cryptography", "archaeology", "kaleidoscope", "bibliography",
        "bureaucracy", "Mediterranean", "phenomenon", "questionnaire",
        "reconnaissance", "subconscious", "telecommunications"
    ]
}

DIFFICULTY_SETTINGS = {
    "easy":   {"lives": 8, "hints": 3},
    "medium": {"lives": 7, "hints": 2},
    "hard":   {"lives": 6, "hints": 1},
}

# ── ASCII gallows stages ───────────────────────────────────────────────────────
GALLOWS = [
    # 0 wrong
    """
  +---+
  |   |
      |
      |
      |
      |
========""",
    # 1 wrong
    """
  +---+
  |   |
  O   |
      |
      |
      |
========""",
    # 2 wrong
    """
  +---+
  |   |
  O   |
  |   |
      |
      |
========""",
    # 3 wrong
    """
  +---+
  |   |
  O   |
 /|   |
      |
      |
========""",
    # 4 wrong
    """
  +---+
  |   |
  O   |
 /|\\  |
      |
      |
========""",
    # 5 wrong
    """
  +---+
  |   |
  O   |
 /|\\  |
 /    |
      |
========""",
    # 6 wrong — dead
    """
  +---+
  |   |
  O   |
 /|\\  |
 / \\  |
      |
========""",
    # 7 wrong (easy mode extra)
    """
  +---+
  |   |
 [O]  |
 /|\\  |
 / \\  |
      |
========""",
    # 8 wrong (easy mode extra)
    """
  +---+
  |   |
 [X]  |
 /|\\  |
 / \\  |
      |
========""",
]

# ── Display helpers ────────────────────────────────────────────────────────────

def clear():
    os.system("cls" if os.name == "nt" else "clear")


def print_gallows(wrong_count: int, max_lives: int) -> None:
    # Scale gallows index to number of stages available
    stages    = len(GALLOWS)
    idx       = int((wrong_count / max_lives) * (stages - 1))
    idx       = min(idx, stages - 1)
    color     = Color.RED if wrong_count >= max_lives else Color.YELLOW
    print(color + GALLOWS[idx] + Color.RESET)


def print_word(word: str, guessed: set) -> str:
    """Return the display string e.g. '_ p _ _ l e'"""
    display = " ".join(
        Color.GREEN + ch + Color.RESET if ch in guessed else "_"
        for ch in word
    )
    return display


def print_status(
    word: str,
    guessed: set,
    wrong: set,
    lives: int,
    max_lives: int,
    hints_left: int,
) -> None:
    print_gallows(len(wrong), max_lives)
    print(f"\n  Word: {print_word(word, guessed)}\n")
    print(f"  Lives remaining : {Color.CYAN}{lives}{Color.RESET} / {max_lives}")
    print(f"  Hints remaining : {Color.YELLOW}{hints_left}{Color.RESET}")

    if wrong:
        wrong_str = " ".join(
            Color.RED + ch + Color.RESET for ch in sorted(wrong)
        )
        print(f"  Wrong guesses   : {wrong_str}")
    else:
        print("  Wrong guesses   : —")
    print()


# ── Core game logic ────────────────────────────────────────────────────────────

def choose_difficulty() -> str:
    print(Color.BOLD + "\n  Choose difficulty:" + Color.RESET)
    print("  1) Easy    (8 lives, 3 hints)")
    print("  2) Medium  (7 lives, 2 hints)")
    print("  3) Hard    (6 lives, 1 hint)")

    mapping = {"1": "easy", "2": "medium", "3": "hard"}
    while True:
        choice = input("\n  Selection [1/2/3]: ").strip()
        if choice in mapping:
            return mapping[choice]
        print("  Please enter 1, 2, or 3.")


def use_hint(word: str, guessed: set) -> str | None:
    """Reveal one random unguessed letter. Returns the letter or None."""
    unrevealed = [ch for ch in word if ch not in guessed]
    if not unrevealed:
        return None
    return random.choice(unrevealed)


def play_round(score: dict) -> None:
    difficulty = choose_difficulty()
    settings   = DIFFICULTY_SETTINGS[difficulty]
    word       = random.choice(WORD_POOLS[difficulty]).lower()
    max_lives  = settings["lives"]
    hints_left = settings["hints"]

    guessed = set()   # all letters the player has guessed
    wrong   = set()   # wrong guesses only
    lives   = max_lives

    clear()

    while True:
        print(Color.BOLD + f"\n  ── HANGMAN ── [{difficulty.upper()}]" + Color.RESET)
        print_status(word, guessed, wrong, lives, max_lives, hints_left)

        # Check win
        if all(ch in guessed for ch in word):
            print(Color.GREEN + Color.BOLD +
                  f"  🎉 You won! The word was '{word}'." + Color.RESET)
            score["wins"] += 1
            score["streak"] += 1
            score["best_streak"] = max(score["streak"], score["best_streak"])
            break

        # Check lose
        if lives <= 0:
            print(Color.RED + Color.BOLD +
                  f"  💀 Game over! The word was '{word}'." + Color.RESET)
            score["losses"] += 1
            score["streak"] = 0
            break

        # Prompt
        prompt = f"  Guess a letter"
        if hints_left > 0:
            prompt += " (or '?' for a hint)"
        inp = input(prompt + ": ").strip().lower()

        if not inp:
            continue

        # Hint
        if inp == "?" and hints_left > 0:
            revealed = use_hint(word, guessed)
            if revealed:
                hints_left -= 1
                guessed.add(revealed)
                print(Color.YELLOW +
                      f"\n  💡 Hint: the letter '{revealed}' has been revealed!" +
                      Color.RESET)
            else:
                print("  All letters already revealed!")
            input("  Press Enter to continue…")
            clear()
            continue

        if inp == "?" and hints_left == 0:
            print("  No hints remaining!")
            input("  Press Enter to continue…")
            clear()
            continue

        # Validate input
        if len(inp) != 1 or not inp.isalpha():
            print("  Please enter a single letter.")
            input("  Press Enter to continue…")
            clear()
            continue

        if inp in guessed:
            print(f"  You already guessed '{inp}'.")
            input("  Press Enter to continue…")
            clear()
            continue

        # Process guess
        guessed.add(inp)
        if inp in word:
            print(Color.GREEN + f"\n  ✓ '{inp}' is in the word!" + Color.RESET)
        else:
            wrong.add(inp)
            lives -= 1
            print(Color.RED + f"\n  ✗ '{inp}' is not in the word." + Color.RESET)

        input("  Press Enter to continue…")
        clear()


def print_score(score: dict) -> None:
    total = score["wins"] + score["losses"]
    pct   = (score["wins"] / total * 100) if total > 0 else 0
    print(Color.BOLD + "\n  ── Score ──" + Color.RESET)
    print(f"  Wins        : {Color.GREEN}{score['wins']}{Color.RESET}")
    print(f"  Losses      : {Color.RED}{score['losses']}{Color.RESET}")
    print(f"  Win rate    : {pct:.1f}%")
    print(f"  Best streak : {score['best_streak']}")


# ── Entry point ────────────────────────────────────────────────────────────────

def main() -> None:
    score = {"wins": 0, "losses": 0, "streak": 0, "best_streak": 0}

    clear()
    print(Color.BOLD + Color.CYAN)
    print("""
  ██╗  ██╗ █████╗ ███╗   ██╗ ██████╗ ███╗   ███╗ █████╗ ███╗   ██╗
  ██║  ██║██╔══██╗████╗  ██║██╔════╝ ████╗ ████║██╔══██╗████╗  ██║
  ███████║███████║██╔██╗ ██║██║  ███╗██╔████╔██║███████║██╔██╗ ██║
  ██╔══██║██╔══██║██║╚██╗██║██║   ██║██║╚██╔╝██║██╔══██║██║╚██╗██║
  ██║  ██║██║  ██║██║ ╚████║╚██████╔╝██║ ╚═╝ ██║██║  ██║██║ ╚████║
  ╚═╝  ╚═╝╚═╝  ╚═╝╚═╝  ╚═══╝ ╚═════╝ ╚═╝     ╚═╝╚═╝  ╚═╝╚═╝  ╚═══╝
    """)
    print(Color.RESET)

    while True:
        play_round(score)
        print_score(score)

        again = input("\n  Play again? [y/n]: ").strip().lower()
        if again != "y":
            print("\n  Thanks for playing! Goodbye. 👋\n")
            break
        clear()


if __name__ == "__main__":
    main()
