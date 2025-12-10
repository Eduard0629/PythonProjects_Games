from random import randint as rt


print ('Welcome to the Number Guessing Game! You have 7 attempts to guess the number')

low_bound = int(input('Please select the lower bound! Enter a number between 1 and 100: '))

while low_bound < 1 or low_bound > 100:
    print('Please enter a number between 1 and 100!')
    low_bound = int(input('Enter a number between 1 and 100: '))

upp_bound = int(input('Now please select the upper bound! Enter a number between 1 and 100: '))

while (upp_bound < 1 or upp_bound > 100) or (upp_bound < low_bound) :
    print('Please enter a number between 1 and 100 greater than the lower bound!')
    upp_bound = int(input('Enter a number between 1 and 100: '))

attempts = 7
num_guesses = 0
play = 'y'
while play == 'y':
    random_number = rt(low_bound, upp_bound)
    while attempts > 0:
        #user_number = int(input('Enter your guess: '))
        s = input('Enter your guess: ').strip()
        try:
            user_number = int(s)
        except ValueError:
            print('Please enter a valid integer number')
            continue

        if user_number < low_bound or user_number > upp_bound:
            print('Please enter a valid guess')
            continue

        if user_number == random_number:
            num_guesses += 1
            print(f'Congratulations! You guessed the number in {num_guesses} attempts! ')
            #attempts = 0
            break

        elif user_number < random_number:
            print(f'Too low! You have {attempts} attempts left! ')
            attempts -= 1
            num_guesses += 1

        elif user_number > random_number:
            print(f'Too high! You have {attempts} attempts left! ')
            attempts -= 1
            num_guesses += 1

        else:
            if attempts == 0:
                print(f'Sorry, you ran out of guesses! The number was {random_number}!')

    print('Do you want to play again? \n Y/N')
    play = input().lower()







