"""Utility functions for training and inference in the AI Career Path Predictor."""

from __future__ import annotations

import pickle
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Tuple

import pandas as pd
from sklearn.cluster import KMeans
from sklearn.compose import ColumnTransformer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder


BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "data" / "career_dataset.csv"
ARTIFACT_PATH = BASE_DIR / "model" / "career_model.pkl"


@dataclass
class CareerModelArtifacts:
    """Container for model and metadata artifacts."""

    pipeline: Pipeline
    cluster_career_map: Dict[int, List[str]]
    career_skill_map: Dict[str, List[str]]


def normalize_skills(skills_text: str) -> List[str]:
    """Normalize user skill text into clean lowercase tokens."""
    if not skills_text:
        return []

    separators = [",", ";", "|"]
    normalized = skills_text.lower()
    for separator in separators[1:]:
        normalized = normalized.replace(separator, separators[0])

    return [skill.strip() for skill in normalized.split(separators[0]) if skill.strip()]


def load_dataset(data_path: Path = DATA_PATH) -> pd.DataFrame:
    """Load and validate dataset."""
    if not data_path.exists():
        raise FileNotFoundError(f"Dataset not found at {data_path}")

    df = pd.read_csv(data_path)
    required_columns = {"skills", "interests", "personality", "career"}
    missing_columns = required_columns - set(df.columns)
    if missing_columns:
        raise ValueError(f"Dataset missing required columns: {missing_columns}")

    return df


def build_training_frame(df: pd.DataFrame) -> Tuple[pd.DataFrame, Dict[str, List[str]]]:
    """Prepare data for training and create career -> skill mapping."""
    train_df = df.copy()
    career_skill_map: Dict[str, List[str]] = {}

    # Normalize skills and preserve per-career skill libraries.
    normalized_skills_col = []
    for _, row in train_df.iterrows():
        skills = normalize_skills(str(row["skills"]))
        normalized_skills_col.append(" ".join(skills))

        career = row["career"]
        if career not in career_skill_map:
            career_skill_map[career] = []
        career_skill_map[career].extend(skills)

    # Deduplicate while preserving stable ordering.
    for career, skills in career_skill_map.items():
        seen = set()
        career_skill_map[career] = [s for s in skills if not (s in seen or seen.add(s))]

    train_df["skills"] = normalized_skills_col
    train_df["interests"] = train_df["interests"].astype(str).str.lower()
    train_df["personality"] = train_df["personality"].astype(str).str.lower()

    return train_df, career_skill_map


def train_and_save_model(
    data_path: Path = DATA_PATH,
    artifact_path: Path = ARTIFACT_PATH,
    n_clusters: int = 6,
    random_state: int = 42,
) -> CareerModelArtifacts:
    """Train K-Means based clustering model and persist artifacts."""
    df = load_dataset(data_path)
    train_df, career_skill_map = build_training_frame(df)

    preprocessor = ColumnTransformer(
        transformers=[
            ("skills_tfidf", TfidfVectorizer(), "skills"),
            (
                "cat_features",
                OneHotEncoder(handle_unknown="ignore"),
                ["interests", "personality"],
            ),
        ]
    )

    pipeline = Pipeline(
        steps=[
            ("preprocessor", preprocessor),
            (
                "kmeans",
                KMeans(n_clusters=n_clusters, random_state=random_state, n_init=10),
            ),
        ]
    )

    pipeline.fit(train_df[["skills", "interests", "personality"]])
    train_df["cluster"] = pipeline.named_steps["kmeans"].labels_

    cluster_career_map = (
        train_df.groupby("cluster")["career"]
        .value_counts()
        .groupby(level=0)
        .apply(lambda s: list(s.index.get_level_values(1)[:3]))
        .to_dict()
    )

    artifacts = CareerModelArtifacts(
        pipeline=pipeline,
        cluster_career_map=cluster_career_map,
        career_skill_map=career_skill_map,
    )

    artifact_path.parent.mkdir(parents=True, exist_ok=True)
    with open(artifact_path, "wb") as file:
        pickle.dump(artifacts, file)

    return artifacts


def load_or_train_artifacts(
    artifact_path: Path = ARTIFACT_PATH,
    data_path: Path = DATA_PATH,
) -> CareerModelArtifacts:
    """Load trained artifacts from disk, or train if unavailable."""
    if artifact_path.exists():
        with open(artifact_path, "rb") as file:
            return pickle.load(file)

    return train_and_save_model(data_path=data_path, artifact_path=artifact_path)


def recommend_careers(
    user_skills: str,
    interest: str,
    personality: str,
    artifacts: CareerModelArtifacts,
) -> Tuple[List[str], int]:
    """Predict user cluster and return top careers for that cluster."""
    clean_skills = " ".join(normalize_skills(user_skills))
    input_df = pd.DataFrame(
        [
            {
                "skills": clean_skills,
                "interests": interest.lower(),
                "personality": personality.lower(),
            }
        ]
    )

    cluster = int(artifacts.pipeline.predict(input_df)[0])
    recommendations = artifacts.cluster_career_map.get(cluster, [])
    return recommendations[:3], cluster


def compute_skill_gap(user_skills: str, target_career: str, artifacts: CareerModelArtifacts) -> List[str]:
    """Return missing skills between user profile and selected career."""
    user_skill_set = set(normalize_skills(user_skills))
    required_skill_set = set(artifacts.career_skill_map.get(target_career, []))
    missing = sorted(required_skill_set - user_skill_set)
    return missing[:8]


def generate_career_roadmap(target_career: str, missing_skills: List[str]) -> List[str]:
    """Generate a simple step-by-step learning roadmap for a career."""
    steps = [
        f"Understand the day-to-day responsibilities of a {target_career}.",
        "Build foundational knowledge with beginner-friendly courses and documentation.",
    ]

    if missing_skills:
        steps.append("Focus on closing your skill gaps in this order: " + ", ".join(missing_skills) + ".")
    else:
        steps.append("You already cover key required skills; start building advanced projects.")

    steps.extend(
        [
            "Create 2-3 portfolio projects aligned with real-world business problems.",
            f"Tailor your resume and LinkedIn profile for {target_career} roles.",
            "Start applying for internships, freelance gigs, or entry-level opportunities.",
        ]
    )

    return steps
