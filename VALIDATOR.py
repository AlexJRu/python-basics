correct_password = "hacker123"
attempts = 3

for i in range(attempts):
    password = input("Enter your password: ")

    if password == correct_password:
        print("Access granted!")
        break
    else:
        print(f"Incorrect password. You have {attempts - i - 1} attempts left")

print("Program finished")