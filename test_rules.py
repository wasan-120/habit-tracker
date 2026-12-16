from rules import can_complete, earns_badge


def test_can_complete_zero():  # TC1
    # Arrange
    completions = 0
    # Act
    result = can_complete(completions)
    # Assert
    assert result is True


def test_can_complete_one():  # TC2
    # Arrange
    completions = 1
    # Act
    result = can_complete(completions)
    # Assert
    assert result is False


def test_badge_six_days():  # TC3
    # Arrange
    days = 6
    # Act
    result = earns_badge(days)
    # Assert
    assert result is False


def test_badge_seven_days():  # TC4
    # Arrange
    days = 7
    # Act
    result = earns_badge(days)
    # Assert
    assert result is True
