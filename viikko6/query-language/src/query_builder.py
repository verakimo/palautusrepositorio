from matchers import And, HasAtLeast, PlaysIn, All, HasFewerThan, Or


class QueryBuilder:
    def __init__(self, matcher=None):
        self.matcher = matcher if matcher is not None else All()

    def plays_in(self, team):
        return QueryBuilder(And(self.matcher, PlaysIn(team)))

    def has_at_least(self, value, attr):
        return QueryBuilder(And(self.matcher, HasAtLeast(value, attr)))

    def has_fewer_than(self, value, attr):
        return QueryBuilder(And(self.matcher, HasFewerThan(value, attr)))

    def one_of(self, *matchers):
        built_matchers = [
            matcher.build() if isinstance(matcher, QueryBuilder) else matcher
            for matcher in matchers
        ]
        return QueryBuilder(Or(*built_matchers))

    def build(self):
        return self.matcher