def can_complete(completions_today: int) -> bool:
    """Allow one completion per habit per day."""
    return type(completions_today) is int and completions_today == 0


def earns_badge(streak_days: int) -> bool:
    """Check eligibility for a seven-day achievement badge."""
    return type(streak_days) is int and streak_days >= 7
