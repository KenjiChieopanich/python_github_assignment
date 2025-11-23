#Welcome message
print("Welcome to my Python program!")

#Asks for input
hours = input("How many hours did you study today? ")

#Convert input to number/float
try:
    hours = float(hours)
except ValueError:
    print("Please enter a valid number for hours.")
    exit(1)

#Calculate weekly hours
weekly_hours = hours * 7

#Results output
print(f"You studied {weekly_hours} hours this week.")

