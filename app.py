total = 0

while True:
    new_expense = input("Enter the Value: ")
    if new_expense.lower() == "quit":
        print(f"FINAL Total Spent: ${total:.2f}")
        break

    try:
        total += float(new_expense)
        print(f"The Total Spent now is: ${total:.2f}")

    except ValueError:
        print("Invalid Data")