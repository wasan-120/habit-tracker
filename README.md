# Habit Tracker

## Project Overview
Habit Tracker is an application designed to help students
and employees build and maintain healthy daily habits.

## Core Features
- Create daily habits.
- Track daily habit completion.
- View progress and streaks.
- Receive reminders.
- Earn achievement badges.

## Business Rules
- Each habit can be completed only once per day.
- Users become eligible for a badge after a seven-day streak.

## Project Files
- rules.py: Business rules implementation.
- test_rules.py: Unit tests.
- .github/workflows/ci.yml: Automated quality checks.

## Installation and Testing
Install the required development tools:

    pip install pytest ruff mypy

Run the quality checks:

    ruff check .
    mypy rules.py
    pytest -v

## Contribution Workflow
Issue → Branch → Commit → Pull Request → Review → Merge

## Team Members
| Name | Role |
|---|---|
| Alaa | Product Owner |
| Wasan Al searie | Lead Developer |
| Jana Naif | QA Engineer |
| Ghadoof | UI/UX Designer |

## Project Status
Core business rules prototype.
