 
class Student:
    num_of_student=0

    def __init__(self,name):
        self.name=name
        self.grades=[]
        Student.num_of_student +=1


def add_student(name,student_dict , grades):
        if name in student_dict:
            print(f"this is student {name} exit already")
            add_grades(grades , student_dict , name)

        else:
            new_student=Student(name)
            student_dict[name]=new_student
            print(f"done is adding is student {name}")
            add_grades(grades , student_dict,name)


def add_grades(grades , student_dict , name ):
    if name in student_dict:
        num_of_subject=int(input("Enter number of subject of student: "))
        for x in range(num_of_subject):
            student_grades = int(input(f"Enter grade for student {x+1} :"))
            student_dict[name].grades.append(student_grades)
        print("done //is grades is added// ")
        save_data(student_dict)
        

def calculate_avg(name , student_dict , grades):
    if name in student_dict:
        grades=student_dict[name].grades
        if grades:
            avg= sum(grades)/len(grades)
            print(f"the avgrage of grade of {name} = {avg:.2f}")
        else:
            print("the grades is not found")
    else:
        print("the student is not found")
        add_student(name , student_dict , grades)


def show_higest_grade(name , student_dict):
    if name in student_dict:
        if student_dict[name].grades:
            print(f"the higest grade of {name} = {max(student_dict[name].grades)}")
    else:
        print("the student is not found")


def save_data(student_dict , filename='save_data.text'):
    try:
        with open(filename , 'a') as f:
            for name,Student in student_dict.items():
                grades_item=','.join(map(str , Student.grades))
                f.write(f"the student {name} : this grades {grades_item}\n")
            print("saved data success")
    except:
        print("ERROR please try again")


def delete_data(name, filename='save_data.text' ):
    try:
        with open(filename ,'r')as f:
            lines=f.readline()
        with open(filename, 'w')as f:
            for line in lines:
                if name not in line:
                    f.write(line)
        print(f"the student {name} deleted from file")
    except Exception as e:
        print("ERROR {e}")



            