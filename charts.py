# charts.py
# Responsibility: draw the charts with Matplotlib.

import io
import base64

import matplotlib
matplotlib.use("Agg")   # draw charts without opening a window
import matplotlib.pyplot as plt


class ChartBuilder:

    def build_bar_chart(self, counts, column):
        """Draw a bar chart and return it as text the web page can show."""
        labels = [label for label, number in counts]
        values = [number for label, number in counts]

        fig, ax = plt.subplots(figsize=(7, 4))
        ax.bar(labels, values)
        ax.set_title(f"Most common values in '{column}'")
        ax.set_xlabel(column)
        ax.set_ylabel("Count")
        fig.tight_layout()

        buffer = io.BytesIO()
        fig.savefig(buffer, format="png")
        plt.close(fig)
        return base64.b64encode(buffer.getvalue()).decode("utf-8")

    def build_program_chart(self, averages):
        """Draw the average Overall_Score for each program."""
        programs = [program for program, average in averages]
        values = [average for program, average in averages]

        fig, ax = plt.subplots(figsize=(7, 4))
        ax.bar(programs, values)
        ax.set_title("Average Overall Score by Program")
        ax.set_xlabel("Program")
        ax.set_ylabel("Average Overall Score")
        fig.tight_layout()

        buffer = io.BytesIO()
        fig.savefig(buffer, format="png")
        plt.close(fig)
        return base64.b64encode(buffer.getvalue()).decode("utf-8")

    def build_scatter_chart(self, df):
        """Draw study hours against overall score (one dot per student)."""
        fig, ax = plt.subplots(figsize=(7, 4))
        ax.scatter(df["Study_Hours_Per_Week"], df["Overall_Score"])
        ax.set_title("Study Hours vs. Overall Score")
        ax.set_xlabel("Study Hours Per Week")
        ax.set_ylabel("Overall Score")
        fig.tight_layout()

        buffer = io.BytesIO()
        fig.savefig(buffer, format="png")
        plt.close(fig)
        return base64.b64encode(buffer.getvalue()).decode("utf-8")

    def build_pie_chart(self, counts, column):
        """Draw a donut chart of how often each value appears (e.g. Grade)."""
        counts = sorted(counts)                   # A, B, C, D, F order
        labels = [label for label, number in counts]
        values = [number for label, number in counts]

        fig, ax = plt.subplots(figsize=(7, 4))
        ax.pie(values, labels=labels, autopct="%1.1f%%", pctdistance=0.8,
               wedgeprops={"width": 0.4})
        ax.set_title(f"{column} Distribution")
        ax.legend(labels, title=column, loc="center left", bbox_to_anchor=(1, 0.5))
        fig.tight_layout()

        buffer = io.BytesIO()
        fig.savefig(buffer, format="png")
        plt.close(fig)
        return base64.b64encode(buffer.getvalue()).decode("utf-8")