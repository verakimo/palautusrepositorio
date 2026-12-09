import re

from query_builder import QueryBuilder


_TOKEN_PATTERN = re.compile(r"\s*(>=|[<>=]|[A-Za-z_][A-Za-z_0-9]*|\d+)")
_NUMERIC_ATTRIBUTES = {"goals", "assists", "points"}


class _Parser:
    def __init__(self, query):
        self._tokens = self._tokenize(query)
        self._position = 0

    def _tokenize(self, query):
        if not isinstance(query, str):
            raise ValueError("Query must be a string")

        tokens = []
        position = 0
        while position < len(query):
            if query[position:].isspace():
                break

            match = _TOKEN_PATTERN.match(query, position)
            if match is None:
                raise ValueError(f"Invalid token at position {position}")

            tokens.append(match.group(1))
            position = match.end()

        if not tokens:
            raise ValueError("Query cannot be empty")

        return tokens

    def _take(self, expected=None):
        if self._position >= len(self._tokens):
            raise ValueError("Unexpected end of query")

        token = self._tokens[self._position]
        if expected is not None and token != expected:
            raise ValueError(f"Expected '{expected}', got '{token}'")

        self._position += 1
        return token

    def parse(self):
        matcher = self._parse_or()
        if self._position != len(self._tokens):
            raise ValueError(f"Unexpected token '{self._tokens[self._position]}'")

        return matcher.build()

    def _peek(self):
        if self._position >= len(self._tokens):
            return None
        return self._tokens[self._position]

    def _parse_or(self):
        branches = [self._parse_and()]
        while self._peek() == "or":
            self._take("or")
            branches.append(self._parse_and())

        if len(branches) == 1:
            return branches[0]
        return QueryBuilder().one_of(*branches)

    def _parse_and(self):
        matcher = self._parse_unary()
        while self._peek() == "and":
            self._take("and")
            matcher = matcher.and_(self._parse_unary())
        return matcher

    def _parse_unary(self):
        if self._peek() == "not":
            self._take("not")
            return self._parse_predicate().not_()
        return self._parse_predicate()

    def _parse_predicate(self):
        attribute = self._take()
        operator = self._take()

        if attribute == "team":
            if operator != "=":
                raise ValueError("Team conditions must use '='")
            team = self._take()
            return QueryBuilder().plays_in(team)

        if attribute not in _NUMERIC_ATTRIBUTES:
            raise ValueError(f"Unknown attribute '{attribute}'")

        value_token = self._take()
        if not value_token.isdecimal():
            raise ValueError("Numeric conditions require an integer")
        value = int(value_token)

        if operator == ">=":
            return QueryBuilder().has_at_least(value, attribute)
        if operator == "<":
            return QueryBuilder().has_fewer_than(value, attribute)

        raise ValueError(f"Unsupported operator '{operator}'")


def parse(query):
    return _Parser(query).parse()