import time
import random

# Sample sentences
sentences = [
    "Python is a powerful programming language",
    "Practice makes a person perfect",
    "Typing speed improves with regular practice",
    "Data science is the future of technology",
    "Artificial intelligence is transforming the world"
]


def calculate_accuracy(original, typed):
    correct_chars = 0

    for i in range(min(len(original), len(typed))):
        if original[i] == typed[i]:
            correct_chars += 1

    accuracy = (correct_chars / len(original)) * 100
    return accuracy


def typing_test():
    print("===== Typing Speed Test =====\n")

    sentence = random.choice(sentences)

    print("Type the following sentence:\n")
    print(sentence)
    print()

    input("Press Enter when you are ready...")

    start_time = time.time()

    typed_text = input("\nStart typing:\n")

    end_time = time.time()

    time_taken = end_time - start_time

    # Calculate WPM (words per minute)
    words = len(typed_text.split())
    wpm = (words / time_taken) * 60

    accuracy = calculate_accuracy(sentence, typed_text)

    print("\n===== Result =====")
    print(f"Time Taken: {time_taken:.2f} seconds")
    print(f"Typing Speed: {wpm:.2f} WPM")
    print(f"Accuracy: {accuracy:.2f}%")

    if accuracy >= 90:
        print("Excellent typing!")
    elif accuracy >= 70:
        print("Good job!")
    else:
        print("Keep practicing!")


typing_test()