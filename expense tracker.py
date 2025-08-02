#EXPENsE TRACKER
expenses=[]
total_amount=0
while True:
    print('\n1.Add expenses')
    print('2.view all expenses')
    print('3.view total spent')
    print('4.filler by category')
    print('5.exit')
    user=input('enter the choice: ')   
    if user == '1':       
        amount=float(input('enter the amount: '))
        category=input('enter the category ,(Food,travel,etc.): ').lower()
        date=(input('Enter the date: '))
        print('expense added ')
        expense={
            
            'amount':amount,
            'category':category,
            'date':date}
        expenses.append(expense)     
    elif user == '2':
        #viwe all expenses
        for i in expenses:
            print( i)
    elif user == '3':
        #viwe total spent
        for j in expenses:
            total_amount+=expense['amount']
        print(total_amount)    
    elif user == '4':
        #filter by category
        user_cat=input('enter cat name ').lower()
        for k in expenses :
            if expense['category']  == user_cat :
                print( k)
         
    elif user == 'q'or'5'or 'exit':
        #exit
        break
    else:
        print('enter the correct option')
     
 
 
 
 
