from calculator import Calculator


FILE_PATH = "data/weather.dat"

DAY_COLUMN = 0
MAX_TEMPERATURE_COLUMN = 1
MIN_TEMPERATURE_COLUMN = 2


calculator = Calculator(
    FILE_PATH,
    DAY_COLUMN,
    MAX_TEMPERATURE_COLUMN,
    MIN_TEMPERATURE_COLUMN
)

print(calculator.calculate())