import re

from query_builder import QueryBuilder


_TEAM_CONDITION = re.compile(r"team\s*=\s*([A-Za-z0-9]+)")
_AT_LEAST_CONDITION = re.compile(r"([A-Za-z_][A-Za-z0-9_]*)\s*>=\s*(\d+)")
_FEWER_THAN_CONDITION = re.compile(r"([A-Za-z_][A-Za-z0-9_]*)\s*<\s*(\d+)")
_NUMERIC_ATTRIBUTES = {"goals", "assists", "points"}


def _append_condition(builder, condition):
    condition = condition.strip()

    match = _TEAM_CONDITION.fullmatch(condition)
    if match:
        return builder.plays_in(match.group(1))

    match = _AT_LEAST_CONDITION.fullmatch(condition)
    if match:
        attr, value = match.groups()
        if attr not in _NUMERIC_ATTRIBUTES:
            raise ValueError(f"Invalid numeric attribute: {attr!r}")
        return builder.has_at_least(int(value), attr)

    match = _FEWER_THAN_CONDITION.fullmatch(condition)
    if match:
        attr, value = match.groups()
        if attr not in _NUMERIC_ATTRIBUTES:
            raise ValueError(f"Invalid numeric attribute: {attr!r}")
        return builder.has_fewer_than(int(value), attr)

    raise ValueError(f"Invalid query condition: {condition!r}")


def parse(query):
    """Parse a query string into a matcher."""
    if not isinstance(query, str) or not query.strip():
        raise ValueError("Query must be a non-empty string")

    groups = re.split(r"\bor\b", query, flags=re.IGNORECASE)
    if any(not group.strip() for group in groups):
        raise ValueError("Query contains an empty or-group")

    group_builders = []
    for group in groups:
        conditions = re.split(r"\band\b", group, flags=re.IGNORECASE)
        if any(not condition.strip() for condition in conditions):
            raise ValueError("Query contains an empty condition")

        builder = QueryBuilder()
        for condition in conditions:
            builder = _append_condition(builder, condition)
        group_builders.append(builder)

    return QueryBuilder().one_of(*group_builders).build()
