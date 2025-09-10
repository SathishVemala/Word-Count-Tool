from collections import Counter

def analyze_file(file_name):
    try:
        with open(file_name, "r", encoding="utf-8") as file:
            text = file.read()

        # Line count
        with open(file_name, "r", encoding="utf-8") as file:
            lines = file.readlines()

        num_lines = len(lines)
        num_chars = len(text)
        words = text.split()
        num_words = len(words)

        # Word frequency analysis (case-insensitive, removing punctuation)
        cleaned_words = [
            word.strip(".,!?;:()[]{}\"'").lower() for word in words
        ]
        word_freq = Counter(cleaned_words)

        # Display results
        print("\n📊 Text File Analysis Results")
        print(f"➡️ Lines: {num_lines}")
        print(f"➡️ Words: {num_words}")
        print(f"➡️ Characters: {num_chars}")

        print("\n🔝 Top 10 Most Common Words:")
        for word, freq in word_freq.most_common(10):
            print(f"{word}: {freq}")

    except FileNotFoundError:
        print("❌ Error: File not found. Please check the file name.")
    except PermissionError:
        print("❌ Error: Permission denied to read the file.")
    except Exception as e:
        print(f"⚠️ An unexpected error occurred: {e}")


def main():
    print("📝 Word Count & Frequency Analysis Tool")
    file_name = input("Enter the file name (e.g., sample.txt): ").strip()
    analyze_file(file_name)


if __name__ == "__main__":
    main()
