
# 1. Find duplicate elements in a list and display their count
my_list = [1, 2, 2, 3, 4, 4, 4, 5]
counts = {}
for item in my_list:
    if item in counts:
        counts[item] += 1
    else:
        counts[item] = 1
print("1. Duplicates:")
for item in counts:
    if counts[item] > 1:
        print(item, "appears", counts[item], "times")


# 2. Convert a list of names into a tuple and sort alphabetically
names = ["Zara", "Adam", "Mike", "Bella"]
names_tuple = tuple(sorted(names))
print("\n2. Sorted tuple:", names_tuple)


# 3. Most frequently occurring word in a sentence
sentence = "the cat and the dog and the bird"
words = sentence.split()
counts = {}
for word in words:
    if word in counts:
        counts[word] += 1
    else:
        counts[word] = 1
most_word = ""
most_count = 0
for word in counts:
    if counts[word] > most_count:
        most_word = word
        most_count = counts[word]
print("\n3. Most frequent word:", most_word, "(", most_count, "times )")


# 4. Separate vowels and consonants from a string
text = "Hello World"
vowels = ""
consonants = ""
for ch in text:
    if ch.isalpha():
        if ch.lower() in "aeiou":
            vowels += ch
        else:
            consonants += ch
print("\n4. Vowels:", vowels)
print("   Consonants:", consonants)


# 5. Find the common characters between two strings
s1 = "python"
s2 = "typhoon"
common = ""
for ch in s1:
    if ch in s2 and ch not in common:
        common += ch
print("\n5. Common characters:", common)


# 6. Remove duplicate words from a sentence
sentence = "this is is a test test sentence"
result = []
for word in sentence.split():
    if word not in result:
        result.append(word)
print("\n6. Without duplicates:", " ".join(result))


# 7. Find the longest word in a sentence
sentence = "Python programming is wonderful"
longest = ""
for word in sentence.split():
    if len(word) > len(longest):
        longest = word
print("\n7. Longest word:", longest)


# 8. Sort a list of tuples based on the second element
pairs = [(1, 3), (2, 1), (3, 2)]
pairs.sort(key=lambda t: t[1])
print("\n8. Sorted tuples:", pairs)


# 9. Find all numbers that occur more than once in a list
numbers = [1, 2, 3, 2, 4, 3, 5, 3]
repeated = []
for n in numbers:
    if numbers.count(n) > 1 and n not in repeated:
        repeated.append(n)
print("\n9. Numbers occurring more than once:", repeated)


# 10. Count the frequency of each word in a sentence
sentence = "to be or not to be"
freq = {}
for word in sentence.split():
    if word in freq:
        freq[word] += 1
    else:
        freq[word] = 1
print("\n10. Word frequency:")
for word in freq:
    print(word, ":", freq[word])