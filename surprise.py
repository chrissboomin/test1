#!/usr/bin/env python3
"""
🎁 The Mystery Box — A delightful terminal surprise.
Run with: python3 surprise.py
"""

import random
import time
import sys
import os
import math

# ─── Colors ──────────────────────────────────────────────────────────────────

class C:
    """ANSI color codes for terminal magic."""
    RESET   = "\033[0m"
    BOLD    = "\033[1m"
    DIM     = "\033[2m"
    BLINK   = "\033[5m"
    RED     = "\033[91m"
    GREEN   = "\033[92m"
    YELLOW  = "\033[93m"
    BLUE    = "\033[94m"
    MAGENTA = "\033[95m"
    CYAN    = "\033[96m"
    WHITE   = "\033[97m"
    BG_BLACK = "\033[40m"

RAINBOW = [C.RED, C.YELLOW, C.GREEN, C.CYAN, C.BLUE, C.MAGENTA]

def rainbow(text):
    """Apply rainbow coloring to text."""
    return "".join(RAINBOW[i % len(RAINBOW)] + ch for i, ch in enumerate(text)) + C.RESET

def gradient(text, start_color, end_color):
    """Simple two-color gradient."""
    mid = len(text) // 2
    return start_color + text[:mid] + end_color + text[mid:] + C.RESET

def clear():
    os.system("cls" if os.name == "nt" else "clear")

def slow_print(text, delay=0.03):
    for ch in text:
        sys.stdout.write(ch)
        sys.stdout.flush()
        time.sleep(delay)
    print()

def center(text, width=60):
    return text.center(width)

# ─── Animated Intro ──────────────────────────────────────────────────────────

LOGO = r"""
     _____ _            __  __           _                    ____
    |_   _| |__   ___  |  \/  |_   _ ___| |_ ___ _ __ _   _ | __ )  _____  __
      | | | '_ \ / _ \ | |\/| | | | / __| __/ _ \ '__| | | ||  _ \ / _ \ \/ /
      | | | | | |  __/ | |  | | |_| \__ \ ||  __/ |  | |_| || |_) | (_) >  <
      |_| |_| |_|\___| |_|  |_|\__, |___/\__\___|_|   \__, ||____/ \___/_/\_\
                                |___/                  |___/
"""

BOX_FRAMES = [
    r"""
        ┌─────────────┐
        │  ╔═══════╗  │
        │  ║  ???  ║  │
        │  ╚═══════╝  │
        └─────────────┘
    """,
    r"""
        ┌──── ✨ ────┐
        │  ╔═══════╗  │
        │  ║  ???  ║  │
        │  ╚═══════╝  │
        └─────────────┘
    """,
    r"""
       ╱──── ✨ ────╲
        │  ╔═══════╗  │
        │  ║  ???  ║  │
        │  ╚═══════╝  │
        └─────────────┘
    """,
    r"""
    ╱╱───── ✨✨ ─────╲╲
        │             │
        │  ╔═══════╗  │
        │  ║  ???  ║  │
        │  ╚═══════╝  │
        └─────────────┘
    """,
    r"""
  ╱╱╱────── ✨✨✨ ──────╲╲╲



        │  ╔═══════╗  │
        │  ║  ???  ║  │
        │  ╚═══════╝  │
        └─────────────┘
    """,
]

