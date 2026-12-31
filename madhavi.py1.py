def calculate_marks():
    name = input("Enter student name:")
    marks=[]
    for i in range(3):
        mark=int(input("Enter subject marks:"))
        marks.append(mark)
    print("student name:",name)
    print("Marks:", marks)
    total=sum(marks)
    print("Total marks:", total)
    average=total/3
    print("Average marks:", average)
    percentage=(total/300)*100
    print("percentage:",percentage)
calculate_marks()
