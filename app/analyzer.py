from collections import Counter

def analyze_text(text):

    words = text.lower().split()

    total_words = len(words)
    unique_words = len(set(words))

    counter = Counter(words)

    most_common = counter.most_common(5)

    print("\n--- LexAI Report ---\n")

    print("Total Words:", total_words)
    print("Unique Words:", unique_words)

    print("\nTop 5 Frequent Words:")

    for word, count in most_common:
        print(f"{word}: {count}")