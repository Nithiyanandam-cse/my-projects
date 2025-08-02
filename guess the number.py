'NUMBER GUESSING BETWEEN HUMEN VS COMPUTER'
import random
count=0
com_score=0
print('-----------------------------')
print('let s play a game ')
print('if you want to quit enter (q)')
print()
a=int(input('enter the range of number to guess '))
while True:
         
        print('your turn')
         
        computer=random.randint(1,a)
        computer_guess=random.randint(1,a)
        n=(input('guess the number '))
        if n == 'q':
                break
        if n.isdigit:
                n=int(n
                      )
                if n == computer :
                        count+=1
                        print('you got it')
                        continue
                else:
                        print('you lost')
        else:
                print('pls enter greater than 0')
        print()        
        print('now my turn')
        print('my guess is',computer_guess)
        if computer_guess == computer:
                com_score+=1
                print('I won')
                continue
        else:
                print('I lost')
        print()        
        print('guessing number',computer)
         
if n == 'q':
        print(f'you guessed in {count}th attempt')
        print(f'i guessed in {com_score}th attempt')

