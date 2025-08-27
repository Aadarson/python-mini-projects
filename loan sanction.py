print("WELCOM TO THE PYTHON BANK")
salary=int(input("ENTER YOUR SALARY:"))
age=int(input("ENTER YOUR AGE:"))
if(salary>=20000 or age<=25):
    print("you are eligble for lone")
    amount=int(input("enterthe lone amount required:"))
    if(amount<=50000):
        print("you are eligble for this lone amount and your lone amount is sanction sucessfully")
    else:
        print("this amount is not applicable")
else:
    print("not eligble for lone")
