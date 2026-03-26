import csv
from datetime import date
import os

def add():
    response = input("Did you study today? (yes/no): ")
    if response.lower() in ["yes", "y","no", "n"]:
        studied= response.lower() in ["yes", "y"]
        
        with open(fname, mode='a', newline='') as file:
            writer = csv.writer(file)
            writer.writerow([date.today(), studied])

        if studied:
            print("Logged!")
        else:
            print("Logged as not studied.")
    else:
        print("Invalid response. Please enter 'yes' or 'no'.")


def show_streak():
    
    with open(fname, mode='r') as file:
        content = list(csv.reader(file))
        content = content[1:]  # Skip header
        streak = 0
        day=len(content)-1
        streak_breaker= True
        while streak_breaker and day >= 0:
            if (content[day][1])=="True":
                streak += 1
            else:
                streak_breaker = False
            day -= 1

        print(f"Current streak: {streak} days")

def already_logged():
    if not os.path.exists(fname):
        return False
    with open(fname, mode='r') as file:
        content = list(csv.reader(file))
        content = content[1:]  # Skip header
        if content[-1][0] == str(date.today()):
            return True
    return False

def main():
    while True:
        print("\nHabit Tracker")
        print("1. Add today's habit")
        print("2. Show current streak")
        print("3. Exit")
        choice = input("Choose an option: ")

        if choice == '1':
            if already_logged():
                print("You have already logged today's habit.")
            else:
                add()
        elif choice == '2':
            show_streak()
        elif choice == '3':
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please try again.")

#main
fname="habits.csv"
file_exists = os.path.exists(fname)
if not file_exists:
    with open(fname, mode='w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(["Date", "Studied"])
main()