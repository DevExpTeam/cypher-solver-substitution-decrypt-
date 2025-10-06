def substitute_letters(input_string, substitution_dict):
    """
    Substitute letters in the input string based on the substitution dictionary.
    
    :param input_string: The original string to modify.
    :param substitution_dict: A dictionary where keys are letters to be replaced,
                              and values are the letters to replace them with.
    :return: A new string with letters substituted.
    """
    output_string = ""
    for char in input_string:
        # Substitute the character if it's in the substitution dictionary
        output_string += substitution_dict.get(char, char)
    with open('output.txt', 'w') as file:
        file.write(output_string)

# Example usage
with open('signal.txt','r') as f:
    text = f.read()
substitutions = {
    'W': 'e',
    'U': 'a',
    'B': 't',
    'O': 'o',
    'E': 'i',
    'K': 'r',
    'J': 's',
    'Q': 'n',
    'T': 'h',
    'R': 'u'
}
result = substitute_letters(text, substitutions)
print(result)  # Output: jimmp pwrmd