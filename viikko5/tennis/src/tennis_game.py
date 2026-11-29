SCORE_NAMES = {
    0: "Love",
    1: "Fifteen",
    2: "Thirty",
    3: "Forty"
}

class TennisGame:
    def __init__(self, player1_name, player2_name):
        self.player1_name = player1_name
        self.player2_name = player2_name
        self.score1 = 0
        self.score2 = 0

    def won_point(self, player_name):
        if player_name == "player1":
            self.score1 += 1
        else:
            self.score2 += 1

    def get_score(self):
        if self.score1 == self.score2:
            score = self.get_score_if_equal()
        elif self.score1 >= 4 or self.score2 >= 4:
            score = self.get_score_if_greater_than_three()
        else:
            score = self.get_score_if_not_four_yet()

        return score

    def get_score_if_equal(self):
        if self.score1 in [0, 1, 2]:
            return f"{SCORE_NAMES[self.score1]}-All"
        else:
            return "Deuce"

    def get_score_if_not_four_yet(self):
        return f"{SCORE_NAMES[self.score1]}-{SCORE_NAMES[self.score2]}"

    def get_score_if_greater_than_three(self):
        score_difference = abs(self.score1 - self.score2)
        if score_difference == 1:
            return self.get_advantage_score()
        else:
            return self.get_win_score()

    def get_advantage_score(self):
        if self.score1 > self.score2:
            return "Advantage player1"
        else:
            return "Advantage player2"

    def get_win_score(self):
        if self.score1 > self.score2:
            return "Win for player1"
        else:
            return "Win for player2"
