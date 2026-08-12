from data_extractor import DataExtractor
from data_analyzer import DataAnalyzer


class Calculator:
    def __init__(
        self,
        file_path,
        identifier_column,
        first_value_column,
        second_value_column
    ):
        self.extractor = DataExtractor(
            file_path,
            identifier_column,
            first_value_column,
            second_value_column
        )

        self.analyzer = DataAnalyzer()

    def calculate(self):
        data = self.extractor.extract()
        return self.analyzer.find_min_diff(data)