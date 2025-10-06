with open("signal.txt", "r", encoding="utf-8") as f:
    data = f.read().lower()

length = 721
string = ""
N = len(data)
for i in range(N - length + 1):
    if (i == 0 or data[i - 1] == " ") and (i == N - length + 1 or data[i + length] == " "):
        string += data[i : i + length] + '\n\n'
        
with open('result.txt', 'a') as file:
    # Write the string followed by a newline
    file.write(string)