x = input("When were you born? Give me your BIRTHYEAR: ")

try:
    year = int(x)
except ValueError:
    raise ValueError("Error, that is not a valid integer input.") # YOUR PERSONAL ERROR MESSAGE

if year >= 1900 and year <= 2024:
    print("Thank you.")
else:
    raise ValueError("That year is outside the accepted scope. ") # YOUR PERSONAL ERROR MESSAGE

print("You will be", 2024-year, "years old this year. ")