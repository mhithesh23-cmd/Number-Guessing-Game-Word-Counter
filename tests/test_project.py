import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from word_counter import count_words
from guessing_game import play_game

class WordCounterTests(unittest.TestCase):
    def test_counts_words(self):
        with tempfile.TemporaryDirectory() as folder:
            file_path = Path(folder) / "sample.txt"
            file_path.write_text("Python is fun\nCount these words.", encoding="utf-8")
            self.assertEqual(count_words(file_path), 6)

    def test_empty_file(self):
        with tempfile.TemporaryDirectory() as folder:
            file_path = Path(folder) / "empty.txt"
            file_path.write_text("", encoding="utf-8")
            self.assertEqual(count_words(file_path), 0)

    def test_missing_file(self):
        with tempfile.TemporaryDirectory() as folder:
            missing = Path(folder) / "missing.txt"
            with self.assertRaises(FileNotFoundError):
                count_words(missing)

class GuessingGameTests(unittest.TestCase):
    @patch("builtins.input", side_effect=["50", "25"])
    @patch("guessing_game.random.randint", return_value=25)
    def test_game_hints_and_correct_guess(self, mocked_random, mocked_input):
        play_game()

if __name__ == "__main__":
    unittest.main()
