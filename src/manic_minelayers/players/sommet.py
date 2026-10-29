import math
import random


class Sommet:
    """Node (vertex) of the game tree explored by MCTS.

    The definition is recursive: a Sommet contains a game state (a
    ManicMinelayers instance) and a list of children which are themselves
    Sommet objects, one per move already explored from this state.

    Statistics are stored from the point of view of the player who played
    the move leading to this node (`player`), so that a parent can directly
    pick the child that is the best for the player who has to choose:
        visits : number of simulations that went through this node
        score  : sum of the results of these simulations
                 (1 for a win of `player`, 0.5 for a draw, 0 for a loss)
    """

    WIN = 1.0
    DRAW = 0.5
    LOSS = 0.0

    def __init__(self, game, parent=None, move=None):
        self.__game = game.copy()  # ManicMinelayers instance of this node
        self.__parent = parent
        self.__move = move  # move played from the parent to reach this node
        # Player who played `move` (for the root: the player who just played).
        self.__player = game.opponent(game.get_current_player())
        self.__children = []
        self.__untried_moves = self.__game.legal_moves()
        random.shuffle(self.__untried_moves)
        self.__visits = 0
        self.__score = 0.0

    # ------------------------------------------------------------------
    # Getters
    # ------------------------------------------------------------------

    def get_game(self):
        """Return a copy of the state of this node (e.g. for a simulation)."""
        return self.__game.copy()

    def get_parent(self):
        return self.__parent

    def get_move(self):
        return self.__move

    def get_player(self):
        return self.__player

    def get_children(self):
        return list(self.__children)

    def get_visits(self):
        return self.__visits

    def get_score(self):
        return self.__score

    def get_mean_score(self):
        """Average result for `player` (exploitation term of UCB)."""
        return self.__score / self.__visits if self.__visits else 0.0

    # ------------------------------------------------------------------
    # Tree structure
    # ------------------------------------------------------------------

    def is_terminal(self):
        """True if the game is over in this node."""
        return self.__game.is_over()

    def is_fully_expanded(self):
        """True if every legal move already has its child."""
        return not self.__untried_moves

    def is_leaf(self):
        return not self.__children

    def expand(self):
        """Create the child of one untried move (chosen at random) and return it."""
        if not self.__untried_moves:
            raise ValueError("This node is already fully expanded.")
        move = self.__untried_moves.pop()
        child_game = self.__game.copy()
        child_game.play(move)
        child = Sommet(child_game, self, move)
        self.__children.append(child)
        return child

    def get_child(self, move):
        """Return the child reached with `move`, or None if not explored yet."""
        for child in self.__children:
            if child.get_move() == move:
                return child
        return None

    def size(self):
        """Number of nodes of the subtree rooted here (recursive)."""
        return 1 + sum(child.size() for child in self.__children)

    def height(self):
        """Height of the subtree rooted here (recursive)."""
        return 1 + max((child.height() for child in self.__children), default=0)

    # ------------------------------------------------------------------
    # Selection
    # ------------------------------------------------------------------

    def uct_value(self, temperature):
        """UCB1 value of this node, seen from its parent.

        mean score + temperature * sqrt(ln(parent visits) / visits)
        The temperature (exploration constant) balances exploitation of
        the good moves and exploration of the less visited ones.
        """
        if self.__visits == 0:
            return float("inf")
        exploration = math.sqrt(math.log(self.__parent.get_visits()) / self.__visits)
        return self.get_mean_score() + temperature * exploration

    def best_child(self, temperature):
        """Child with the highest UCB1 value (used during the selection)."""
        return max(self.__children, key=lambda child: child.uct_value(temperature))

    def most_visited_child(self):
        """Child with the most visits: the move finally played by MCTS."""
        return max(self.__children, key=lambda child: child.get_visits())

    # ------------------------------------------------------------------
    # Backpropagation
    # ------------------------------------------------------------------

    def update(self, winner):
        """Add the result of one simulation (winner: 1, 2 or None for a draw)."""
        self.__visits += 1
        if winner is None:
            self.__score += self.DRAW
        elif winner == self.__player:
            self.__score += self.WIN
        else:
            self.__score += self.LOSS

    def backpropagate(self, winner):
        """Update this node and, recursively, all its ancestors up to the root."""
        self.update(winner)
        if self.__parent is not None:
            self.__parent.backpropagate(winner)

    def __str__(self):
        return f"Sommet(move={self.__move}, player={self.__player}, {self.__score:.1f}/{self.__visits})"
