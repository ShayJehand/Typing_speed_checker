import time
import random


sentences = (
        "A quick brown fox jumps over the lazy dog.",
        "The sun rises in the east and sets in the west.",
        "Practice makes a man perfect in every field.",
        "Python is a popular and easy to learn language.",
        "Typing fast and accurately takes a lot of practice.",
        "The sky is clear and the weather is very pleasant.",
        "Hard work and dedication always lead to success.",
        "A journey of a thousand miles begins with a single step.",
        "Reading books every day improves your knowledge greatly.",
        "Consistency is the key to achieving your goals in life."
    )

while True:

    print("\n====Typing speed checker====")

    original_text= random.choice(sentences)

    print(original_text)

    start_time= time.time()

    print("-------------------------------")
    user_typed=input("Type the sentence. ")

    end_time= time.time()

    correct = 0
    for original_char, typed_char in zip(original_text, user_typed):
        if original_char == typed_char:
            correct += 1

    
    errors = len(original_text)- correct

    accuracy= (correct/len(original_text)) * 100

    gross_speed=len(user_typed.split())/((end_time-start_time)/60)

    net_speed = gross_speed - ((errors / 5) / ((end_time - start_time) / 60))
    print("Gross_speed:",round(gross_speed),"WPM")

    print("Net_speed:",round(net_speed),"WPM")

    print("Accuracy:",round(accuracy),"%")

    choice=input("Do you want to play again? (Yes/NO).").lower()

    if choice == "no":
        break
