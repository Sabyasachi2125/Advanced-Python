print("Student Result Analyzer\n")
subjects=["Maths","Science","English","History","Geography"]
marks=[]
for subject in subjects:
    mark=int(input(f"Enter marks obtained in {subject} (out of 100): "))
    marks.append(mark)
total_marks=sum(marks)
percentage=(total_marks/500)*100
print(f"\nTotal Marks: {total_marks}/500")
print(f"Percentage: {percentage:.2f}%")
if percentage>=40:
    print("Pass")
else:
    print("Fail")
