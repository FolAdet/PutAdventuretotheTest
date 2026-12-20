def user_choice():
    while True:
        choice = input("Select your action (A, B, C): ")
        choice = choice.strip().upper()

        if choice in ("A", "B", "C"):
            return choice

        print("Invalid selection. Please try again.")
