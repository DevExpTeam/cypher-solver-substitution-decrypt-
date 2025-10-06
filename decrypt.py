from cipher_solver.simple import SimpleSolver
from collections import Counter

def count_matching_indices(arr1, arr2):
    count = 0
    for i in range(len(arr1)):
        if arr1[i] == arr2[i]:
            count += 1
    return count

def count_overlapping_elements(arr1, arr2):
    counter1 = Counter(arr1)
    counter2 = Counter(arr2)
    overlap = counter1 & counter2  # This gives the intersection
    return sum(overlap.values())

with open("signal.txt", "r", encoding="utf-8") as f:
    data = f.read().lower()

freq_array = ['e', 'a', 't', 'o', 'i', 'r', 's', 'n', 'h', 'u']
length = 721
N = len(data)
for i in range(N - length + 1):
    # if (i == 0 or data[i - 1] == " ") and (i == N - length + 1 or data[i + length] == " "):
        s = SimpleSolver(data[i : i + length])
        s.solve()
        text = s.plaintext()
        sorted_freq = Counter(text.replace(" ", "")).most_common()
        top_ten_elements = [item[0] for item in sorted_freq][:10]
        if count_matching_indices(top_ten_elements, freq_array) > 7:
            print(s.plaintext())
            # break
        
