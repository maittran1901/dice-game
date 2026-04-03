import random
score = 0 #create score to start from 0
playing = True

while playing:
    choice = input('Roll the dice? (y/n):').lower()
    # Ask: roll the rice

    if choice == 'y' :
    # If user enters y
        die1 = random.randint(1,6)
        die2 = random.randint(1,6)
        # Generate two random numbers

        print(f'{die1}, {die2}') #print
       
        score += die1 + die2   # + score
        print(f'Total score: {score}')  # print score
        
    elif choice == 'n':
    # If user enters n 
        print(f'Final score: {score}')
        print('Thanks for playing!')
        # Print final score, thank you message
        break
        # Terminate
    else: #else
        print('Invalid choice!')
        # Print invalid choice
