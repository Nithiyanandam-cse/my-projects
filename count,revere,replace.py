 
''' input a word and:
    count vowels and consonants
    reverse the string using slicing
    replace one character with another'''
   
inputs=input('enter the letters ').lower()
 
vow_count=0
consonants=0
vowels=('a,e,i,o,u')
for values in inputs:
    if values in vowels:
        vow_count+=1
    else:
        consonants+=1
print(f'vowels pressented {vow_count} times')
print(f'consonants presented {consonants} times')
print()

revers=inputs[::-1]
print(revers)
b=inputs.replace('r','a')
print(b)

