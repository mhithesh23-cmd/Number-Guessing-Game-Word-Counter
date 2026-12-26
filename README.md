# Number Guessing Game & Word Counter

A beginner-friendly Python command-line project with two tools:

1. **Number Guessing Game** — guesses a randomly selected integer from 1 to 100 and gives higher/lower hints.
2. **Word Counter** — reads a UTF-8 `.txt` file and counts whitespace-separated words.

## Requirements
- Python 3.9 or newer
- No third-party packages required

## Run
Open this folder in VS Code, open the terminal, and run:

```powershell
python main.py
```

Choose option 1 to play or option 2 to count words. For the sample file, enter `sample.txt`.

## Run tests

```powershell
python -m unittest discover -s tests -v
```

## Project structure

- `main.py` — application menu
- `guessing_game.py` — random number game
- `word_counter.py` — text-file word counting function
- `sample.txt` — example input file
- `tests/` — automated tests
