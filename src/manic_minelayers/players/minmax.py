import random

from .heuristics import MobilityHeuristic
from .player import Player


class MinMax(Player):
    """Player choosing its moves with the MinMax algorithm and alpha/beta pruning.

    The search is done on its own copy of the game (a ManicMinelayers
    instance) using play()/undo(), down to a maximal depth. Non-terminal
    leaves are evaluated with a heuristic (see heuristics.py).
    """

    # Score of a won position. Heuristic scores must stay far below.
    WIN_SCORE = 1_000_000

    def __init__(self, name="MinMax", depth=4, heuristic=None):
        super().__init__(name)
        if depth < 1:
            raise ValueError("The depth must be at least 1.")
        self.__depth = depth
        self.__heuristic = heuristic if heuristic is not None else MobilityHeuristic()
        self.__game = None  # ManicMinelayers instance used for the search
        self.__player = None  # player we are searching a move for
        self.__nodes = 0

    def get_depth(self):
        return self.__depth

    def get_heuristic(self):
        return self.__heuristic

    def get_nodes_explored(self):
        """Number of nodes visited during the last search."""
        return self.__nodes

    def get_move(self, game):
        """Return the best move for the current player of `game`."""
        self.__game = game.copy()
        self.__player = game.get_current_player()
        self.__nodes = 0

        best_move = None
        best_value = -float("inf")
        alpha, beta = -float("inf"), float("inf")
        for move in self.__ordered_moves():
            self.__game.play(move)
            value = self.__alphabeta(self.__depth - 1, alpha, beta, False)
            self.__game.undo()
            if value > best_value:
                best_value, best_move = value, move
            alpha = max(alpha, value)
        return best_move

    def __alphabeta(self, depth, alpha, beta, maximizing):
        """Value of the current position of self.__game for self.__player."""
        self.__nodes += 1
        game = self.__game

        if game.is_over():
            if game.get_winner() is None:
                return 0
            # Adding the remaining depth makes the bot prefer quick wins and slow losses.
            if game.get_winner() == self.__player:
                return self.WIN_SCORE + depth
            return -self.WIN_SCORE - depth
        if depth == 0:
            return self.__heuristic.evaluate(game, self.__player)

        if maximizing:
            value = -float("inf")
            for move in self.__ordered_moves():
                game.play(move)
                value = max(value, self.__alphabeta(depth - 1, alpha, beta, False))
                game.undo()
                alpha = max(alpha, value)
                if alpha >= beta:
                    break  # beta cut-off
        else:
            value = float("inf")
            for move in self.__ordered_moves():
                game.play(move)
                value = min(value, self.__alphabeta(depth - 1, alpha, beta, True))
                game.undo()
                beta = min(beta, value)
                if alpha >= beta:
                    break  # alpha cut-off
        return value

    def __ordered_moves(self):
        """Legal moves sorted to improve pruning.

        Moves leading to the cells with the most onward exits are tried first.
        They are shuffled beforehand so that equivalent moves are chosen at
        random (otherwise all the games between two MinMax would be identical).
        """
        moves = self.__game.legal_moves()
        random.shuffle(moves)
        moves.sort(key=self.__exits, reverse=True)
        return moves

    def __exits(self, cell):
        row, col = cell
        return sum(
            1
            for d_row, d_col in self.__game.KNIGHT_MOVES
            if self.__game.is_empty(row + d_row, col + d_col)
        )

    def __str__(self):
        return f"{self.get_name()} (depth={self.__depth}, {self.__heuristic})"
