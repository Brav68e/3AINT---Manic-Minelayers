import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "src"))

from manic_minelayers.game import ManicMinelayers
from manic_minelayers.gui import BoardView
from manic_minelayers.players import Human, MinMax, TerritoryHeuristic


def main():
    game = ManicMinelayers(rows=5, cols=10)
    view = BoardView()
    human = Human(view, "Humain")
    bot = MinMax("MinMax", depth=4, heuristic=TerritoryHeuristic())
    game.play_game(human, bot, view)
    view.wait_close()


if __name__ == "__main__":
    main()
