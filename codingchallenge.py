name = input("Enter Student's name")
marks = [int(x) for x in input("Enter 3 subject marks").split()]
total = sum(marks)
avg = total / len(marks)
result = None
if avg > 35 :
    result = "Pass"
else :
    result = "Fail"

print(f"Student : {name} \nTotal : {total},\nAverage : {avg},\nResult : {result}")