print("Welcome to General Knowledge Quiz!")

score = 0

answer = input("1. What is the capital of Pakistan?\nA. Karachi\nB. Islamabad\nC. Lahore\nEnter your answer: ")

if answer.lower() == "b":
    print("Correct!")
    score = score + 1
else:
    print("Wrong! The correct answer is Islamabad.")

answer = input("\n2. Which planet is called the Red Planet?\nA. Venus\nB. Mars\nC. Jupiter\nEnter your answer: ")

if answer.lower() == "b":
    print("Correct!")
    score = score + 1
else:
    print("Wrong! The correct answer is Mars.")

answer = input("\n3. How many days are there in a week?\nA. 5\nB. 6\nC. 7\nEnter your answer: ")

if answer.lower() == "c":
    print("Correct!")
    score = score + 1
else:
    print("Wrong! The correct answer is 7.")

print("\nQuiz Finished!")
print("Your Final Score is:", score, "/3")