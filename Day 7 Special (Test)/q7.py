def frequency(sentence):
    alphabet = 'abcdefghijklmnopqrstuvwxyz'
    list_frequency = [f"{i}: {str(sentence.count(i))}" for i in alphabet if not sentence.count(i)==0]

    return list_frequency

sentence = "aaaaa".lower()
print(frequency(sentence))