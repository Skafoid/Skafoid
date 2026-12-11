import random
words = []
word = ''
print("Введите слова. Для завершения введите пустую строку.")
while word != "0":
    word = input("Введите слово: ")
    words.append(word)
    random_words = random.sample(words, len(words))
for word in random_words
    if word !='0':
        print()
