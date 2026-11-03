import matplotlib.pyplot as plt

from manic_minelayers.game import ManicMinelayers


class Arena:
    def __init__(self, player1, player2):
        self.player1 = player1
        self.player2 = player2

    def play(self, number_of_games=100):
        results = {
            self.player1.get_name(): 0,
            self.player2.get_name(): 0,
            "Match nul": 0,
        }

        for game_number in range(number_of_games):
            game = ManicMinelayers()

            # Alternate the starting player for each game, mitigating any first-move advantage
            first_player_is_player1 = game_number % 2 == 0

            if first_player_is_player1:
                winner = game.play_game(self.player1, self.player2)
                winner_name = self._get_winner_name(winner, self.player1, self.player2)
            else:
                winner = game.play_game(self.player2, self.player1)
                winner_name = self._get_winner_name(winner, self.player2, self.player1)

            results[winner_name] += 1

        return results

    @staticmethod
    def _get_winner_name(winner, first_player, second_player):
        if winner is None:
            return "Match nul"

        if winner == ManicMinelayers.PLAYER_1:
            return first_player.get_name()

        return second_player.get_name()

    def plot_results(self, number_of_games=100):
        results = self.play(number_of_games)

        plt.figure(figsize=(8, 5))
        bars = plt.bar(results.keys(), results.values())

        plt.title(f"Résultats sur {number_of_games} parties")
        plt.ylabel("Nombre de victoires")
        plt.ylim(0, number_of_games)

        for bar in bars:
            height = bar.get_height()
            plt.text(
                bar.get_x() + bar.get_width() / 2,
                height + 1,
                str(int(height)),
                ha="center",
            )

        plt.show()
        return results