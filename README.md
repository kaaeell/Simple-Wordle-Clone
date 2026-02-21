# Simple Wordle Clone (Python)

A simple command-line Wordle game written in Python. Guess the hidden word before you run out of attempts!

## How It Works

A random word is selected from a built-in word list. You have **6 attempts** to guess the correct word. After each guess, you'll receive feedback on your letters:

| Symbol | Meaning |
|--------|---------|
| `C` | ✅ Correct letter, correct position |
| `W` | 🟡 Correct letter, wrong position |
| `X` | ❌ Letter not in the word |

### Example

```
Welcome to Wordle!
Guess the 5-letter word. You have 6 attempts.

Attempt 1: bread
XCCXW

Attempt 2: trust
XXXXX

Attempt 3: ready
XCCWX
...
```

## Word List

The current word list contains 10 five-letter words:

`apple`, `house`, `bread`, `light`, `happy`, `table`, `water`, `music`, `plant`, `world`

You can expand the list by editing the `word_list` variable in `wordle.py`.

## Contributing

Contributions are welcome! Some ideas for improvements:

- Add a larger word list or load words from a file
- Add color-coded terminal output
- Track win/loss statistics across sessions
- Add a hard mode

Feel free to open an issue or submit a pull request!

## License

This project is open source and available under the [MIT License](LICENSE).