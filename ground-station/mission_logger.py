import csv
import os

def show_menu():
    print("Lupin Mission Logger")
    print("1. Add mission")
    print("2. Show all missions")
    print("3. Total people found")
    print("4. Quit")

missions = []

if os.path.exists("missions.csv"):
    with open("missions.csv", "r", newline="") as file:
        reader = csv.DictReader(file)
        missions = list(reader)

while True:
    show_menu()
    choice = input("Choose an option: ")

    if choice == "4":
        print("Goodbye")
        break
    
    elif choice == "1":
        location = input("Location: ")
        date = input("Date: ")

        while True:
            people = input("People Found: ")
            try:
                people = int(people)
                break
            except ValueError:
                print("It must be a number")

        notes = input("Notes: ")

        mission = {
            "location": location,
            "date": date,
            "people": people,
            "notes": notes,
        }
        missions.append(mission)
        print("Mission Saved!")

        with open("missions.csv", "w", newline= "") as file:
            writer =csv.DictWriter(file,fieldnames=["location", "date", "people", "notes"])
            writer.writeheader()
            writer.writerows(missions)

    elif choice == "2":
        if len(missions) == 0:
            print ("No missions")

        else:
            for mission in missions:
                print(f"Location: {mission['location']}")
                print(f"Date: {mission['date']}")
                print(f"People Found: {mission['people']}")
                print(f"Notes: {mission['notes']}")

    elif choice == "3":
        total = 0
        for mission in missions:
            try:
                total = total +int(mission["people"])
            except ValueError:
                print("This mission was skipped")
        print(f"Total people found: {total}")


    else:
        print("TBC")