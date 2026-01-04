import random

class NumberGuesser:

    def choose_difficulty(self):
        while True:
            choice = input("Enter Difficulty (Easy/Medium/Hard) : ").lower()

            if choice == "easy":
                self.chances = 10
                print("Easy level selected and now have 10 chances ")
                break

            elif choice == "medium":
                self.chances = 7
                print("Medium level selected and now have 7 chances")
                break

            elif choice == "hard":
                self.chances = 5
                print("Hard level selected and now have 5 chnaces")
                break

            else:
                print("Invalid option, try to select correct option from (Easy/Medium/Hard)")

    def give_hint(self):
        if self.number%2 == 0:
            print("Hint : The number is even number")
        else:
            print("Hint : The number is odd number")
    
    def play(self):
        self.number = random.randint(1,100)
        self.choose_difficulty()

        attempts = 0

        while self.chances > 0:
            try:
                guess = int(input("Enter the number (1-100) : "))
            except ValueError:
                print("Please enter number only")
                continue
            attempts += 1

            if guess == self.number:
                print("Correct you guessed the number")
                return
            elif guess > self.number:
                print("Guess is too high")
            else:
                print("Guess is too low")

            self.chances -= 1
            print("Chances left : ", self.chances)

            if attempts == 3:
                self.give_hint()
        
        print("Game Over, The number was : ", self.number)

    def replay(self):
        while True:
            self.play()
            choice = input("You want to play again (Yes/No)").lower()
            if choice != "yes":
                print("Thanks for playing")
                break


game = NumberGuesser()
game.replay()