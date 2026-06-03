import pandas as pd

class CSVPlugin:
    def extract(self, file_path):
        return pd.read_csv(file_path)