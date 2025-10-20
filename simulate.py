from main import Game
import random

def simulate_game(switch):
    game = Game(3)
    # Choose a random value for initial selection
    door_choice = random.randint(0,2)
    game.select_door(door_choice)
    game.reveal_door()
    if switch:
        game.switch_door()
    return game.check_win()

def main():
    total_runs = 100000000
    successes = 0
    failures = 0

    for i in range(total_runs):
        if simulate_game(True):
            successes += 1
        else:
            failures += 1

    print(f"Results of {total_runs} simulations:")
    print(f" Wins: {successes}")
    print(f" Losses: {failures}")

if __name__ == "__main__":
    main()