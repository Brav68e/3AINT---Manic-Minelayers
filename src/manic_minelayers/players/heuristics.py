from collections import deque


class Heuristic:
    """Base class of the heuristics used by MinMax.

    `evaluate(game, player)` returns a score for a non-terminal position,
    from the point of view of `player`: the higher, the better for him.
    Scores must stay far below MinMax.WIN_SCORE.
    """

    def __init__(self, name):
        self.__name = name

    def get_name(self):
        return self.__name

    def evaluate(self, game, player):
        raise NotImplementedError

    def __str__(self):
        return self.__name


class MobilityHeuristic(Heuristic):
    """Heuristic 1 - local mobility.

    Score = (number of moves of the player) - (number of moves of the opponent).
    The game is lost when a pawn cannot move anymore, so keeping many exits
    while reducing those of the opponent is a good short-term objective.
    It only looks at the cells directly reachable (at most 8 per pawn).
    """

    def __init__(self):
        super().__init__("Mobility")

    def evaluate(self, game, player):
        opponent = game.opponent(player)
        return len(game.available_moves(player)) - len(game.available_moves(opponent))


class TerritoryHeuristic(Heuristic):
    """Heuristic 2 - territory (Voronoi partition of the board).

    A breadth-first search computes, for each pawn, the minimal number of
    knight moves needed to reach every empty cell (going only through empty
    cells). A cell belongs to the player who can reach it strictly first.
    Score = (cells owned by the player) - (cells owned by the opponent).

    Unlike the mobility, this is a global view of the board: it estimates
    how much space each pawn will be able to use until the end of the game,
    and detects when a pawn is getting trapped in a small area.
    """

    def __init__(self):
        super().__init__("Territory")

    def evaluate(self, game, player):
        opponent = game.opponent(player)
        my_distances = self.__distances(game, game.position(player))
        opp_distances = self.__distances(game, game.position(opponent))

        score = 0
        for cell, distance in my_distances.items():
            if distance < opp_distances.get(cell, float("inf")):
                score += 1
        for cell, distance in opp_distances.items():
            if distance < my_distances.get(cell, float("inf")):
                score -= 1
        return score

    @staticmethod
    def __distances(game, start):
        """Knight distance from `start` to every reachable empty cell."""
        distances = {}
        if start is None:
            return distances
        queue = deque([(start, 0)])
        while queue:
            (row, col), distance = queue.popleft()
            for d_row, d_col in game.KNIGHT_MOVES:
                cell = (row + d_row, col + d_col)
                if cell not in distances and game.is_empty(*cell):
                    distances[cell] = distance + 1
                    queue.append((cell, distance + 1))
        return distances


class AggressiveHeuristic(Heuristic):
    """Heuristic 3 (bonus) - aggressive mobility.

    Score = (moves of the player) - `weight` x (moves of the opponent).
    Same information as the mobility heuristic, but the player gives much
    more importance to blocking the opponent than to keeping his own exits.
    """

    def __init__(self, weight=3):
        super().__init__(f"Aggressive(x{weight})")
        self.__weight = weight

    def get_weight(self):
        return self.__weight

    def evaluate(self, game, player):
        opponent = game.opponent(player)
        return len(game.available_moves(player)) - self.__weight * len(game.available_moves(opponent))
