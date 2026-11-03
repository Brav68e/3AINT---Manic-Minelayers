import random

from .player import Player


class Greedy(Player):
    """Player choosing the move that directly lead to the biggest amount of possibilities."""

    def __init__(self, name="StupideBot", seed=None):
        super().__init__(name)
        self.__random = random.Random(seed)
        self.__game = None

    def get_move(self, game):
        """Return a the legal move (row, col) that maximizes the number of possible moves for the current player."""
        self.__game = game.copy()
        player = self.__game.get_current_player()

        legal_moves = self.__game.legal_moves()
        # For each legal move, simulate the move and count the number of legal moves available after that move
        move_scores = {}
        for move in legal_moves:
            simulated_game = self.__game.copy()
            simulated_game.play(move)
            move_scores[move] = len(simulated_game.available_moves(player))
        return max(move_scores, key=move_scores.get)