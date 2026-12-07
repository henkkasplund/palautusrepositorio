from matchers import All, And, PlaysIn, HasAtLeast, HasFewerThan


class QueryBuilder:
    def __init__(self, luo_matcher=All):
        self._luo_matcher = luo_matcher

    def plays_in(self, team):
        return QueryBuilder(lambda: And(self._luo_matcher(), PlaysIn(team)))

    def has_at_least(self, value, attr):
        return QueryBuilder(lambda: And(self._luo_matcher(), HasAtLeast(value, attr)))

    def has_fewer_than(self, value, attr):
        return QueryBuilder(lambda: And(self._luo_matcher(), HasFewerThan(value, attr)))

    def build(self):
        return self._luo_matcher()
