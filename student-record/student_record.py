def add_student(name, age, major):
    file = open("records.txt", "a")   # open file to add data
    file.write(name + "," + str(age) + "," + major + "\n")
    file.close()
def view_students():
    try:
        file = open("records.txt", "r")   # open file to read
        students = file.readlines()
        file.close()

        if len(students) == 0:
            print("No student records found.")
        else:
            print("\n=== Student Records ===")
            for student in students:
                student = student.strip()
                parts = student.split(",")
                name = parts[0]
                age = parts[1]
                major = parts[2]
                print("Name:", name, " Age:", age, " Major:", major)
    except:
        print("No records.txt file found. Please add students first.")
# Adding 5 students
add_student("Ayanda", 20, "Computer Science")
add_student("Baron", 21, "Mechanical Engineering")
add_student("Celia", 22, "Business Administration")
add_student("Tinashe", 19, "Mathematics")
add_student("Dr stone", 23, "Stine age Scientist")
# View all students
view_students()

