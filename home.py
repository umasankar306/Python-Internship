from collections import Counter


# 1. Find duplicate elements in a list and display their count
def find_duplicates_with_count(items):
    counts = Counter(items)
    return {item: n for item, n in counts.items() if n > 1}


# 2. Convert a list of names into a tuple and sort alphabetically
def names_to_sorted_tuple(names):
    return tuple(sorted(names, key=str.lower))


# 3. Most frequently occurring word in a sentence
def most_frequent_word(sentence):
    words = sentence.lower().split()
    word, count = Counter(words).most_common(1)[0]
    return word, count


# 4. Separate vowels and consonants from a string
def separate_vowels_consonants(text):
    vowels = [ch for ch in text if ch.lower() in "aeiou"]
    consonants = [ch for ch in text if ch.isalpha() and ch.lower() not in "aeiou"]
    return "".join(vowels), "".join(consonants)


# 5. Common characters between two strings
def common_characters(s1, s2):
    return sorted(set(s1.lower()) & set(s2.lower()) - {" "})


# 6. Remove duplicate words from a sentence (keeps first occurrence, order preserved)
def remove_duplicate_words(sentence):
    seen = set()
    result = []
    for word in sentence.split():
        if word.lower() not in seen:
            seen.add(word.lower())
            result.append(word)
    return " ".join(result)


# 7. Longest word in a sentence
def longest_word(sentence):
    return max(sentence.split(), key=len)


# 8. Sort a list of tuples based on the second element
def sort_by_second(tuples_list):
    return sorted(tuples_list, key=lambda t: t[1])


# 9. All numbers that occur more than once in a list
def numbers_occurring_more_than_once(numbers):
    return [n for n, c in Counter(numbers).items() if c > 1]


# 10. Frequency of each word in a sentence
def word_frequency(sentence):
    return dict(Counter(sentence.lower().split()))


if __name__ == "__main__":
    print("1.", find_duplicates_with_count([1, 2, 2, 3, 4, 4, 4, 5]))
    print("2.", names_to_sorted_tuple(["Zara", "adam", "Mike", "Bella"]))
    print("3.", most_frequent_word("the cat and the dog and the bird"))
    print("4.", separate_vowels_consonants("Hello World"))
    print("5.", common_characters("python", "typhoon"))
    print("6.", remove_duplicate_words("this is is a test test sentence"))
    print("7.", longest_word("Python programming is wonderful"))
    print("8.", sort_by_second([(1, 3), (2, 1), (3, 2)]))
    print("9.", numbers_occurring_more_than_once([1, 2, 3, 2, 4, 3, 5, 3]))
    print("10.", word_frequency("to be or not to be"))