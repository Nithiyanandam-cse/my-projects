'CALCULATOR'

value=0 
 
while True:         
        user=int(input('enter the number '))
                        
        cal=input('what you want to do like [+|/|*|-|%] ')
                          
        if cal == '+':
                value = value + user
                print(value)
        elif cal == '-':
                value = value - user
                print(value)
        elif cal == '*':
                value = value * user
                print(value)

        elif cal == '/':
                value = value / user 

                print(value)
        else:
                prit('error')
 
'============================================================================='

def calculator(a,b,operator):
    #addition
    if operator == '+':
        add=a+b
        print(add)
    if operator == '-':
        
        subract=a-b
        print(subract)
    if operator == '*':
         
        multiplicationt=a*b
        print(multiplication)
    if operator == '/':
        
        division=a/b
        print( division)
    if operator == '%':
        
        persantage=a%b
        print(persantage)
print(calculator(5,5,'+'
                 ))
