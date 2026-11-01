import math
import random
import time
from typing import Callable, Optional, Tuple

from manic_minelayers import ManicMinelayers
from .player import Player
from .sommet import Sommet


class MCTS(Player):
    """Player choosing moves with Monte Carlo Tree Search."""

    def __init__(
        self,
        name: str = "MCTS",
        temperature: float = math.sqrt(2),
        max_iterations: Optional[int] = None,
        time_limit: Optional[float] = None,
        progress_callback: Optional[Callable[[int], None]] = None,
    ) -> None:
        super().__init__(name)

        if not math.isfinite(temperature) or temperature < 0:
            raise ValueError("The temperature must be a finite non-negative number.")

        if max_iterations is not None and (
            not isinstance(max_iterations, int)
            or isinstance(max_iterations, bool)
            or max_iterations < 1
        ):
            raise ValueError("The maximum number of iterations must be a positive integer.")
        if time_limit is not None and (
            not math.isfinite(time_limit) or time_limit <= 0
        ):
            raise ValueError("The time limit must be a finite positive number.")
        if max_iterations is None and time_limit is None:
            max_iterations = 1000

        self.__temperature = temperature
        self.__max_iterations = max_iterations
        self.__time_limit = time_limit
        self.__progress_callback = progress_callback
        self.__iterations = 0

    @property
    def iterations(self) -> int:
        """Number of simulations performed during the last search."""
        return self.__iterations

    def get_move(self, game: ManicMinelayers) -> Optional[Tuple[int, int]]:
        """Return the most visited legal move for the current player."""
        legal_moves = game.legal_moves()
        self.__iterations = 0
        if not legal_moves:
            return None

        root = Sommet(game)
        if self.__progress_callback is not None:
            self.__progress_callback(self.__iterations)
        deadline = (
            time.monotonic() + self.__time_limit
            if self.__time_limit is not None
            else None
        )

        while True:
            if (
                self.__max_iterations is not None
                and self.__iterations >= self.__max_iterations
            ):
                break
            if (
                deadline is not None
                and self.__iterations > 0
                and time.monotonic() >= deadline
            ):
                break

            node = root
            while not node.is_terminal():
                if not node.is_fully_expanded():
                    node = node.expand()
                    break
                node = node.best_child(self.__temperature)

            simulation = node.get_game()
            while not simulation.is_over():
                simulation.play(random.choice(simulation.legal_moves()))

            node.backpropagate(simulation.get_winner())
            self.__iterations += 1
            if self.__iterations % 25 == 0 and self.__progress_callback is not None:
                self.__progress_callback(self.__iterations)

        move = root.most_visited_child().get_move()
        if self.__iterations % 25 and self.__progress_callback is not None:
            self.__progress_callback(self.__iterations)
        return move
