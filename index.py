import csv

with open("students.csv", mode='r') as file:
        reader = csv.DictReader(file)
        for row in reader:
                math=int(row["Math"])
                english=int(row["English"])
                science=int(row["Science"])

                total=math+english+science
                average=total/3

                if average>=90:
                        grade="A+"
                elif average>=80:
                        grade="A"
                elif average>=70:
                        grade="B"
                elif average>=60:
                        grade="C"
                elif average>=50:
                        grade="D"   
                else:
                        grade="Fail"
                print("\nStudent: ", row['Name'])
                print("Total: ", total)
                print("Average: ", average)
                print("Grade: ", grade)