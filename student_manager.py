
students = []       

def add_student():
       name=input("enter name:     ").strip()
       marks=input("enter marks:    ").strip()
       students.append({"name":name,"marks":marks})
       print (f"name : {name} , marks:{marks}")
       print("student added successfully")
   
def view_student():
      if len(students)==0:
        print("no student found")
      else:
        print("view list of student")
        for index, student in enumerate(students, start=1):
            print(f"{index}. {student}")
       

def check_student():
        search_name = input("enter the name of the student to check: ").strip().lower()
        found = False
        for student in students:
            if student["name"].lower() == search_name:
               print(f"name:{student['name']} , marks:{student['marks']}")
               found=True
               break
        if not found:
            print("student not found")
     
while True:
    
    print("____welcome to the student manager____")
    print("add student")
    print ("view student")
    print("check student")
    print("exit")

    choice=input("enter your choice(1/2/3/4):   ").strip()


    if choice=="1":
        add_student()
    elif choice=="2":
        view_student()
    elif choice=="3":
        check_student()
    elif choice=="4":
        break
        print("you exit from the student manager")
    else:
        print("invalid choice")
   
    