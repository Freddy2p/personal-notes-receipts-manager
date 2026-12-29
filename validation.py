# Function to prevent empty input
def get_non_empty_input(prompt):
    while True:
        value = input(prompt).strip()

        if value:
            return value

        print("This field cannot be empty. Please try again.")

        # Function to validate receipt amount
def get_valid_amount():
    while True:
        amount = input("Enter amount: ").strip()

        try:
            amount = float(amount)

            if amount > 0:
                return amount

            print("Amount must be greater than zero.")

        except ValueError:
            print("Please enter a valid number.")