from game.game import start_game
from db.board import BOARD

def main(board):
    start_game(board)

if __name__ == "__main__":
    main(BOARD)  