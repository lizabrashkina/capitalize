def solve(s):
    word_list = s.split(" ")
    capitalized_list = []
    for word in word_list:
        word = word.capitalize()
        capitalized_list.append(word)
    text = ""
    for word in capitalized_list:
        text += word + " "
        
    print(text)

s = "liza brashkina"
solve(s)