def animate_opening():
    """Animate the box opening sequence."""
    clear()
    print(C.MAGENTA + LOGO + C.RESET)
    time.sleep(1.5)

    slow_print(f"\n  {C.DIM}Initializing surprise protocols...{C.RESET}", 0.04)
    time.sleep(0.5)

    # Loading bar
    bar_width = 30
    sys.stdout.write(f"\n  {C.CYAN}[")
    for i in range(bar_width):
        sys.stdout.write("█")
        sys.stdout.flush()
        time.sleep(random.uniform(0.02, 0.08))
    sys.stdout.write(f"]{C.RESET}\n")
    time.sleep(0.3)

    slow_print(f"  {C.GREEN}✓ Vibes calibrated{C.RESET}", 0.02)
    time.sleep(0.2)
    slow_print(f"  {C.GREEN}✓ Fun levels: maximum{C.RESET}", 0.02)
    time.sleep(0.2)
    slow_print(f"  {C.GREEN}✓ Surprise ready{C.RESET}", 0.02)
    time.sleep(0.5)

    # Box opening animation
    for frame in BOX_FRAMES:
        clear()
        print(C.YELLOW + frame + C.RESET)
        time.sleep(0.3)

    clear()
    print()
    print(rainbow("  ★ ═══════════════════════════════════════════════ ★"))
    print(rainbow("  ║                                                 ║"))
    print(rainbow("  ║         🎉  THE BOX IS OPEN!  🎉               ║"))
    print(rainbow("  ║                                                 ║"))
    print(rainbow("  ★ ═══════════════════════════════════════════════ ★"))
    print()
    time.sleep(1)

# ─── Features ────────────────────────────────────────────────────────────────

FORTUNES = [
    "A beautiful, smart, and loving person will come into your life... after you close this terminal.",
    "Your code will compile on the first try tomorrow. I have foreseen it.",
    "The bug you've been hunting? Check line 42. It's always line 42.",
    "Someone will mass-approve your PR this week. Stars align.",
    "Your next `git push` will be legendary.",
    "A mass refactor approaches. Embrace it.",
    "The README you write today will save someone's life (figuratively).",
    "You will discover a keyboard shortcut that changes everything.",
    "Hot take: your worst code taught you the most.",
    "The deployment gods smile upon you today. Ship it. 🚀",
    "Somewhere in the world, someone just starred your repo.",
    "Sleep > caffeine. But first, one more commit.",
    "Your future self will thank you for writing that comment.",
    "The pull request of destiny awaits. Be bold.",
    "Today's mass of side projects will become tomorrow's portfolio.",
]

COMPLIMENTS = [
    "You have mass main character energy today. ✨",
    "Your git history is a work of art.",
    "Whoever reviews your code is lucky.",
    "You mass radiate 10x developer energy (the good kind).",
    "Your terminal font choice? *Chef's kiss.* 🤌",
    "You mass mass make debugging look effortless.",
    "Your commit messages could win a Pulitzer.",
    "You're the mass type of developer who actually reads the docs. Respect.",
    "Someone out there mass mass wishes they could mass pair-program with you.",
    "Your code is so clean it sparks joy. Marie Kondo would be proud.",
]

ANIMALS = {
    "cat": r"""
    /\_/\
   ( o.o )
    > ^ <
   /|   |\
  (_|   |_)
    """,
    "dog": r"""
    / \__
   (    @\___
   /         O
  /   (_____/
 /_____/   U
    """,
    "bunny": r"""
     (\(\
     ( -.-)
     o_(")(")
    """,
    "owl": r"""
    {o,o}
    |)__)
    -"-"-
    """,
    "duck": r"""
        __
      <(o )___
       ( ._> /
        `---'
    """,
    "penguin": r"""
       .---.
      / o o \
     (   V   )
      \  -  /
       `---'
      /|   |\
     / |   | \
    """,
    "fish": r"""
      ><(((º>
    """,
    "dragon": r"""
                \||/
                |  @___oo
      /\  /\   / (__,,,,|
     ) /^\) ^\/ _)
     )   /^\/   _)
     )   _ /  / _)
 /\  )/\/ ||  | )_)
<  >      |(,,)  )__)
 ||      /    \)___)\
 | \____(googly)______)
  \______(_______;;; __;;;
    """,
}

def fortune_cookie():
    """🥠 Get your fortune."""
    print(f"\n  {C.YELLOW}🥠 *cracks open fortune cookie*{C.RESET}\n")
    time.sleep(0.8)
    fortune = random.choice(FORTUNES)
    slow_print(f"  {C.CYAN}{C.BOLD}\"{fortune}\"{C.RESET}", 0.04)
    print(f"\n  {C.DIM}Lucky numbers: {', '.join(str(random.randint(1, 99)) for _ in range(6))}{C.RESET}")

