# CLAUDE.md - AI Assistant Guide for Magic 8-Ball Project

## Project Overview

This is a **Magic 8-Ball Fortune Teller** - a fun Python command-line application that answers yes/no questions with classic Magic 8-Ball responses. The project emphasizes simplicity, entertainment value, and clean Python code.

## Repository Structure

```
Kickoff-/
├── magic8ball.py    # Main application - the Magic 8-Ball fortune teller
├── README.md        # User-facing documentation and usage instructions
├── .gitignore       # Git ignore patterns for Python projects
└── CLAUDE.md        # This file - AI assistant guidelines
```

## Codebase Architecture

### magic8ball.py

The main application file (`magic8ball.py`) is organized into:

1. **Constants** (lines 12-63):
   - `MAGIC_8_BALL`: ASCII art display
   - `SHAKING_FRAMES`: Animation frames for the shaking effect
   - `POSITIVE_RESPONSES`: 10 affirmative answers
   - `NEUTRAL_RESPONSES`: 5 non-committal answers
   - `NEGATIVE_RESPONSES`: 5 negative answers
   - `ALL_RESPONSES`: Combined list of all 20 responses

2. **Display Functions**:
   - `print_slow()`: Dramatic character-by-character text printing
   - `shake_animation()`: Terminal animation for "shaking" the ball
   - `display_answer()`: Formatted answer output with decorations

3. **Core Logic**:
   - `get_fortune()`: Returns a random response from the 20 possibilities
   - `interactive_mode()`: REPL-style continuous question answering
   - `single_question_mode()`: One-shot mode for CLI arguments
   - `main()`: Entry point that routes to appropriate mode

## Development Workflow

### Running the Application

```bash
# Interactive mode
python3 magic8ball.py

# Single question mode
python3 magic8ball.py "Your question here"
```

### Dependencies

- **Python 3.x** (uses only standard library)
- Required modules: `random`, `sys`, `time` (all built-in)

### No External Dependencies

This project intentionally has no external dependencies. Keep it that way unless absolutely necessary.

## Code Conventions

### Python Style

- Use **snake_case** for functions and variables
- Use **UPPER_SNAKE_CASE** for constants
- Include docstrings for all functions
- Keep the shebang line: `#!/usr/bin/env python3`

### Project Principles

1. **Simplicity**: Keep the codebase minimal and focused
2. **No external dependencies**: Use only Python standard library
3. **Entertainment value**: Maintain the fun, whimsical nature of the app
4. **Clean output**: Ensure terminal output is visually appealing

### File Organization

- Keep all core logic in `magic8ball.py`
- Only create additional files if truly necessary (e.g., tests)
- Avoid over-engineering for what is meant to be a fun, simple project

## Git Conventions

### Commit Messages

- Use present tense ("Add feature" not "Added feature")
- Be descriptive but concise
- Example: "Add Magic 8-Ball Fortune Teller"

### Branch Naming

- Feature branches: `feature/description`
- Bug fixes: `fix/description`
- Claude AI branches: `claude/session-identifier`

## Testing

Currently no automated tests exist. If adding tests:

```bash
# Suggested structure
tests/
└── test_magic8ball.py
```

Test considerations:
- `get_fortune()` should return a string from `ALL_RESPONSES`
- Response lists should contain exactly 20 total responses
- Both modes (interactive and single-question) should work

## Common Tasks for AI Assistants

### Adding New Responses

1. Identify category (positive, neutral, or negative)
2. Add to the appropriate list constant
3. Verify the total count remains balanced

### Modifying Display

- ASCII art is in `MAGIC_8_BALL` constant
- Animation frames are in `SHAKING_FRAMES`
- Output formatting is in `display_answer()`

### Adding Features

When adding features, maintain:
- Zero external dependencies policy
- Entertainment/fun factor
- Clean terminal output
- Simple, readable code

## Important Notes

- The `time.sleep()` calls create deliberate delays for effect
- The app handles `KeyboardInterrupt` and `EOFError` gracefully
- Exit commands: 'quit', 'exit', or 'q' (case-insensitive)

## What NOT to Do

- Don't add heavy dependencies for a simple CLI toy
- Don't remove the fun/whimsical elements
- Don't over-engineer or add unnecessary abstractions
- Don't break the existing two modes (interactive and single-question)
