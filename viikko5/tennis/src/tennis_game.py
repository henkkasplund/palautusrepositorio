SCORE_NAMES = ["Love", "Fifteen", "Thirty", "Forty"]
DEUCE_THRESHOLD = 3
ENDGAME_THRESHOLD = 4
WIN_MARGIN = 2


class TennisGame:
    def __init__(self, player1_name, player2_name):
        self.player1_name = player1_name
        self.player2_name = player2_name
        self.player1_points = 0
        self.player2_points = 0

    def won_point(self, player_name):
        if player_name == "player1":
            self.player1_points += 1
        else:
            self.player2_points += 1

    def get_score(self):
        if self._is_tied():
            return self._tied_score()
        if self._is_endgame():
            return self._endgame_score()
        return self._running_score()

    def _tied_score(self):
        if self.player1_points >= DEUCE_THRESHOLD:
            return "Deuce"
        return f"{SCORE_NAMES[self.player1_points]}-All"

    def _endgame_score(self):
        difference = self.player1_points - self.player2_points
        leader = "player1" if difference > 0 else "player2"
        if abs(difference) >= WIN_MARGIN:
            return f"Win for {leader}"
        return f"Advantage {leader}"

    def _running_score(self):
        return f"{SCORE_NAMES[self.player1_points]}-{SCORE_NAMES[self.player2_points]}"

    def _is_tied(self):
        return self.player1_points == self.player2_points

    def _is_endgame(self):
        return max(self.player1_points, self.player2_points) >= ENDGAME_THRESHOLD
