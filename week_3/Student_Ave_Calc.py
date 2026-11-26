# Student_Ave_Calc.py
# Calculates the average of three quiz marks and shows Pass/Fail.

choice = "y"

# Repeat the program as long as the user chooses "y" (continue)
while choice.lower() == "y":

    # Get the three quiz marks from the user and convert them to numbers
    quiz_1 = float(input("Enter Quiz 1 mark: "))
    quiz_2 = float(input("Enter Quiz 2 mark: "))
    quiz_3 = float(input("Enter Quiz 3 mark: "))

    # Add the three marks and divide by 3 to get the average
    average = (quiz_1 + quiz_2 + quiz_3) / 3
    print(f"Average mark: {average:.2f}")

    # Selection: an average of 50 or above is a pass, below 50 is a fail
    if average >= 50:
        print("Result: PASS")
    else:
        print("Result: FAIL")

    # Ask whether to enter another student's marks (Y continues, N stops the loop)
    choice = input("Continue? Select Y/N: ")

print("Program Ended")
