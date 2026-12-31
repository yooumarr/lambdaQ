# Resume Field Extractor

A lightweight, deterministic tool to extract **name, email, total years of experience, and skills** from plain-text resumes.

## Approach

This project uses a hybrid **rule-based and classical ML (keyword matching)** approach:

- **Regex:** Handles highly structured data like email addresses and years of experience.
- **Heuristics:** Handles name extraction by looking for title-cased lines at the top of the document.
- **Classical keyword matching:** Extracts skills by matching resume content against a predefined technical vocabulary.

This approach was chosen over local LLMs to guarantee deterministic reproducibility, zero heavy model downloads, and sub-second execution times.

## Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

## Setup Instructions

### Step 1: Navigate to the project directory

Open your terminal and change to the `resume-extractor` directory:

```bash
cd resume-extractor
```

### Step 2: Create a virtual environment

```bash
python -m venv venv
```

### Step 3: Activate the virtual environment

**macOS / Linux:**

```bash
source venv/bin/activate
```

**Windows:**

```bash
venv\Scripts\activate
```

### Step 4: Install dependencies

```bash
pip install -r requirements.txt
```

## Running the Project

### 1. Generate the Evaluation Dataset

Before running the evaluation, generate the test data.

This command creates:

- 20 synthetic plain-text resumes in the `resumes/` directory.
- A `ground_truth.csv` file containing hand-written correct answers.

Run:

```bash
python generate_data.py
```

You should see output confirming that 20 resumes have been generated.

### 2. Run the Evaluation

This is the main command for reproducing all evaluation results.

It will:

- Read all 20 generated text resumes.
- Extract name, email, years of experience, and skills from each resume.
- Compare predictions against the ground truth.
- Output accuracy percentages for each field.
- Show the 5 worst failures with detailed explanations.
- Display notes about the failed experiment.

Run:

```bash
python evaluate.py
```

The output will display evaluation metrics, failure analysis, and experiment notes.

### 3. Run Unit Tests

Run the following command to verify that the core extraction logic works correctly and to catch regressions:

```bash
pytest test_extractor.py
```

All tests should pass if the extractor is functioning correctly.

## Project Structure

```text
resume-extractor/
├── extractor.py          # Core extraction logic
├── generate_data.py      # Generates 20 synthetic resumes + ground truth CSV
├── evaluate.py           # Runs evaluation and prints metrics
├── test_extractor.py     # Unit tests
├── ground_truth.csv      # Hand-written correct answers (generated)
├── resumes/              # Directory with 20 .txt resume files (generated)
├── NOTES.md              # Approach, decisions, weaknesses, next steps
├── requirements.txt      # Python dependencies
└── README.md             # Project documentation
```

## Quick Start

Get everything running with just three commands:

```bash
python generate_data.py
python evaluate.py
pytest test_extractor.py
```

| Command | Description |
|---|---|
| `python generate_data.py` | Generates the synthetic evaluation dataset. |
| `python evaluate.py` | Runs the extraction evaluation and displays metrics. |
| `pytest test_extractor.py` | Runs unit tests to verify functionality. |

