# curs.pub.ro Feedback Processor

This repository contains a suite of automation and processing scripts designed to parse, aggregate, analyze, and format student feedback collected from [curs.pub.ro](http://curs.pub.ro) (a Moodle-based e-learning platform used at the National University of Science and Technology POLITEHNICA Bucharest). 

These scripts process raw feedback data (exported in JSON or XLS format), segment students by department/series, aggregate responses at various academic levels, calculate descriptive statistics (minimum, average, maximum, per-lecturer, and per-assistant stats), and generate formatted Excel (`.xlsx`) spreadsheets for reporting.

---

## 📋 System Requirements

To run the processing pipeline, ensure you have the following dependencies installed on your system:

*   **Linux/Bash environment** (tested on Ubuntu/Debian)
*   **Python 3.x**
*   **jq** (Command-line JSON processor)
*   **gnumeric** (Provides the `ssconvert` utility for CSV/XLSX conversions)

### Installing Dependencies

On Ubuntu/Debian-based systems, you can install the required packages using:
```bash
sudo apt update
sudo apt install python3 jq gnumeric
```

---

## 🛠️ Repository Contents

The project is structured into primary pipeline controllers, helper scripts, and the Python processing engine.

### Core Pipelines
*   `all-prepare` - Converts raw Moodle JSON exports to clean CSV files.
*   `do-all` - The master orchestration script that executes the separation, aggregation, analysis, and Excel conversion workflow.
*   `clean-all` - Cleans up all generated files (CSV, XLS, XLSX) and temporary directories, leaving only your raw input data.

### Parser & Processing Engines
*   `json2csv-folder` - Converts a folder containing Moodle JSON exports to CSVs.
*   `json2csv-file` - Extract questionnaire headers and student responses from a single Moodle JSON file.
*   `process_feedback.py` - The core Python engine. It computes min, average, max stats, and breaks down the feedback by course lecturers and assistants.
*   `process_folder` - Runs the Python engine on all CSV files in a directory.

### Aggregation & Structuring Helpers
*   `separate_acs` - Separates Automatic Control and Computer Science (ACS) feedback files into CTI (Computer Science) and IS (Systems Engineering) directories based on series prefixes.
*   `make_entire` - Aggregates all feedback files (e.g., Bachelor's `L-*.csv` and Master's `M-*.csv`) into single files.
*   `make_common` - Aggregates series-level feedback for the same course into a single file (e.g., `L-A1-S1-USO-all.csv` from series `CA`, `CB`, etc.).
*   `make_per_series` - Groups and aggregates feedback by series (e.g., CA, CB, CC, CD).
*   `make_per_semester` - Groups and aggregates feedback by semester and year levels.
*   `append_average` - Appends course-wide averages and series averages to individual teacher/assistant feedback files.

### Conversion Utilities
*   `csv2xlsx` - Batch-converts CSV folders to XLSX files using `ssconvert`.
*   `xls2csv.sh` - Legacy utility to batch-convert `.xls` or `.xlsx` files in a folder into `.csv` format.

---

## 🔄 Workflow Pipeline

The complete feedback processing workflow can be visualized as follows:

```mermaid
graph TD
    A[Moodle JSON Exports] -->|all-prepare| B(raw CSVs)
    B -->|do-all| C[separate_acs]
    C -->|CTI & IS separation| D(Raw CTI / IS CSVs)
    
    B & D -->|make_entire / make_common / make_per_series / make_per_semester| E(Aggregated CSVs)
    
    B & E -->|process_folder + process_feedback.py| F(Processed Statistics CSVs)
    
    F -->|append_average| G(Processed CSVs with Course/Series Averages)
    
    F & G & E -->|csv2xlsx| H[Final XLSX Spreadsheets]
```

---

## 🚀 Usage Guide

### Step 1: Set Up Directory Structure
Create a root data directory (e.g., `feedback_data/`) and copy your exported JSON files from curs.pub.ro into `json/raw/` under that folder:

```bash
mkdir -p feedback_data/json/raw
# Copy your Moodle questionnaire .json files into feedback_data/json/raw/
```

> [!IMPORTANT]
> The raw JSON files must follow the standard naming convention used by the department:
> `[L|M]-A[Year]-S[Semester]-[Course]-[Series].json`
> (e.g., `L-A1-S1-USO-CA.json` for Bachelor, Year 1, Semester 1, Uso course, series CA).

### Step 2: Convert JSON to CSV
Run the preparation script to convert raw JSON exports to CSVs:

```bash
./all-prepare feedback_data
```
This reads from `feedback_data/json/raw/`, produces clean CSV files in `feedback_data/csv/raw/`, and automatically strips out any temporary or irrelevant files.

### Step 3: Run the Processing Pipeline
Execute the master processing pipeline:

```bash
./do-all feedback_data
```
This script automates the entire aggregation, processing, averaging, and XLSX conversion.

### Step 4: Access Your Outputs
All generated outputs will be located in the `feedback_data/` directory. The structure will be:

*   `feedback_data/csv/` - Intermediate aggregated CSVs (entire, common, per-series, per-semester).
*   `feedback_data/sep/` - Raw CSVs separated by department (`cti/` and `is/`).
*   `feedback_data/processed/` - CSVs after calculating metrics (Min, Average, Max, and per-teacher/assistant breakdown).
*   `feedback_data/sep-processed/` - Processed CSVs for CTI/IS, including a subfolder `average/` containing course/series benchmark averages appended.
*   `feedback_data/xlsx/` - Converted spreadsheets of basic aggregated data.
*   `feedback_data/processed-xlsx/` - Converted spreadsheets of processed global metrics.
*   `feedback_data/sep-processed-xlsx/` - **The final spreadsheets for teachers and departments**, containing detailed evaluations, breakdowns, and average benchmarks.

### Cleanup
To reset the data directory and remove all generated files (keeping only your raw `json/raw` input):

```bash
./clean-all feedback_data
```

---

## 📊 Evaluation Metrics & Questionnaire Structure

The Python processor (`process_feedback.py`) parses columns **4 through 21** of the feedback questionnaire (mapping to questions 1–18 in Moodle):

| Index | Questionnaire Topic | Question Context / Text |
| :---: | :--- | :--- |
| **4** | General Evaluation | General course/lab quality rating |
| **5** | Expected Grade | Expected grade for the course |
| **6** | Workload | General student workload (low, average, high) |
| **7** | Infrastructure | Location equipment and room conditions |
| **8** | Attendance | Student attendance percentage |
| **9** | Course Mastery | Lecturer's knowledge and stapanirea materiei |
| **10**| Presentation Method | Lecturer's method of explanation |
| **11**| Stimulation | Course stimulation of interest |
| **12**| Course Behavior | Lecturer's attitude and behavior |
| **13**| Course Materials | Sufficiency of course materials |
| **14**| Application Mastery | Assistant's knowledge and preparation |
| **15**| Individual Support | Assistant's support for individual activity |
| **16**| Q&A | Assistant's answers to student questions |
| **17**| Application Behavior| Assistant's attitude and behavior |
| **18**| Application Materials| Sufficiency of application/laboratory guides |
| **19**| Study Time | Number of study hours spent per week for homework |
| **20**| Homework Difficulty | Quantity and difficulty of tasks/homework |
| **21**| Homework Utility | Homework usefulness in understanding the subject |

The script processes these responses to output:
*   **Minim / Mediu / Maxim**: General statistics for each question.
*   **Titulari Curs**: Average ratings of each course lecturer.
*   **Asistenți**: Average ratings of each laboratory assistant.

---

## 📜 License
This project is developed and maintained by the Computer Science Department (cs.pub.ro) at University POLITEHNICA of Bucharest.
