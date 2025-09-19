import random

print('Welcome to Your Password Generator')

chars = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ!@$£%^*?,.()1234567890'

number = int(input('Amount of passwords to generate: '))

length = int(input('Your password length: '))

print('\n Here are your passwords: ')

for passw in range(number):
    passwords = ' '
    for l in range(length):
        passwords += random.choice(chars)
    print(passwords)
