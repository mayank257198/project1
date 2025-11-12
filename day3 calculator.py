
a = float(input('Enter your first no:'))
choice = input('Enter your operation(+,-,*,/):')
b = float(input('Enter your second no:'))

if choice in ('+'):
    print(a+b)
elif choice in ('-'):
    print(a-b)
elif choice in ('*'):
    print(a*b)
elif choice in ('/'):
    print(a/b)
else :
    print('Your operation is incorrect')
