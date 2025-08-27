tamil=int(input("ENTER MARK IN TAMIL:"))
eng=int(input("ENTER MARK IN ENGLISH:"))
maths=int(input("ENTER MARK IN MATHS"))
science=int(input("ENTER MARK IN SCIENCE"))
social=int(input("ENTER MARK IN SOCIAL"))
a=(tamil+eng+maths+science+social/500)
if(a>=35):
    print("you are good to go")
else:
    print("aditional class is required")
