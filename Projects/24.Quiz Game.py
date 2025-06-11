#Python quiz game

questions = (("What is SI unit of Temperature ?"),
             ("Who is the Father Of computer ?"),
             ("What is Hottest Planet in the Solar system ?"),
             ("Who is the CEO of Apple ?"),
             ("Who will be the Cheif minister of TamilNadu in 2026 ?"))

options = (("A.Celsius","B.Fahrenheit","C.Kelvin","D.Devin"),
           ("A.Newton","B.Charles Babbage","C.Einstein","D.Gandhi"),
           ("A.Venus","B.Earth","C.Mars","D.Mercury"),
           ("A.Elon Musk","B.Steve Jobs","C.Emilia Apple","D.Vijay"),
           ("A.J.Vijay","B.M.K.Stalin","C.Dhanush","D.EPS"))

answers = ("C","B","A","B","A")
guesses = [] # used a list function because it is changeable
question_num = 0
score = 0
for question in questions:
    print("--------------------")
    print(question)
    for option in options[question_num]:
        print(option)

    guess = input("Enter any options (A,B,C,D) : ").upper()
    guesses.append(guess)
    if guess == answers[question_num]:
        score += 1
        print("CORRECT!!!")
    else:
        print("INCORRECT")
        print(f"Option {answers[question_num]} is the correct answer.")

    question_num += 1

print("--------------------")
print("      RESULT!       ")
print("--------------------")
score = (score / question_num) * 100
print(f"Your  have scored is {score} percentage %.")



if score >= 40 :
    print("You Are PASSED!!")
else:
    print("You Are FAILED!!")


print("ANSWERS = ", end = " ")
for answer in answers:
    print(answer,end = " ")
print()
print("GUESS = ", end = " ")
for guess in guesses:
    print(guess, end = " " )
