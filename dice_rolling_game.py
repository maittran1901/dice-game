import random
playing = True
while playing:
    # Loop
    choice = input('Roll the dice? (y/n):').lower()
    # Ask: roll the rice
    if choice == 'y' :
    # If user enters y
        die1 = random.randint(1,6)
        die2 = random.randint(1,6)
        # Generate two random numbers
        print(f'{die1}, {die2}')
        # Print them
    elif choice == 'n':
    # If user enters n 
        print('Thanks for playing!')
        # Print thank you message
        break
        # Terminate
    else: #else
        print('Invalid choice!')
        # Print invalid choice
