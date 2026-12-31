# Netflix-Themed Exploratory Data Analysis (EDA) — Tirunex Task 3

## Project objective
Explore a Netflix-themed dataset using statistical summaries, visualizations, correlation analysis, and a structured report.

## Important dataset note
The included CSV is a **synthetic teaching dataset** created for learning and demonstration. It is not official Netflix data. `audience_score` and `engagement_index` are simulated teaching variables. Do not describe the results as real Netflix business findings. The Tirunex screenshot does not specify a dataset source, but confirm with your mentor if real-world data is required.

## Requirements
- Python 3.9 or newer
- pandas, numpy, matplotlib, seaborn

## Run on Windows (CMD)
1. Extract the ZIP file.
2. Open Command Prompt in the extracted project folder.
3. Install libraries:
   `py -m pip install -r requirements.txt`
4. Run:
   `py eda_project.py`
5. Open the `outputs` folder to view CSV summaries, findings, and PNG charts.

If `py` is not recognized, use `python` instead.

## Project workflow
1. Load and inspect the dataset.
2. Check missing values and duplicate rows.
3. Remove duplicate rows and label missing categories as Unknown.
4. Generate descriptive statistics.
5. Explore content type, genre, country, rating, movie runtime, and TV seasons.
6. Calculate correlations among numeric variables.
7. Save nine charts and an automated findings text file.

## Main deliverables
- `eda_project.py`: source code
- `data/netflix_sample_dataset.csv`: sample dataset
- `outputs/`: generated summaries, findings, and charts
- `Tirunex_EDA_Final_Report.pdf`: report included in this project

## Suggested submission
Submit the source code, dataset, output charts, and report together. Be prepared to explain what each chart shows and why correlation does not imply causation.
