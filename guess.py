import numpy as np
num = np.random.randint(10,20)
guess = None
while guess!=num:
      guess = int(input('Guess a number between 10 to 20: '))
      if guess < num:
                 print('Too low')
      elif guess > num:
                 print('Too high')
      else:
          print("You've guessed it correctly")

          
