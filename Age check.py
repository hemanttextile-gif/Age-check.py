try:
    age = int(input("Enter your age: "))
    if age % 2 == 0:
        print("Your age is even")
    else:
        print("Your age is odd")
except ValueError:
    print("Invalid input! Please enter a whole number.")
except Exception as e:
    print(f"An unexpected error occurred: {e}")
