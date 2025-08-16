first_num = float(input("Enter first number: "))
second_num = float(input("Enter second number: "))
operator = input("choose mathematical operator ('+', '-', 'x', '/':) ")
if operator == "+":
    print(first_num + second_num)
elif operator == "-":
    print(first_num - second_num)
elif operator == "x":
    print (first_num * second_num)
elif operator == "/":
    print( first_num/second_num)
else:
    print("invalid operation")
    

