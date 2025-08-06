#aj hum bnaye gy , kon banay ga crore pati

from multiprocessing import Value
import random
import tkinter as tk



questions = [
  {
    "Question": "Who wrote the national anthem of Pakistan",
    "Options": ["Allama Iqbal", "Hafeez Jullundhri", "Faiz Ahmed Faiz", "Ahmed Faraz"],
    "Answer": "Hafeez Jullundhri"
  },
  {
    "Question": "What is the capital city of Pakistan",
    "Options": ["Lahore", "Karachi", "Islamabad", "Peshawar"],
    "Answer": "Islamabad"
  },
  {
    "Question": "Who was the first Prime Minister of Pakistan",
    "Options": ["Liaquat Ali Khan", "Zulfikar Ali Bhutto", "Ayub Khan", "Muhammad Ali Bogra"],
    "Answer": "Liaquat Ali Khan"
  },
  {
    "Question": "Which is the largest province of Pakistan by area",
    "Options": ["Punjab", "Sindh", "Khyber Pakhtunkhwa", "Balochistan"],
    "Answer": "Balochistan"
  },
  {
    "Question": "What is the national language of Pakistan",
    "Options": ["Urdu", "Punjabi", "Sindhi", "Pashto"],
    "Answer": "Urdu"
  },
  {
    "Question": "Who is known as the Father of the Nation in Pakistan",
    "Options": ["Allama Iqbal", "Liaquat Ali Khan", "Muhammad Ali Jinnah", "Ayub Khan"],
    "Answer": "Muhammad Ali Jinnah"
  },
  {
    "Question": "In which year did Pakistan become independent",
    "Options": ["1945", "1946", "1947", "1948"],
    "Answer": "1947"
  },
  {
    "Question": "Which is the national animal of Pakistan",
    "Options": ["Lion", "Markhor", "Leopard", "Chinkara"],
    "Answer": "Markhor"
  },
  {
    "Question": "What is the currency of Pakistan",
    "Options": ["Rupee", "Taka", "Dinar", "Riyal"],
    "Answer": "Rupee"
  },
  {
    "Question": "Which sea is located to the south of Pakistan",
    "Options": ["Red Sea", "Arabian Sea", "Caspian Sea", "Black Sea"],
    "Answer": "Arabian Sea"
  }
]


def validateInteger(a):
    while True:
        try:
            c = input(f"Enter {a} ")
        except ValueError:
            print("Please enter a valid integer.")
        return int(c)
    

def getRandomQuestion():
    return random.choice(questions)
def main():
     print("""--------------
 Game Started
--------------""")
     points = 0
     questionCount = 0
     totalQuestions = 10
     print(""" Menu:
 1.Play Game
 2.Exit game
--------------""")
     choice = validateInteger("your choice: ")
     print("--------------")
     while totalQuestions != 0:
        questionData = random.choice(questions)
 
        if choice == 1:
            q = questionData["Question"]
            a = questionData["Options"]
            ca = questionData["Answer"]
            
            
            print(f" Your question is: {q}")
            print("--------------")
            print(f" Options are: {a}")
            print("--------------")
            answer = input(" Enter your answer: ")
            print("--------------")
            questionCount += 1
            totalQuestions -= 1
            if answer.strip().lower() == ca.strip().lower():
                print(" Congratulations! You answered correctly.")
                print("--------------")
                print()
                print("--------------")
                print(" You won 50 Points!")
                points = points + 50
                print(f" Your total points are: {points}")
                print("--------------")
                print(f" Questions left: {totalQuestions}")
                print("--------------")
                print(" Do you want to continue the game? (yes/no)")
                print("--------------")
                cntinue = input().strip().lower()
                print("--------------")
                if cntinue == "yes":
                    print()
                    continue;
                elif cntinue == "no":
                    print(" Exiting the game. See you next time!")
                    return 0
                else:
                    print(" Invalid input")
            else:
                print(" Sorry, that's incorrect.")
                print(f" The correct answer was: {ca}")
                print(" You lost the game. Better luck next time!")
                print(f" Your total points are: {points}")
                return 0;

        elif choice == 2:
            print(" Are you sure you want to exit? (yes/no)")
            choice = input().strip().lower()
            if choice == "yes":
                print("--------------")
                print(" Exiting the game. See you next time!")
                print("--------------")
                return 0
            else:
                print("--------------")
                print(" Good to see you back!")
                print("--------------")
     else:
         print("--------------")
         print("You answered all question correctly!- PKR 1000000000 have been credited to your account!")
         print("--------------")

main()




