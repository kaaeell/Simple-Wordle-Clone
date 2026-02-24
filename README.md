# Simple Wordle Clone (Python) 🟩🟨⬛

A command-line Wordle game written in Python — now with color output, statistics tracking, hard mode, and a much bigger word list!

## Features

| Feature | Description |
|---|---|
| 🎨 **Color-coded output** | Green / Yellow / Gray letter feedback right in the terminal |
| ⌨️ **Live keyboard tracker** | See which letters you've used and their status after every guess |
| 📊 **Win/loss statistics** | Tracks games played, win %, streaks, and guess distribution — saved between sessions |
| 🔥 **Hard mode** | Correct (green) letters must stay in position; yellow letters must be reused |
| 🔄 **Play again** | Keep playing without restarting the script |
| 📖 **Expanded word list** | 100+ curated five-letter words (up from 10) |

## How It Works

A random 5-letter word is chosen each round. You have **6 attempts** to guess it. After each guess you get color-coded feedback:

| Color | Symbol | Meaning |
|---|---|---|
| 🟩 Green | ✅ | Correct letter, correct position |
| 🟨 Yellow | 🟡 | Correct letter, wrong position |
| ⬛ Gray | ⬛ | Letter not in the word |

### Example

```
── Attempt 1/6: bread
  B  R  E  A  D   ⬛🟡⬛✅⬛

  Q W E R T Y U I O P
  A S D F G H J K L
  Z X C V B N M

Attempt 2/6: ready
  R  E  A  D  Y   🟡🟡✅⬛⬛
...
```

## Hard Mode Rules

When hard mode is enabled:
- Any **green** letter must stay in the **same position** in all future guesses.
- Any **yellow** letter must be **included** somewhere in all future guesses.

## Statistics

After every game your stats are saved to `wordle_stats.json`:

```
── Statistics ──────────────────
  Played:         12
  Win %:          83%
  Current streak: 4
  Max streak:     7

  Guess distribution:
  1: █ 1
  2: ███ 3
  3: ████ 4
  4: ██ 2
  5:  0
  6:  0
```

## Getting Started

No external dependencies required — just Python 3.6+.

```bash
git clone https://github.com/kaaeell/Simple-Wordle-Clone.git
cd Simple-Wordle-Clone
python "Simple Wordle Clone.py"
```

> **Note:** Color output works on macOS, Linux, and Windows Terminal. Classic Windows Command Prompt may not render ANSI colors.

## Project Structure

```
Simple-Wordle-Clone/
├── Simple Wordle Clone.py   # Main game script
├── wordle_stats.json        # Auto-created on first play
├── README.md
└── LICENSE
```

## Roadmap / Ideas

- [ ] Load word list from an external `words.txt` file
- [ ] GUI version using `tkinter` or a web front-end
- [ ] Daily word mode (same word for everyone each day)
- [ ] Difficulty selector (4-letter or 6-letter words)

## Contributing

Contributions are welcome! Feel free to open an issue or submit a pull request.

## License

This project is open source and available under the [MIT License](LICENSE).
