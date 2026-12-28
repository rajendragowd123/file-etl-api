import pandas as pd


class CsvParser:
    def parse(self, path):
        return pd.read_csv(path)


class ExcelParser:
    def parse(self, path):
        return pd.read_excel(path)


PARSERS = {
    ".csv": CsvParser(),
    ".xlsx": ExcelParser(),
}


def get_parser(extension):
    parser = PARSERS.get(extension.lower())
    if parser is None:
        raise ValueError(f"No parser for {extension}")
    return parser