def process_sentence():
    sentence = input("Enter a sentence: ")

    word_count = len(sentence.split())
    char_count = len(sentence)

    lower_case = sentence.lower()
    upper_case = sentence.upper()

    replaced_sentence = sentence.replace(" ", "_")

    print("\n--- ConvertedSentence ---")
    print(f"Original sentence: {sentence}")
    print(f"Word count: {word_count}")
    print(f"Character count: {char_count}")
    print(f"Lowercase: {lower_case}")
    print(f"Uppercase: {upper_case}")
    print(f"With underscores: {replaced_sentence}")
    print("-------------------------")

process_sentence()
