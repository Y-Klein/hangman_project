import random



def choose_secret_word(word:list[str]) -> str:
    my_index = random.randint(0,len(word)-1)
    return word[my_index]

