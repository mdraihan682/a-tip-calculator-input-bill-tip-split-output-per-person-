print("Welcome to the tip calculator!")

# Get inputs
bill = float(input("What was the total bill? $"))
tip_percent = float(input("How much tip would you like to give? 10, 12, or 15? "))
people = int(input("How many people to split the bill? "))

# Calculate
tip_amount = bill * (tip_percent / 100)
total_with_tip = bill + tip_amount
amount_per_person = total_with_tip / people

# Round and display
final_amount = round(amount_per_person, 2)
print(f"Each person should pay: ${final_amount:.2f}")

