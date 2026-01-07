#!/usr/bin/env python3
"""
Run: python sujay.py
Produces a colorful centered greeting with a tiny sparkline.
"""

import os
import shutil
import datetime
import random
import math
import time

WIDTH = shutil.get_terminal_size((80, 20)).columns
COLORS = [31, 33, 32, 36, 34, 35]  # ANSI color codes

def colorize(text: str) -> str:
    return "".join(f"\033[{COLORS[i % len(COLORS)]}m{ch}\033[0m" for i, ch in enumerate(text))

def center(text: str) -> str:
    return text.center(WIDTH)

def sparkline(values):
    bars = "▁▂▃▄▅▆▇█"
    lo, hi = min(values), max(values)
    span = (hi - lo) or 1
    return "".join(bars[int((v - lo) / span * (len(bars) - 1))] for v in values)

def animate_forest_bird(frames: int = 120, delay: float = 0.055):
    """Improved ASCII scene: leafy tree + flapping bird across the sky."""
    # Cleaner, valid ASCII tree (simplified & stylized)
    raw_tree = [
        "          &&& &&  & &&",
        "      && & /& &|& ()|/ @, &&",
        "     & /(/&/&||/& /_/)_&/_&",
        "   &() & /&&|()|/& / '% & ()",
        "  &_/_&&_/ |& |&&/&__%_/_& &&",
        "&&   && &  &| &| /& & % ()& /&&",
        " ()&_---()& /&|&&-&&--%---()~",
        "     &&      |||",
        "              |||",
        "              |||",
        "              |||",
    ]
    colored_tree = []
    for line in raw_tree:
        line_col = line.replace('&', '\033[32m&\033[0m')
        line_col = line_col.replace('|||', '\033[38;5;94m|||\033[0m')
        colored_tree.append(line_col)

    # Bird flapping frames (escaped backslashes)
    bird_frames = [
        "  __",
        " \\(o>",
        "  \\\\o",
        "  /o>",
        " \\(o>",
        " <(o )>",
    ]

    sky_symbol = "~"
    sky_width = max(60, WIDTH)

    for i in range(frames):
        os.system('cls' if os.name == 'nt' else 'clear')
        print(center(colorize("Forest & Bird Live Animation")))
        print()
        sky_line = (sky_symbol * sky_width)[:sky_width]
        print(f"\033[36m{sky_line}\033[0m")
        bird_x = int(i / (frames - 1) * (sky_width - 12))
        bird = bird_frames[i % len(bird_frames)]
        print(" " * bird_x + f"\033[33m{bird}\033[0m\n")
        for tl in colored_tree:
            print(tl)
        ground = "\033[32m" + "_" * (sky_width // 2) + "\033[0m"
        print(ground)
        time.sleep(delay)
    print("\nAnimation complete.\n")

def play_guess_game():
    """Simple colorful number guessing game."""
    print('\n' + center(colorize('Mini Game: Guess The Number (1-50)')))
    secret = random.randint(1, 50)
    attempts = 7
    start = time.time()
    while attempts > 0:
        try:
            raw = input(f"Attempts {attempts}. Enter guess: ")
            guess = int(raw)
        except ValueError:
            print("Please enter a valid number.")
            continue
        if guess == secret:
            elapsed = time.time() - start
            score = int(1000 / (elapsed + (8 - attempts)))
            print(colorize(f"🎉 Correct! You found {secret} in {7 - attempts + 1} tries. Score: {score}"))
            break
        diff = abs(secret - guess)
        if diff <= 2:
            hint = '\033[31m🔥 Very close!\033[0m'
        elif diff <= 5:
            hint = '\033[33m🙂 Close.\033[0m'
        else:
            hint = '\033[34m❄️ Far.\033[0m'
        direction = 'Higher' if guess < secret else 'Lower'
        print(f"{hint} Try {direction}.")
        attempts -= 1
    else:
        print(colorize(f"Out of attempts! The number was {secret}."))
    print()
    again = input("Play again? (y/n): ").strip().lower()
    if again.startswith('y'):
        return play_guess_game()

def main():
    os.system("")  # Enable ANSI on Windows
    title = "✨ Welcome, Sujay ✨"
    subtitle = f"Generated at {datetime.datetime.now():%Y-%m-%d %H:%M:%S}"
    quote = "Code. Learn. Share. Repeat."
    print()
    print(center(colorize(title)))
    print(center(subtitle))
    print()
    print(center(colorize("Mood Sparkline")))
    data = [math.sin(x / 3) + random.uniform(-0.1, 0.1) for x in range(40)]
    print(center(sparkline(data)))
    print()
    print(center(colorize(quote)))
    print()
    for i in range(5):
        print(center("." * (i + 1)))
        time.sleep(0.12)
    # Prompt before animation so user can view previous output
    input("\nPress Enter for a tiny tree + bird animation...")
    animate_forest_bird()
    # Offer game
    if input("Play a quick number guessing game? (y/n): ").strip().lower().startswith('y'):
        play_guess_game()
    print(center(colorize("Done. Have a great day!")))

if __name__ == "__main__":
    main()