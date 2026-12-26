from guessing_game import play_game
from word_counter import count_words

def main():
    while True:
        print("\n===== NUMBER GUESSING GAME & WORD COUNTER =====")
        print("1. Play Number Guessing Game")
        print("2. Count words in a text file")
        print("3. Exit")

        choice = input("Choose an option (1-3): ").strip()

        if choice == "1":
            play_game()
        elif choice == "2":
            filename = input("Enter the text file name (example: sample.txt): ").strip()
            try:
                total = count_words(filename)
                print(f"Total words: {total}")
            except FileNotFoundError:
                print("Error: File not found. Check the file name and try again.")
            except OSError as error:
                print(f"Could not read the file: {error}")
        elif choice == "3":
            print("Thank you for using the program!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")

if __name__ == "__main__":
    main()
