operation = input("جمع/ طرح/ ضرب / قسمة :choose operation")

a = int(input('Enter 1st number: '))
b = int(input('Enter 2nd number: '))
if operation == "جمع":
    result = a + b 
elif operation == "طرح":
    result = a - b 
elif operation == "ضرب":
    result = a * b 
elif operation == "قسمة":
    result = a / b 
else:
    result = "error"
    
print("result:" , result)


# المقارنة
if a > b:
    print("الرقم الأول أكبر من الرقم الثاني")
elif a < b:
    print("الرقم الأول أصغر من الرقم الثاني")
else:
    print("الرقم الأول يساوي الرقم الثاني")


