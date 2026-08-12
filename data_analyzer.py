class DataAnalyzer():
    def find_min_diff(self,data):
            min_diff = float("inf")

            for identifier, first_value, second_value in data:
                  diff = first_value-second_value

                  if diff < min_diff:
                        min_diff = diff
                        min_identifier = identifier
            return min_identifier, min_diff            