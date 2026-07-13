try:
    text = open("input.txt").read()
except FileNotFoundError:
    text = "To be or not to be. That is the question." 

sorted_lst = sorted(set(text))

def encode(word: str) -> list[int]:
    lst = []
    for letter in word: 
        if letter in sorted_lst:
            lst.append(sorted_lst.index(letter))
        else:
            raise ValueError(f"Character '{letter}' was not found in the input.txt vocabulary!")
    return lst 

def decode(lst: list[int]) -> str:
    word = ""
    for number in lst:
        word += sorted_lst[number]
    return word

test = "To be or not to be"

if all(char in sorted_lst for char in test):
    assert decode(encode(test)) == test
    print("Success! Encoding and decoding match perfectly.")
else:
    print("Test failed: Your 'test' string contains characters not found in 'input.txt'.")
