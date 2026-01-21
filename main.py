from datetime import datetime

program = True

while program:

    name = input("Enter Your Name For Attendance : ").upper()

    now = datetime.now()
    current_time = now.strftime("%Y-%m-%d %H:%M:%S")

    file = open("Attendance_Sheet.txt", "+a")
    file.seek(0)

    already_marked = False

    for line in file:
        if name in line and current_time[:10] in line:
            already_marked = True
            break

    if already_marked:
        print("Attendance already marked Today !")
    else:
        file.write(name + " - " + current_time + "\n")
        print("Attendance marked successfully.")

    c = input("Continue - yes or no : ")

    if c.lower() == "yes":
        program = True
    else:
        program = False

    file.close()