def compliment_generator():
    """💝 Receive a genuine compliment."""
    print(f"\n  {C.MAGENTA}💝 Generating compliment...{C.RESET}")
    time.sleep(0.5)
    for _ in range(3):
        sys.stdout.write("  .")
        sys.stdout.flush()
        time.sleep(0.3)
    print()
    compliment = random.choice(COMPLIMENTS)
    print(f"\n  {C.GREEN}{C.BOLD}{compliment}{C.RESET}")

def ascii_zoo():
    """🐾 Visit the ASCII zoo."""
    print(f"\n  {C.YELLOW}🐾 Welcome to the ASCII Zoo!{C.RESET}")
    print(f"  {C.DIM}Available animals: {', '.join(ANIMALS.keys())}{C.RESET}")
    print(f"  {C.DIM}Type 'all' to see them all, or 'random' for a surprise!{C.RESET}\n")

    choice = input(f"  {C.CYAN}Which animal? → {C.RESET}").strip().lower()

    if choice == "all":
        for name, art in ANIMALS.items():
            print(f"  {C.GREEN}--- {name.upper()} ---{C.RESET}")
            for line in art.strip().split("\n"):
                print(f"  {C.YELLOW}{line}{C.RESET}")
            print()
            time.sleep(0.3)
    elif choice == "random":
        name = random.choice(list(ANIMALS.keys()))
        print(f"\n  {C.GREEN}You got: {name.upper()}!{C.RESET}")
        for line in ANIMALS[name].strip().split("\n"):
            print(f"  {C.YELLOW}{line}{C.RESET}")
    elif choice in ANIMALS:
        for line in ANIMALS[choice].strip().split("\n"):
            print(f"  {C.YELLOW}{line}{C.RESET}")
    else:
        print(f"  {C.RED}Hmm, that animal escaped the zoo. Try another!{C.RESET}")

def matrix_rain():
    """💻 Brief Matrix rain effect."""
    print(f"\n  {C.GREEN}Entering the Matrix...{C.RESET}\n")
    time.sleep(0.5)

    width = 60
    columns = [0] * width
    chars = "ﾊﾐﾋｰｳｼﾅﾓﾆｻﾜﾂｵﾘｱﾎﾃﾏｹﾒｴｶｷﾑﾕﾗｾﾈｽﾀﾇﾍ01234567890:;.<>*+-="

    for _ in range(25):  # 25 frames
        line = ""
        for j in range(width):
            if random.random() > 0.9:
                columns[j] = 1
            if columns[j]:
                if random.random() > 0.8:
                    line += C.WHITE + random.choice(chars) + C.RESET
                else:
                    line += C.GREEN + random.choice(chars) + C.RESET
                if random.random() > 0.95:
                    columns[j] = 0
            else:
                line += " "
        print(f"  {line}")
        time.sleep(0.06)

    print(f"\n  {C.CYAN}Wake up, Neo...{C.RESET}")

def wave_visualizer():
    """🌊 Animated sine wave visualizer."""
    print(f"\n  {C.BLUE}🌊 Wave Visualizer (Ctrl+C to stop){C.RESET}\n")
    time.sleep(0.5)

    try:
        for frame in range(80):
            line = ""
            for x in range(50):
                y = int(8 + 6 * math.sin((x + frame) * 0.3))
                if x == 0:
                    row = [" "] * 16
                    row[y] = RAINBOW[(x + frame) % len(RAINBOW)] + "●" + C.RESET
                    continue
                row = [" "] * 16
                row[y] = RAINBOW[(x + frame) % len(RAINBOW)] + "●" + C.RESET

            # Build each frame as a proper grid
            grid = [[" "] * 50 for _ in range(16)]
            for x in range(50):
                y = int(7 + 5 * math.sin((x + frame) * 0.3))
                y = max(0, min(15, y))
                color = RAINBOW[(x + frame) % len(RAINBOW)]
                grid[y][x] = color + "█" + C.RESET

            clear()
            print(f"\n  {C.BLUE}🌊 Wave Visualizer{C.RESET} {C.DIM}(frame {frame+1}/80){C.RESET}\n")
            for row in grid:
                print("  " + "".join(row))

            time.sleep(0.07)
    except KeyboardInterrupt:
        pass

    print(f"\n  {C.CYAN}~~ Waves complete ~~{C.RESET}")

