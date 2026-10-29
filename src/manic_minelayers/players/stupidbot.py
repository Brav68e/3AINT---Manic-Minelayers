import random

from .player import Player


class StupideBot(Player):
    """Player choosing its moves uniformly at random among the legal moves."""

    def __init__(self, name="StupideBot", seed=None):
        super().__init__(name)
        # Own random generator: a seed makes its games reproducible.
        self.__random = random.Random(seed)
        self.__game = None  # ManicMinelayers instance: state seen by the player

    def get_move(self, game):
        """Return a random legal move (row, col) for the current player."""
        self.__game = game.copy()
        return self.__random.choice(self.__game.legal_moves())
