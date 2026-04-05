# AI Career Path Predictor

An end-to-end machine learning + Streamlit project that predicts suitable career paths based on user:

- Skills (free text, comma separated)
- Interests (categorical)
- Personality traits (categorical)

The system uses **TF-IDF + OneHotEncoding + K-Means clustering** to map user profiles into career clusters, then recommends top careers with skill-gap analysis and a step-by-step roadmap.

---

## Project Structure

```text
AI-Career-Predictor/
│── data/
│   └── career_dataset.csv
│── model/
│   └── train_model.py
│── app.py
│── utils.py
│── requirements.txt
│── README.md
```

---

## Features

1. **User Input**
   - Skills (comma separated)
   - Interests (dropdown)
   - Personality (dropdown)

2. **Data Processing**
   - Skills vectorized using TF-IDF
   - Interests + personality encoded with OneHotEncoder

3. **Machine Learning Model**
   - K-Means clustering on profile vectors
   - Cluster-to-career mapping based on top careers in each cluster

4. **Recommendation Engine**
   - Returns top 3 careers for predicted cluster

5. **Skill Gap Analysis**
   - Compares user skills to career-required skills from dataset
   - Suggests missing skills

6. **Career Roadmap**
   - Generates practical learning roadmap for each recommended role

---

## Setup Instructions

### 1) Clone and enter project

```bash
git clone <your-repo-url>
cd AI-Career-Predictor
```

### 2) Create virtual environment (recommended)

```bash
python -m venv .venv
source .venv/bin/activate  # Linux/Mac
# .venv\Scripts\activate   # Windows
```

### 3) Install dependencies

```bash
pip install -r requirements.txt
```

### 4) Train model (optional explicit step)

```bash
python model/train_model.py
```

> Note: If `model/career_model.pkl` does not exist, `app.py` auto-trains and saves it on first run.

### 5) Run Streamlit app

```bash
streamlit run app.py
```

Open the local URL shown in terminal (typically `http://localhost:8501`).

---

## Dataset Format

`data/career_dataset.csv` columns:

- `skills` (semicolon-separated list)
- `interests`
- `personality`
- `career`

You can extend dataset rows for better recommendation quality.

---

## Example Usage

Input:
- Skills: `Python, SQL, Statistics, Machine Learning`
- Interest: `Tech`
- Personality: `Analytical`

Output (example):
- Data Scientist
- Machine Learning Engineer
- Data Analyst

Plus:
- Missing skills by role
- Step-by-step roadmap for each role

---

## Notes

- This is a sample educational project using a small synthetic dataset.
- For production use, train with a larger and validated real-world dataset.
- You can replace K-Means with supervised models when labeled data is more robust.
