#Event tracker

import datetime


enteredstudent= set()
rejectedstudent= set()
print("datetime.now:", datetime.datetime.now())
n = int(input("Enter Entry attempts: "))
for i in range (0,n):
    entry=input("Enter student name")
    if entry not in enteredstudent:
        enteredstudent.add(entry)
        enteredstudent.add(datetime.datetime.now())
    else:
        rejectedstudent.add(entry)
        print("Rejceted Entry, Student already registered")
print("Successful entries:")
for i in range (0,len(enteredstudent)):
    print(f"{list(enteredstudent)[i]}")
print("\nRejected entries:")
for i in range (0,len(rejectedstudent)):
    print(f"{list(rejectedstudent)[i]}")