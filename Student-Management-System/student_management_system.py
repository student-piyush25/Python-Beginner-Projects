#build a console based Student record system in python with add,view,update, and file save features
#no database.use file only 
students=[]
try:
    with open ("students.txt","r") as f:
        for line in f:
            students.append(eval(line.strip()))
except:
    pass

while True:
    print("\n1.Add Student")
    print("2.View Student")
    print("3.Update")
    print("4.Save")
    print("5.exit\n")

    choice=input("Enter Choice:")

    #Add student
    if choice == "1":
       name=input("enter name=")
       marks=float(input("enter CGPA: "))
       students.append({"name":name.strip().lower(),
                        "marks":marks})
       print("student added")

    #view students
    elif choice == "2":
        if len(students) == 0:
            print("no records found") 
        else:
            for s in students:
                print("name:",s["name"],"| marks:",s["marks"])

    #update marks
    elif choice == "3":
            name = input("enter name to update:").strip().lower()
            new_marks = float(input("enter new CGPA:"))

            found = False

            for s in students:
                if s["name"] == name:
                    s["marks"] = new_marks
                    found = True
                    print("marks updated")
                    print(students)
            if found == False:
                print("Student not found") 

    #save to file      
    elif choice == "4":
        with open ("students.txt","w")as f:
            for s in students:
                f.write(str(s)+"\n")
        print("Data saved to file")

    #exit      
    elif choice == "5":
        print("exiting....")
        break

    else:
        print("invalid choice")
        