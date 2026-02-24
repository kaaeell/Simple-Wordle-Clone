import random
import json
import os

GREEN  = "\033[92m"
YELLOW = "\033[93m"
GRAY   = "\033[90m"
BOLD   = "\033[1m"
RESET  = "\033[0m"

WORD_LIST = [
    "apple", "house", "bread", "light", "happy", "table", "water", "music",
    "plant", "world", "beach", "cloud", "crisp", "dance", "eagle", "flute",
    "ghost", "grand", "heart", "ivory", "joker", "karma", "lance", "maple",
    "nerve", "ocean", "piano", "queen", "river", "stone", "tiger", "ultra",
    "valid", "wales", "xenon", "yacht", "zebra", "abyss", "blaze", "chess",
    "dozen", "ember", "fable", "gloom", "haste", "inlet", "jewel", "kneel",
    "lemon", "moose", "noble", "olive", "pasta", "quill", "radar", "salad",
    "thorn", "umbra", "visor", "wheat", "xylem", "young", "zonal", "adobe",
    "blunt", "cargo", "depot", "elbow", "fancy", "grind", "hutch", "ideal",
    "jelly", "knack", "loyal", "magic", "nymph", "orbit", "perch", "quirk",
    "raven", "squad", "tasty", "unity", "voila", "wrath", "xerox", "yield",
    "zone",  "acute", "brine", "coral", "dwarf", "ethos", "froze", "guava",
    "hasty", "icing", "jaunt", "kudos", "lucid", "mirth", "nadir", "ozone",
]

STATS_FILE = "wordle_stats.json"
MAX_ATTEMPTS = 6
WORD_LENGTH = 5


def load_stats():
    if os.path.exists(STATS_FILE):
        with open(STATS_FILE, "r") as f:
            return json.load(f)
    return {"played": 0, "won": 0, "current_streak": 0, "max_streak": 0,
            "guess_distribution": {str(i): 0 for i in range(1, MAX_ATTEMPTS + 1)}}

def save_stats(stats):
    with open(STATS_FILE, "w") as f:
        json.dump(stats, f, indent=2)

def update_stats(stats, won, attempts_used):
    stats["played"] += 1
    if won:
        stats["won"] += 1
        stats["current_streak"] += 1
        stats["max_streak"] = max(stats["max_streak"], stats["current_streak"])
        stats["guess_distribution"][str(attempts_used)] += 1
    else:
        stats["current_streak"] = 0

def show_stats(stats):
    played = stats["played"]
    won = stats["won"]
    pct = round((won / played) * 100) if played > 0 else 0
    print(f"\n{BOLD}── Statistics ──────────────────{RESET}")
    print(f"  Played:         {played}")
    print(f"  Win %:          {pct}%")
    print(f"  Current streak: {stats['current_streak']}")
    print(f"  Max streak:     {stats['max_streak']}")
    print(f"\n{BOLD}  Guess distribution:{RESET}")
    for i in range(1, MAX_ATTEMPTS + 1):
        count = stats["guess_distribution"].get(str(i), 0)
        bar = "█" * count if count > 0 else ""
        print(f"  {i}: {bar} {count}")
    print()


def get_feedback(guess, secret):
    result = [None] * WORD_LENGTH
    secret_remaining = list(secret)

    for i, (g, s) in enumerate(zip(guess, secret)):
        if g == s:
            result[i] = (g, GREEN)
            secret_remaining[i] = None

    for i, (g, color) in enumerate(result):
        if color is not None:
            continue
        if g in secret_remaining:
            result[i] = (g, YELLOW)
            secret_remaining[secret_remaining.index(g)] = None
        else:
            result[i] = (g, GRAY)

    return result

def render_feedback(feedback):
    colored = "".join(f"{color}{BOLD}{letter.upper()}{RESET}" for letter, color in feedback)
    symbols = "".join(
        "✅" if color == GREEN else "🟡" if color == YELLOW else "⬛"
        for _, color in feedback
    )
    return colored, symbols

