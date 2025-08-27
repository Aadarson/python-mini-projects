print("WELCOM TO THE MINI CALCULATOE")
a=int(input("ENTER THE FIRST NUMBER:"))
b=int(input("ENTER THE SECOND NUMBER:"))
c=input("what you want to do this both numbers (add sub div mult)")
if(c=="add"):
    print(a+b)
elif(c=="sub"):
    print(a-b)
elif(c=="div"):
    print(a/b)
elif(c=="mult"):
    print(a*b)
else:
    print("enter the correct spelling of the operation for aditional add,subraction sub,divition div,multiplication mult")
d=int(input("THANKS FOR USING PLEASE RATE THIS CALCULATOR:"))
if(d<2):
    print("thanks for the rating sorry for the inconvinience")
elif(d>=2 and d<=4):
    print("thanks for rating i am try to improve")
elif(d==5 and d<6):
    print("thanks for rating i glad to hear this")
else:
    print("please enter the number 1 to 5 what you give for the calculator")
