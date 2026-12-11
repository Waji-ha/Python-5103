
# Dataset Viewer – Final Project

# Project Overview

Dataset Viewer is a web-based application written in Python which lets users view, search, filter and sort student performance records. It also offers statistical summaries, charts and the ability to download the data as a CSV file. There are 200 student records in the Student Performance data provided by the instructor and 10 columns.

# Software Requirements

- Python 3.11 or later. This project was created with Python 3.12.
- A web browser (like Chrome, Edge or Firefox).
- Visual studio code or Terminal to execute the application.

# Dependencies

All needed packages are specified in the requirements.txt. The website is generated and handled by flask, the data is loaded and processed by pandas, and the charts are created with Matplotlib.

# Installation

1. Unzip the project and open the dataset_viewer folder in VS Code or a terminal.
2. Create virtual environment by running python -m venv .venv.
3. If you are using Windows PowerShell, first activate the PowerShell environment by running .\.venv\Scripts\Activate.ps1.
4. Use python -m pip install -r requirements.txt to install the necessary packages.

# Dataset Location

Save Student_Performance_Dataset.csv next to app.py. This file is automatically loaded by the application when it is started.

# Launching the Website

1. From the dataset_viewer folder, run python app.py.
2. Open a web browser and go to http://127.0.0.1:5000.
3. To exit from the application, hit Ctrl+C in the terminal.

# Main Features

There are four pages that can be accessed in the navigation menu: Home, Upload, View & Search, and Chart.

# Home

The Home page presents a welcome message, the current number of records that are loaded and buttons for the other pages.

# Upload

Users can choose a CSV file and upload it to show its content on the View & Search page. The application validates the file selected and displays error messages if it fails to upload.
- If the file doesn't end with .csv, the application will show “Only CSV files (.csv) are supported.”
- If the user clicks Upload without selecting a file, the app will show “Please choose a file before clicking Upload.”
- The program prints an error message if the CSV file is empty or is not readable, and then the program runs without stopping.

# View & Search

- The View & Search page shows students' record in tabular format. Also reports the number of rows, number of columns, number of duplicate records removed and number of missing values.
- The search feature enables users to choose a column and type a value to look for that value. For instance, you can Select the Student_ID column, enter S0010, and click Search to display that student’s record. If the search bar is blank, the app will show you “Please enter a word or value to search.” It will return “No matching records found” if it is unable to find anything.
- Filters to show records that match the selected program, academic year, or grade. One or more of these criteria may be used simultaneously by users.
- Sort sorts the records in ascending or descending order according to the selected column.
- Show All Records returns a complete copy of the data to the page.
- Download CSV will save all processed records in a CSV file.

# Chart

The total number of records will be displayed on the Chart page. A numeric column can be selected and the user can click Show Summary to display the means, minimum and maximum values.

The page also includes an average overall score for each program, and the percentage of students who passed or failed the program. Students whose Overall_Score is 60 or above on the assessment will be considered a pass. A score of less than 60 is considered failing.

On this page there are three charts.
- Average Overall Score by Program: This table represents a bar chart indicating the mean scores in comparison across programs.
- Study Hours vs. Overall score is a scatter plot that illustrates the relationship between the number of hours studied and overall score.
- Grade Distribution is a kind of donut chart that illustrates the percentage of students who are in each grade.

# Limitations

- Searching, filtering and sorting have to be done independently and cannot be executed together.
- Pass/fail summary and charts rely on certain columns of the Student Performance data.
- When the application is restarted, it loads the default data set.
- Testing was carried out only on the computer that the application was developed.







