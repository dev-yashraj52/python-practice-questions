"""5. Find First Non-Repeating Character
"aabbcdeff" → c
👉 Hint: Two loops or dictionary
"""

def firstNRC(input_string):
    flag = 0

    for i in range(len(input_string)-1):
        count = 0
        for j in range(len(input_string)):
            if input_string[i] == input_string[j]:
                count +=1
        if count == 1:
            return input_string[i]


print(firstNRC("aabbccfcf"))