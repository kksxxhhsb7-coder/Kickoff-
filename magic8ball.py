#!/usr/bin/env python3
"""
Magic 8-Ball Fortune Teller
Ask a yes/no question and receive mystical guidance!
"""

import random
import sys
import time

# ASCII art for the Magic 8-Ball
MAGIC_8_BALL = """
        ████████████████
      ██                ██
    ██    ██████████      ██
   ██   ██          ██     ██
  ██   ██   ██████   ██     ██
  ██   ██   ██  ██   ██     ██
  ██   ██   ██████   ██     ██
   ██   ██          ██     ██
    ██    ██████████      ██
      ██                ██
        ████████████████
"""

SHAKING_FRAMES = [
    "   🎱 Shaking the ball",
    "   🎱  Shaking the ball.",
    "   🎱   Shaking the ball..",
    "   🎱    Shaking the ball...",
]

# Classic Magic 8-Ball responses
POSITIVE_RESPONSES = [
    "It is certain.",
    "It is decidedly so.",
    "Without a doubt.",
    "Yes, definitely.",
    "You may rely on it.",
    "As I see it, yes.",
    "Most likely.",
    "Outlook good.",
    "Yes.",
    "Signs point to yes.",
]

NEUTRAL_RESPONSES = [
    "Reply hazy, try again.",
    "Ask again later.",
    "Better not tell you now.",
    "Cannot predict now.",
    "Concentrate and ask again.",
]

NEGATIVE_RESPONSES = [
    "Don't count on it.",
    "My reply is no.",
    "My sources say no.",
    "Outlook not so good.",
    "Very doubtful.",
]

ALL_RESPONSES = POSITIVE_RESPONSES + NEUTRAL_RESPONSES + NEGATIVE_RESPONSES


def print_slow(text, delay=0.03):
    """Print text character by character for dramatic effect."""
    for char in text:
        print(char, end='', flush=True)
        time.sleep(delay)
    print()


def shake_animation():
    """Show a shaking animation."""
    for _ in range(2):
        for frame in SHAKING_FRAMES:
            print(f"\r{frame}", end='', flush=True)
            time.sleep(0.3)
    print("\r" + " " * 40 + "\r", end='')


def get_fortune():
    """Return a random Magic 8-Ball response."""
    return random.choice(ALL_RESPONSES)


def display_answer(answer):
    """Display the answer with dramatic flair."""
    print("\n" + "=" * 40)
    print("   🔮 THE MAGIC 8-BALL SPEAKS 🔮")
    print("=" * 40)
    print()
    print_slow(f"   >>> {answer} <<<")
    print()
    print("=" * 40 + "\n")


def interactive_mode():
    """Run the Magic 8-Ball in interactive mode."""
    print(MAGIC_8_BALL)
    print_slow("Welcome to the MAGIC 8-BALL!")
    print_slow("Ask me any yes/no question, and I shall reveal the truth.")
    print("(Type 'quit' or 'exit' to leave)\n")

    while True:
        try:
            question = input("🎱 Ask your question: ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\n\nThe spirits bid you farewell!")
            break

        if not question:
            print("Please ask a question!\n")
            continue

        if question.lower() in ('quit', 'exit', 'q'):
            print_slow("\nThe spirits bid you farewell!")
            break

        shake_animation()
        answer = get_fortune()
        display_answer(answer)


def single_question_mode(question):
    """Answer a single question passed as argument."""
    print(f"\n🎱 Your question: {question}\n")
    shake_animation()
    answer = get_fortune()
    display_answer(answer)


def main():
    """Main entry point."""
    if len(sys.argv) > 1:
        question = ' '.join(sys.argv[1:])
        single_question_mode(question)
    else:
        interactive_mode()


if __name__ == "__main__":
    main()
