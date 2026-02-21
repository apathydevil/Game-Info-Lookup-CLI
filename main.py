from api import search_game
from display import printNicely

def main():
    game_name = input("Enter the name of the game: ").strip()
    data = search_game(game_name)
    if data is None:
        print("Game not found.")
    else:
        results = printNicely(data)
        for info in results:
            print(info)

if __name__ == "__main__":
    main()