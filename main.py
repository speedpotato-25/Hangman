from operator import truediv

import requests
import time
import random

#variables/dicts/lists
missing_dict = {}
health = 6
guess_bool = False



print("""" 
 _                                             
| |                                            
| |__   __ _ _ __   __ _ _ __ ___   __ _ _ __  
| '_ \ / _` | '_ \ / _` | '_ ` _ \ / _` | '_ \ 
| | | | (_| | | | | (_| | | | | | | (_| | | | |
|_| |_|\__,_|_| |_|\__, |_| |_| |_|\__,_|_| |_|
                    __/ |                      
                   |___/                     """)


try:
    response_json = requests.get("https://random-word-api.herokuapp.com/word?number=1")
    response = response_json.json()
    word = response[0]
    full_word = word
    word_list = list(word)
    amount = int(len(word)/2.5)
    missing_words = len(word) - amount
    print(amount, full_word) #temp thing for testing
    hello = random.sample(range(len(word)),missing_words)
    for x in range(missing_words):
        missing_dict[hello[x]] = word_list[hello[x]]
        word_list[hello[x]] = "_"
    word = str("".join(word_list)) #turns the word list back into a str
    print(missing_dict) #temp thing for testing purposes
    print(word)
    while full_word != word and health > 0: # guessing
        guess_bool = False
        print(f"You have {health} guesses left")
        guess = input("Guess a letter: ")
        for index, letter in missing_dict.items():
            if guess == letter:
                word_list[index] = letter
                word = str("".join(word_list))
                print(word)
                guess_bool = True
        if guess_bool == False:
            health -= 1
    if health == 0:
        print(""""     _                      
                      | |                     
  _   _  ___  _   _   | | ___   ___  ___  ___ 
 | | | |/ _ \| | | |  | |/ _ \ / _ \/ __|/ _ 
 | |_| | (_) | |_| |  | | (_) | (_) \__ \  __/
  \__, |\___/ \__,_|  |_|\___/ \___/|___/\___|
   __/ |                                      
  |___/                                       """)
    else:
        print(""""             _       
                              (_)      
  _   _  ___  _   _  __      ___ _ __  
 | | | |/ _ \| | | | \ \ /\ / / | '_ \ 
 | |_| | (_) | |_| |  \ V  V /| | | | |
  \__, |\___/ \__,_|   \_/\_/ |_|_| |_|
   __/ |                               
  |___/                                """)
except Exception as e: #error screen
    print("something went wrong")