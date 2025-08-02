# grade system : my version
'''
user=int(input('enter how many student: '))
count=0
   
while count<user:
    count+=1
    name=input(f'{count}.enter the s.name: ')
    s_mark=int(input(f'{count}.enter the mark 0-100: '))
    if s_mark <=100:
            if 90<s_mark<=100:
                print(f'{name},{s_mark}-A*grad')
            if 75<s_mark<=90:
                print(f'{name},{s_mark}-B*grad')
            if 45<s_mark<=75:
                print(f'{name},{s_mark}-c*grad')
            if 35<s_mark<=45:
                print(f'{name},{s_mark}-D*grad')
            if s_mark<35:
                print(f'{name},{s_mark}-F*grad')
       
            
          

    else:
        print('enter the correct nuber')
        continue
 ''' 
# grade system : GPT version

user=int(input('enter the number of student  : '))
students={}
for i in range(1,user+1):
    s_name=input('enter the student name: ')
    s_mark=int(input('enter the the student mark: '))
    students[s_name]=s_mark#stornig data 
'dictionary combrehension'
grade={s_name:(
        'A' if s_mark>90 else 
        'b' if 75<s_mark<=90 else
        'c' if 45<s_mark<=75 else
        'd' if 35<s_mark<=45 else
        'f'  )for s_name,s_mark in students.items()}
print(f'{students }-> {grade[s_name]}')
























