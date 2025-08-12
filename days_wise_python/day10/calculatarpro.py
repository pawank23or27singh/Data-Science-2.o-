def add(n1,n2):
    return n1+n2
def sub(n1,n2):
    return n1-n2
def mul(n1,n2):
    return n1*n2
def div(n1,n2):
    return n1/n2

opretions={
    "+":add,
    "-":sub,
    "*":mul,
    "/":div
}
def calculator():
    num1=float (input("Enter the first number:"))
    for symbol in opretions:
        print(symbol)
    should_continue=True
    while should_continue:
        operation_symbol=input("Pick an operation from the line above:")
        num2=float (input("Enter the next number:"))
        calculation_function=opretions[operation_symbol]
        Answer=calculation_function(num1,num2)
        print(f"{num1} {operation_symbol} {num2}={Answer} ")
    #nother number is added and calculated
        if input(f"Type 'y' to continue calculating with {Answer},or type 'n' to exit:")=='y':
            num1=Answer
        else:
            should_continue=False
            calculator()
            print("Goodbye")
calculator()