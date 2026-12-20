#this will take the user choice and store it as a variable
user_choice = input("Enter your choice ( A, B, C): ").strip().upper()
while user_choice not in ["A", "B", "C"]:
    print("Invalid input. Please choose A, B, or C.")
    user_choice = input("Enter your choice (A, B, or C): ").strip().upper()