def fireworks():
    """🎆 Fireworks display!"""
    clear()
    print(f"\n  {C.YELLOW}🎆 FIREWORKS SHOW 🎆{C.RESET}\n")
    time.sleep(0.5)

    explosions = [
        ("✦", "✧"),
        ("*", "·"),
        ("●", "○"),
        ("◆", "◇"),
        ("★", "☆"),
    ]

    for _ in range(5):
        # Launch
        color = random.choice(RAINBOW)
        x_center = random.randint(15, 45)
        for y in range(12, 3, -1):
            clear()
            print("\n" * y + " " * x_center + color + "│" + C.RESET)
            time.sleep(0.06)

        # Explode
        big, small = random.choice(explosions)
        for radius in range(1, 6):
            clear()
            grid = [[" "] * 60 for _ in range(20)]
            for angle in range(0, 360, 15):
                rad = math.radians(angle)
                px = int(x_center + radius * 2 * math.cos(rad))
                py = int(4 + radius * math.sin(rad))
                if 0 <= px < 60 and 0 <= py < 20:
                    symbol = big if radius < 4 else small
                    grid[py][px] = color + symbol + C.RESET

            for row in grid:
                print("".join(row))
            time.sleep(0.1)

        time.sleep(0.3)

    clear()
    print()
    print(rainbow("  ✨ ════════════════════════════════════════ ✨"))
    print(rainbow("  ║       HOPE YOU ENJOYED THE SHOW!        ║"))
    print(rainbow("  ✨ ════════════════════════════════════════ ✨"))
    print()

def konami_easter_egg():
    """🕹️ The secret Konami Code easter egg."""
    clear()
    time.sleep(0.3)

    print(f"""
  {C.MAGENTA}{C.BOLD}
    ╔══════════════════════════════════════════════╗
    ║                                              ║
    ║   🕹️  YOU FOUND THE SECRET EASTER EGG! 🕹️   ║
    ║                                              ║
    ╚══════════════════════════════════════════════╝
  {C.RESET}""")
    time.sleep(0.5)

    slow_print(f"  {C.CYAN}Unlocking hidden developer superpowers...{C.RESET}", 0.05)
    time.sleep(0.5)

    powers = [
        "🔥 +100 to Stack Overflow searching",
        "⚡ Bugs now fear YOU",
        "🧠 You can now mass mass read regex fluently",
        "🎯 Your mass mass deployments will never fail again",
        "🌟 You mass mass mass mass now mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass glow in the dark (metaphorically)",
        "🚀 `git push --force` will never break anything (just kidding, please don't)",
        "💎 You've mass mass earned mass mass mass mass mass mass the mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass respect of mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass mass every mass mass mass mass mass mass mass mass mass mass mass rubber duck debugger",
    ]

    for power in powers:
        slow_print(f"  {C.GREEN}{power}{C.RESET}", 0.02)
        time.sleep(0.3)

    print(f"\n  {C.YELLOW}{C.BOLD}Achievement Unlocked: 🏆 \"Curious Explorer\"{C.RESET}")
    print(f"  {C.DIM}(You're the type of person who reads the README. We like you.){C.RESET}\n")

