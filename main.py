import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "src"))

from manic_minelayers.game import ManicMinelayers
from manic_minelayers.gui import BoardView


class _ClickPlayer:
    """Temporary ( Human 2.3 )"""

    def __init__(self, view):
        self.__view = view

    def get_move(self, game):
        return self.__view.ask_move(game)


def main():
    game = ManicMinelayers(rows=5, cols=10)
    view = BoardView()
    game.play_game(_ClickPlayer(view), _ClickPlayer(view), view)
    view.wait_close()


if __name__ == "__main__":
    main()
