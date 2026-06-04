English = float(input("Enter English: "))
English=round(English)
print("Marks in English: ", English)
if English >80 and English <=100:
    print("Grade is A")
elif English >60 and English <=80:
    print("Grade is B")
elif English >40 and English <=60:
    print("Grade is C")
elif English >30 and English <=40:
    print("Grade is D")
elif English >0 and English <=30:
    print("Grade is F")
Maths = float(input("Enter Maths: "))
Maths=round(Maths)
print("Marks in Maths: ", Maths)
if Maths >=80 and Maths <=100:
    print("Grade is A")
elif Maths >=60 and Maths <80:
    print("Grade is B")
elif Maths >=40 and Maths <60:
    print("Grade is C")
elif Maths >30 and Maths <=40:
    print("Grade is D")
elif Maths >0 and Maths <=30:
    print("Grade is F")
Science = float(input("Enter Science: "))
Science=round(Science)
print("Marks in Science: ", Science)
if Science >80 and Science <=100:
    print("Grade is A")
elif Science >60 and Science <=80:
    print("Grade is B")
elif Science >40 and Science <=60:
    print("Grade is C")
elif Science >30 and Science <=40:
    print("Grade is D")
elif Science >0 and Science <=30:
    print("Grade is F")
Average = (English + Maths + Science) / 3
print("Average Marks: ", Average)
if Average> 50:
    print("PASS")
else:    
    print("FAIL")
