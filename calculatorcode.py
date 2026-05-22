def division():
    dividend=int(input("Dividend:"))
    divisor=int(input("Divisor:"))
    print("Quotient is ", dividend/divisor)
def multiplication():
    firstnum=int(input("Enter first number:"))
    secondnum=int(input("Enter second number:"))
    print("Product is ", firstnum*secondnum)
def addition():
    numfirst=int(input("Enter first number:"))
    numsecond=int(input("Enter second number:"))
    print("Sum is ", numfirst+numsecond)
def subtraction():
    num1=int(input("Enter first number:"))
    num2=int(input("Enter second number:"))
    print("Difference is ", num1-num2)
#i lwk dont know if these words even exist lmao
def root():
    number=int(input("Enter number which is to be rooted:"))
    n=int(input("Enter number which will root the number:"))
    root= number ** (1/n)
    print(root)
def exponenter():
    base=int(input("Enter base:"))
    exponent=int(input("Enter exponent:"))
    finalnum= base ** exponent
    print(finalnum)
opp=input("Enter operation(/, *, +, -, √, ^):")
if opp=="/":
    division()
elif opp=="*":
    multiplication()
elif opp=="+":
    addition()
elif opp=="-":
    subtraction()
elif opp=="√":
    root()
elif opp=="^":
    exponenter()
elif divisor=="0":
    print("Please write a whole number in Divisor")
else:
    print("Please write operaations from, *, +, -")
