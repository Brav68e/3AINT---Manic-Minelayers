from .player import Player


class Human(Player):
    """Human player choosing its moves with the mouse in the graphical interface.

    The legal cells are highlighted in the BoardView and the player clicks on
    one of them. During the placement phase the legal cells are the empty
    cells of their starting column, afterwards the knight moves.
    """

    def __init__(self, view, name="Human"):
        super().__init__(name)
        self.__view = view  # BoardView used to get the clicks
        self.__game = None  # ManicMinelayers instance: state seen by the player

    def get_view(self):
        return self.__view

    def get_move(self, game):
        """Wait for a click on a legal cell and return it as (row, col).

        Returns None if the window is closed before a move is chosen
        (play_game then stops the game).
        """
        self.__game = game.copy()
        return self.__view.ask_move(self.__game)
