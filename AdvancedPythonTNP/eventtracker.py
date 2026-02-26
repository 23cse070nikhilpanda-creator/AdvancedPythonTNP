from datetime import datetime
from zoneinfo import ZoneInfo   # Python 3.9+

# sets to store records
entered_student = set()
rejected_student = set()

# timezone (change if needed)
tz = ZoneInfo("Asia/Kolkata")

while True:
    print("\n1. enter student")
    print("2. reject student")
    print("3. view entered students")
    print("4. view rejected students")
    print("5. exit")

    choice = int(input("enter your choice: "))

    if choice == 1:
        name = input("enter student name to enter: ")
        name = name.lower().replace(" ", "")

        time_now = datetime.now(tz).strftime("%Y-%m-%d %H:%M:%S %Z")
        entered_student.add(f"{name} | {time_now}")

        print(name, "has entered the event at", time_now)

    elif choice == 2:
        name = input("enter student name to reject: ")
        name = name.lower().replace(" ", "")

        time_now = datetime.now(tz).strftime("%Y-%m-%d %H:%M:%S %Z")
        rejected_student.add(f"{name} | {time_now}")

        print(name, "has been rejected from the event at", time_now)

    elif choice == 3:
        print("entered students:")
        for s in entered_student:
            print(s)

    elif choice == 4:
        print("rejected students:")
        for s in rejected_student:
            print(s)

    elif choice == 5:
        print("break the loop")
        break

    else:
        print("invalid choice! please try again.")
