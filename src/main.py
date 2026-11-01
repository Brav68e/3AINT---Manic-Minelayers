from manic_minelayers.game import ManicMinelayers
from manic_minelayers.gui import BoardView
from manic_minelayers.players import Human, MinMax, TerritoryHeuristic, MCTS


def main():
    game = ManicMinelayers(rows=5, cols=10)
    view = BoardView()
    human = Human(view, "Humain")
    # bot = MinMax("MinMax", depth=4, heuristic=TerritoryHeuristic())
    bot = MCTS(
        "MCTS",
        temperature=0.5,
        max_iterations=1000,
        time_limit=5.0,
        progress_callback=view.show_thinking,
    )
    game.play_game(human, bot, view)
    view.wait_close()


if __name__ == "__main__":
    main()