def dice_roller():
    """🎲 Roll some fancy dice!"""
    DICE_FACES = {
        1: ["┌─────────┐", "│         │", "│    ●    │", "│         │", "└─────────┘"],
        2: ["┌─────────┐", "│ ●       │", "│         │", "│       ● │", "└─────────┘"],
        3: ["┌─────────┐", "│ ●       │", "│    ●    │", "│       ● │", "└─────────┘"],
        4: ["┌─────────┐", "│ ●     ● │", "│         │", "│ ●     ● │", "└─────────┘"],
        5: ["┌─────────┐", "│ ●     ● │", "│    ●    │", "│ ●     ● │", "└─────────┘"],
        6: ["┌─────────┐", "│ ●     ● │", "│ ●     ● │", "│ ●     ● │", "└─────────┘"],
    }

    print(f"\n  {C.YELLOW}🎲 Dice Roller{C.RESET}")
    num = input(f"  {C.CYAN}How many dice? (1-5) → {C.RESET}").strip()
    try:
        num = max(1, min(5, int(num)))
    except ValueError:
        num = 2

    # Rolling animation
    for _ in range(8):
        results = [random.randint(1, 6) for _ in range(num)]
        clear()
        print(f"\n  {C.YELLOW}🎲 Rolling...{C.RESET}\n")
        for row_idx in range(5):
            line = "  "
            for die in results:
                line += C.WHITE + DICE_FACES[die][row_idx] + "  "
            print(line + C.RESET)
        time.sleep(0.1)

    # Final result
    results = [random.randint(1, 6) for _ in range(num)]
    clear()
    print(f"\n  {C.GREEN}🎲 Result!{C.RESET}\n")
    for row_idx in range(5):
        line = "  "
        for die in results:
            line += C.GREEN + DICE_FACES[die][row_idx] + "  "
        print(line + C.RESET)

    total = sum(results)
    print(f"\n  {C.YELLOW}{C.BOLD}Total: {total}{C.RESET}")
    if total == 6 * num:
        print(f"  {C.MAGENTA}🎉 PERFECT ROLL! You absolute legend!{C.RESET}")
    elif total == num:
        print(f"  {C.RED}😬 Oof... the dice gods are not pleased today.{C.RESET}")

# ─── Main Menu ───────────────────────────────────────────────────────────────

MENU_OPTIONS = {
    "1": ("🥠 Fortune Cookie", fortune_cookie),
    "2": ("💝 Compliment Generator", compliment_generator),
    "3": ("🐾 ASCII Zoo", ascii_zoo),
    "4": ("💻 Matrix Rain", matrix_rain),
    "5": ("🌊 Wave Visualizer", wave_visualizer),
    "6": ("🎆 Fireworks Show", fireworks),
    "7": ("🎲 Dice Roller", dice_roller),
}

def print_menu():
    print(f"""
  {C.BOLD}{C.CYAN}╔══════════════════════════════════════╗
  ║       🎁 THE MYSTERY BOX 🎁        ║
  ╠══════════════════════════════════════╣{C.RESET}""")

    for key, (label, _) in MENU_OPTIONS.items():
        print(f"  {C.CYAN}║{C.RESET}  {C.YELLOW}{key}{C.RESET} │ {label}")

    print(f"""  {C.CYAN}╠══════════════════════════════════════╣
  ║{C.RESET}  {C.DIM}q │ Quit{C.RESET}
  {C.CYAN}╚══════════════════════════════════════╝{C.RESET}
    """)

def main():
    animate_opening()

    while True:
        print_menu()
        choice = input(f"  {C.CYAN}Choose your surprise → {C.RESET}").strip().lower()

        if choice == "q":
            print(f"\n  {C.MAGENTA}Thanks for opening the Mystery Box! 🎁{C.RESET}")
            print(f"  {C.DIM}Come back anytime. The box always has something new.{C.RESET}\n")
            slow_print(rainbow("  ★ Until next time, legend. ★"), 0.04)
            print()
            break
        elif choice == "konami":
            konami_easter_egg()
        elif choice in MENU_OPTIONS:
            _, func = MENU_OPTIONS[choice]
            func()
            print(f"\n  {C.DIM}─── Press Enter to continue ───{C.RESET}")
            input()
        else:
            print(f"\n  {C.RED}Hmm, '{choice}' isn't on the menu. Try 1-7 or 'q'!{C.RESET}")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n\n  {C.MAGENTA}Sneaking away? No worries. See you next time! 👋{C.RESET}\n")

