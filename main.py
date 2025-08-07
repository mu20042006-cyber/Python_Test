from student import add_student , delete_data , calculate_avg , show_higest_grade

students = {}
student_grades={}
try:
    choice=0
    while choice != 5:
        print("this menu\n")
        print("choice 1 : add student\n")
        print("choice 2 : remove student\n")
        print("choice 3 : clculate avg\n")
        print("choice 4 : show hiegest of grades\n")
        print("choice 5 : exit\n")
        choice = int(input("Choice number from 1 to 4 please:"))


        if choice == 1:
           print("add student")
           student_name = input("Enter name of student please: ")
           add_student(student_name, students , student_grades)
    
        elif choice == 2:
           print("remove student")
           student_name=input("Enter name of student please: ")
           delete_data(student_name)

        elif choice == 3:
          print("calculate avg of grades")
          student_name=input("Enter name of student please:")
          calculate_avg(student_name, students, student_grades)

        elif choice==4:
          print("show hiegest of grades")
          student_name=input("Enter name of student please:")
          show_higest_grade(student_name , students)
    
        elif choice==5:
          break
        
        
except Exception as e:
   print("invalid this number" , {e})
 