def build_keyboard(guesses_feedback):
    priority = {GREEN: 3, YELLOW: 2, GRAY: 1}
    keyboard = {}
    for feedback in guesses_feedback:
        for letter, color in feedback:
            current = keyboard.get(letter)
            if current is None or priority[color] > priority[current]:
                keyboard[letter] = color
    return keyboard

def show_keyboard(keyboard):
    rows = ["qwertyuiop", "asdfghjkl", "zxcvbnm"]
    print()
    for row in rows:
        line = " ".join(
            f"{keyboard.get(c, RESET)}{BOLD}{c.upper()}{RESET}"
            for c in row
        )
        print("  " + line)
    print()


def validate_hard_mode(guess, previous_feedbacks):
    for feedback in previous_feedbacks:
        for i, (letter, color) in enumerate(feedback):
            if color == GREEN and guess[i] != letter:
                return False, f"Position {i+1} must be '{letter.upper()}' (revealed green)."
            if color == YELLOW and letter not in guess:
                return False, f"Must include '{letter.upper()}' (revealed yellow)."
    return True, ""


def play_game(hard_mode=False):
    secret = random.choice(WORD_LIST)
    guesses_feedback = []
    won = False

    mode_label = f"{BOLD}[HARD MODE]{RESET} " if hard_mode else ""
    print(f"\n{BOLD}{'─' * 40}{RESET}")
    print(f"  {mode_label}{BOLD}WORDLE CLONE{RESET}  –  Guess the 5-letter word!")
    print(f"  You have {MAX_ATTEMPTS} attempts.")
    print(f"{'─' * 40}{RESET}")
    print(f"  {GREEN}■{RESET} Correct position  {YELLOW}■{RESET} Wrong position  {GRAY}■{RESET} Not in word\n")

    for attempt in range(1, MAX_ATTEMPTS + 1):
        while True:
            try:
                guess = input(f"Attempt {attempt}/{MAX_ATTEMPTS}: ").strip().lower()
            except (EOFError, KeyboardInterrupt):
                print("\nGame aborted.")
                return won, attempt - 1

            if len(guess) != WORD_LENGTH:
                print(f"  ⚠  Please enter a {WORD_LENGTH}-letter word.\n")
                continue

            if not guess.isalpha():
                print("  ⚠  Letters only, please.\n")
                continue

            if hard_mode and guesses_feedback:
                ok, reason = validate_hard_mode(guess, guesses_feedback)
                if not ok:
                    print(f"  ⚠  Hard mode: {reason}\n")
                    continue

            break

        feedback = get_feedback(guess, secret)
        guesses_feedback.append(feedback)
        colored, symbols = render_feedback(feedback)
        print(f"           {colored}  {symbols}")

        show_keyboard(build_keyboard(guesses_feedback))

        if guess == secret:
            won = True
            print(f"  🎉 {GREEN}{BOLD}You got it in {attempt} {'guess' if attempt == 1 else 'guesses'}!{RESET}\n")
            break
    else:
        print(f"  💀 Out of attempts! The word was {BOLD}{secret.upper()}{RESET}.\n")

    return won, len(guesses_feedback)


def main():
    stats = load_stats()

    print(f"\n{BOLD}Welcome to Wordle Clone!{RESET}")

    mode_input = input("Enable hard mode? (y/n, default n): ").strip().lower()
    hard_mode = mode_input == "y"

    while True:
        won, attempts_used = play_game(hard_mode=hard_mode)
        update_stats(stats, won, attempts_used)
        save_stats(stats)
        show_stats(stats)

        again = input("Play again? (y/n): ").strip().lower()
        if again != "y":
            print(f"\n{BOLD}Thanks for playing! Goodbye.{RESET}\n")
            break

if __name__ == "__main__":
    main()
