# app.py
# Responsibility: the routes (pages) of the website.
# It reads the user's input, checks it (validation),
# asks DatasetManager / ChartBuilder for results,
# and sends them to the HTML templates.

from flask import Flask, render_template, request, flash, redirect, url_for, Response
from dataset_manager import DatasetManager
from charts import ChartBuilder

app = Flask(__name__)
app.secret_key = "milestone2"   # needed for flash (feedback) messages

data = DatasetManager()
chart_builder = ChartBuilder()


# ---------- Page 1: Home ----------
@app.route("/")
def home():
    # Missing dataset file
    if data.count_rows() == 0 and data.load_error:
        flash(data.load_error, "error")
    return render_template("home.html",
                           total_rows=data.count_rows(),
                           total_columns=data.count_columns())


# ---------- Page 2: Upload ----------
@app.route("/upload", methods=["GET", "POST"])
def upload():
    if request.method == "POST":
        file = request.files.get("csv_file")

        # Validation 1: no file chosen
        if file is None or file.filename == "":
            flash("Please choose a file before clicking Upload.", "error")

        # Validation 2: file is not a CSV
        elif not file.filename.lower().endswith(".csv"):
            flash("Only CSV files (.csv) are supported.", "error")

        else:
            error = data.load_csv(file)          # Python reads the file with pandas
            if error:
                flash(error, "error")
            else:
                flash(f"'{file.filename}' loaded: {data.count_rows()} rows.", "success")
                return redirect(url_for("view_data"))

    return render_template("upload.html")


# ---------- Page 3: View & Search ----------
@app.route("/data")
def view_data():
    column = request.args.get("column", "")
    value = request.args.get("value", "")
    sort_column = request.args.get("sort_column", "")
    order = request.args.get("order", "asc")
    program = request.args.get("program", "")
    year = request.args.get("year", "")
    grade = request.args.get("grade", "")
    rows = data.get_rows()

    # Missing dataset file
    if data.count_rows() == 0 and data.load_error:
        flash(data.load_error, "error")

    if "value" in request.args:          # the Search button was clicked
        # Validation 3: no valid column chosen
        if column not in data.get_columns():
            flash("Please select a column to search.", "error")
        # Validation 4: empty search box
        elif value.strip() == "":
            flash("Please enter a word or value to search.", "error")
        else:
            rows = data.search(column, value)
            if len(rows) == 0:
                flash("No matching records found.", "error")

    # Filter
    if "program" in request.args:        # the Filter button was clicked
        rows = data.filter(program, year, grade)
        if len(rows) == 0:
            flash("No matching records found.", "error")

    # Sort
    if sort_column:
        if sort_column not in data.get_columns():
            flash("Please select a column to sort by.", "error")
        else:
            rows = data.sort(sort_column, order == "desc")

    return render_template("data.html",
                           columns=data.get_columns(),
                           rows=rows,
                           total_rows=data.count_rows(),
                           total_columns=data.count_columns(),
                           duplicates=data.duplicates_removed,
                           missing=data.missing_values,
                           column=column,
                           value=value,
                           sort_column=sort_column,
                           order=order,
                           programs=data.unique_values("Program"),
                           years=data.unique_values("Academic_Year"),
                           grades=data.unique_values("Grade"),
                           program=program,
                           year=year,
                           grade=grade)


# ---------- Export: download the records as a CSV file ----------
@app.route("/export")
def export():
    if data.count_rows() == 0:
        flash("There are no records to export.", "error")
        return redirect(url_for("view_data"))
    return Response(data.to_csv(), mimetype="text/csv",
                    headers={"Content-Disposition": "attachment; filename=processed_records.csv"})


# ---------- Page 4: Chart ----------
@app.route("/chart")
def chart():
    num_column = request.args.get("num_column", "")
    summary = None
    pass_fail = None
    averages = None
    program_chart = None
    scatter_chart = None
    pie_chart = None

    # Summary 1: average, minimum, maximum
    if num_column:
        if num_column not in data.numeric_columns():
            flash("Please select a number column.", "error")
        else:
            summary = data.number_summary(num_column)

    # Summaries 2 and 3 + three charts
    if data.count_rows() > 0:
        try:
            pass_fail = data.pass_fail()
            averages = data.average_by_program()
            program_chart = chart_builder.build_program_chart(averages)
            scatter_chart = chart_builder.build_scatter_chart(data.df)
            pie_chart = chart_builder.build_pie_chart(data.value_counts("Grade"), "Grade")
        except Exception:
            flash("Some summaries and charts could not be created for this dataset.", "error")

    return render_template("chart.html",
                           numeric_columns=data.numeric_columns(),
                           total_rows=data.count_rows(),
                           num_column=num_column,
                           summary=summary,
                           pass_fail=pass_fail,
                           averages=averages,
                           program_chart=program_chart,
                           scatter_chart=scatter_chart,
                           pie_chart=pie_chart)


if __name__ == "__main__":
    app.run(debug=True)