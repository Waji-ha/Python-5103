# dataset_manager.py
# Responsibility: hold the data and answer questions about it.
# It loads the instructor-provided dataset with pandas.

import pandas as pd

DATASET_FILE = "Student_Performance_Dataset.csv"


class DatasetManager:

    def __init__(self):
        self.df = pd.DataFrame()
        self.columns = []
        self.rows = []
        self.duplicates_removed = 0
        self.missing_values = 0
        self.load_error = self.load_csv(DATASET_FILE)   # load the dataset at start-up

    def load_csv(self, file):
        """Read a CSV file with pandas.
        Returns None if it worked, or an error message if it did not."""
        try:
            df = pd.read_csv(file)
        except FileNotFoundError:
            return "The dataset file was not found. Please upload a CSV file."
        except pd.errors.EmptyDataError:
            return "The file is empty. Please choose a CSV file with data."
        except Exception:
            return "This file could not be read as a CSV. Please check the file."

        if df.empty:
            return "The file has column names but no records."

        # Cleaning: remove duplicate rows and count missing values
        self.duplicates_removed = len(df) - len(df.drop_duplicates())
        df = df.drop_duplicates()
        self.missing_values = int(df.isna().sum().sum())

        self.df = df
        self.columns = list(df.columns)
        self.rows = df.fillna("").to_dict("records")   # empty cells -> "Missing" on the page
        return None

    def get_columns(self):
        return self.columns

    def get_rows(self):
        return self.rows

    def count_rows(self):
        return len(self.rows)

    def count_columns(self):
        return len(self.columns)

    def numeric_columns(self):
        """Columns that contain numbers."""
        return list(self.df.select_dtypes("number").columns)

    def unique_values(self, column):
        """The different values in a column (for the filter dropdowns)."""
        if column not in self.columns:
            return []
        return sorted(str(v) for v in self.df[column].unique())

    def search(self, column, value):
        """Return the rows where the chosen column contains the value."""
        value = value.strip().lower()
        return [row for row in self.rows if value in str(row[column]).lower()]

    def filter(self, program, year, grade):
        """Return the rows that match the chosen Program, Academic_Year and Grade."""
        rows = self.rows
        if program:
            rows = [row for row in rows if row["Program"] == program]
        if year:
            rows = [row for row in rows if str(row["Academic_Year"]) == year]
        if grade:
            rows = [row for row in rows if row["Grade"] == grade]
        return rows

    def sort(self, column, descending):
        """Return all rows sorted by a column (ascending or descending)."""
        return self.df.sort_values(column, ascending=not descending).fillna("").to_dict("records")

    def number_summary(self, column):
        """Average, minimum and maximum of a number column."""
        values = self.df[column]
        return {"average": round(values.mean(), 2), "minimum": values.min(), "maximum": values.max()}

    def pass_fail(self):
        """Number and percent of students who passed (Overall_Score 60 or higher) and failed."""
        total = self.count_rows()
        passed = int((self.df["Overall_Score"] >= 60).sum())
        failed = total - passed
        return [("Pass", passed, round(passed / total * 100, 1)),
                ("Fail", failed, round(failed / total * 100, 1))]

    def average_by_program(self):
        """Average Overall_Score for each program."""
        averages = self.df.groupby("Program")["Overall_Score"].mean().round(2)
        return list(averages.items())

    def value_counts(self, column):
        """Count how often each value appears (top 10).
        Empty cells are counted as 'Missing'."""
        counts = {}
        for row in self.rows:
            cell = str(row[column]) or "Missing"
            counts[cell] = counts.get(cell, 0) + 1
        return sorted(counts.items(), key=lambda item: item[1], reverse=True)[:10]

    def to_csv(self):
        """Return all processed records as CSV text (for downloading)."""
        return self.df.to_csv(index=False)