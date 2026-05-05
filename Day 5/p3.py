"""3. Longest Continuous Increasing Subsequence
Input: [1,2,2,3,4,1,2,3,4,5]
Output: 5 (length of longest increasing streak)
👉 Hint: Track current count vs max count
"""

def subsequence(array):
    current_count = 1
    max_count = 1

    for i in range (len(array)-1):
        if array[i] < array[i+1]:
            current_count += 1
        else: 
            current_count = 1

        if current_count > max_count:
            max_count = current_count
    
    return max_count

print(subsequence([1,2,2,3,4,1,2,3,4,5]))