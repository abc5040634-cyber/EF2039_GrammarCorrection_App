from model_utils import GrammarCorrector


def main():
    print("=== Grammar Correction Assistant ===")
    print("Type 'exit' to quit.\n")

    # Create a grammar corrector instance
    corrector = GrammarCorrector()

    while True:
        # Get user input
        sentence = input("Enter a sentence: ")

        # Exit condition
        if sentence.strip().lower() in ("exit", "quit", "q"):
            print("Bye!")
            break

        # Get corrected sentence from the model
        corrected = corrector.correct(sentence)

        # Print result
        print(f"Corrected: {corrected}\n")


if __name__ == "__main__":
    main()
