password = input("Please Enter Your Password: ")

print("Your new strong password is: ", end='')

for char in password:
    if char == 'o':
        print('0', end='')
    elif char == 'i':
        print('1', end='')
    elif char == 'a':
        print('@', end='')
    elif char == 'e':
        print('3', end='')
    elif char == 'A':
        print('4', end='')
    elif char == 'B':
        print('8', end='')
    elif char == 's':
        print('$', end='')
    else:
        print(char, end='')

print('!')