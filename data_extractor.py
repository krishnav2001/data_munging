class DataExtractor:
    def __init__(self, file_path, identifier_column, first_value_column, second_value_column):
        self.file_path = file_path
        self.identifier_column = identifier_column
        self.first_value_column = first_value_column
        self.second_value_column = second_value_column

    def extract(self):
        extracted_data = []

        with open(self.file_path) as file:
            next(file)

            for line in file:
                data = line.split()

                if not data or not data[0].rstrip(".").isdigit():
                    continue

                identifier = data[self.identifier_column]
                first_value = int(data[self.first_value_column].replace("*", ""))
                second_value = int(data[self.second_value_column].replace("*", ""))

                extracted_data.append(
                    (identifier, first_value, second_value)
                )

        return extracted_data