import random

class Door:
    def __init__(self, is_win):
        self.is_win = is_win
        self.closed = True

class Game:
    def __init__(self, num_doors):
        self.num_doors = num_doors
        self.doors = []
        self.win_index = random.randint(0,num_doors-1)
        for i in range(self.num_doors):
            if i == self.win_index:
                self.doors.append(Door(True))
            else:
                self.doors.append(Door(False))
        
        self.selection = None
        self.revealed = None
    
    def select_door(self, door_num):
        if door_num < 0 or door_num >= self.num_doors:
            raise ValueError("Invalid door number")
        self.selection = door_num
        
    def reveal_door(self):
        # Host reveals a door that is not the winning door and not the selected door
        available_doors = [i for i in range(self.num_doors) 
                         if i != self.selection and not self.doors[i].is_win]
        self.revealed = random.choice(available_doors)
        self.doors[self.revealed].closed = False
        
    def switch_door(self):
        # Switch to the other unopened door
        available_doors = [i for i in range(self.num_doors) 
                         if i != self.selection and i != self.revealed]
        if len(available_doors) != 1:
            raise ValueError("Invalid game state")
        self.selection = available_doors[0]
        
    def check_win(self):
        return self.doors[self.selection].is_win

def main():
    game = Game(3)
    print("\nWelcome to the Monty Hall Game!")
    print("There are 3 doors. Behind one door is a prize, behind the others are goats.")
    
    # Initial selection
    while True:
        try:
            choice = int(input("\nChoose a door (1-3): ")) - 1
            game.select_door(choice)
            break
        except (ValueError, IndexError):
            print("Please enter a valid door number (1-3)")
    
    # Host reveals a door
    game.reveal_door()
    print(f"\nI'll reveal door {game.revealed + 1}, which has a goat.")
    
    # Offer to switch
    while True:
        switch = input("\nWould you like to switch your choice? (yes/no): ").lower()
        if switch in ['yes', 'no']:
            break
        print("Please answer 'yes' or 'no'")
    
    if switch == 'yes':
        game.switch_door()
        print(f"\nYou switched to door {game.selection + 1}")
    
    # Reveal result
    if game.check_win():
        print("\nCongratulations! You won the prize!")
    else:
        print("\nSorry, you got a goat. The prize was behind door", game.win_index + 1)

if __name__ == "__main__":
    main()
