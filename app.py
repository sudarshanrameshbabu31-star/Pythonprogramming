a = int(input("Enter your 1st number : "))
b = int(input("Enetr your 2nd number : "))
operation = input("Enter you operation + , - , * , / ")
match operation:
  case '+':
    print (a+b)
  case '-':
    print(a-b)
  case '*':
     print(a*b)
  case '/':
    print(a/b)