from rules import can_complete, earns_badge


def test_first_completion():
    assert can_complete(0) is True


def test_duplicate_completion():
    assert can_complete(1) is False


def test_badge_before_seven_days():
    assert earns_badge(6) is False


def test_badge_at_seven_days():
    assert earns_badge(7) is True
