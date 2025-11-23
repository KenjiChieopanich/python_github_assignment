
print("Welcome to my Python program!")

hours = input("How many hours did you study today? ")

try:
    hours = float(hours)
except ValueError:
    print("Please enter a valid number for hours.")
    exit(1)

hours = float(hours) 
weekly_hours = hours * 7

weekly_hours = hours * 7
print(f"You studied {weekly_hours} hours this week.")
