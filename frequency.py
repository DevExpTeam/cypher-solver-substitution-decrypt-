from collections import Counter

# Read the entire ciphertext
with open('signal.txt','r') as f:
    text = f.read().lower()

# # Count frequencies
# freq = Counter(text)

# # Print in alphabetical order
# for L in map(chr, range(65,91)):
#     count = freq[L]
#     print(f"{L}: {count:5d}")

# Sorting the Counter by frequency
sorted_freq = Counter(text.replace(" ", "")).most_common()
top_ten_elements = [item[0] for item in sorted_freq][:10]

print(top_ten_elements)

# Display the sorted frequencies
for letter, freq in sorted_freq:
    print(f"{letter}: {freq}")