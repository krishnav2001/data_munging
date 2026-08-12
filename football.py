from calculator import Calculator


FILE_PATH = "data/football.dat"

TEAM_COLUMN = 1
FOR_GOALS_COLUMN = 6
AGAINST_GOALS_COLUMN = 8


calculator = Calculator(
    FILE_PATH,
    TEAM_COLUMN,
    FOR_GOALS_COLUMN,
    AGAINST_GOALS_COLUMN
)

print(calculator.calculate())