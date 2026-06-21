students = []
def add_student ():
    name = input ("Enter student name:")
    age = input("Enter student age:")

    students.append({"name":name,"age":age})
    print("student added successfully!")

def search_student(name):
    for student in students:
        if student["name"] == name:
            return student 
    return None 

def view_students():
    for student in students:
        print(students)



def update_student(name):
    for student in students:
        if student["name"]==name:
            new_name=input("enter new name")
            student["name"]=new_name
            print("name added successfully")
            return
        print("student name not found")  

def delete_student (name):
    for student in students:
        if student["name"]== name:
         student.remove(students)
         print("student name deleted successfully")
         return
    print("student name not found")



def menu():
    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1.add student")
    print("2.view student")
    print("3.search student")
    print("4.update student")
    print("5.delete student")
    print("6.Exit ")
    choice = input("Enter yout choice:")
    if choice=="1":
        add_student()
    elif choice ==("2"):
        view_students
    elif choice ==("3"):
        name=input("Enter student name to search:")
    elif choice == ("4"):
        name=input("Enter student name to update")
    elif choice == ("5"):
        name == input("Enter student name to delete")
    elif choice == ("6"):
        print("Existing system....")
    else:
        print("invalid choice.try again") 
        














