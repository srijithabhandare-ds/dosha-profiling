"""Train and persist model artifacts for AI Career Path Predictor."""

from pathlib import Path
import sys

ROOT_DIR = Path(__file__).resolve().parents[1]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from utils import DATA_PATH, ARTIFACT_PATH, train_and_save_model


if __name__ == "__main__":
    artifacts = train_and_save_model(
        data_path=Path(DATA_PATH),
        artifact_path=Path(ARTIFACT_PATH),
    )
    print("Model trained successfully.")
    print(f"Saved model artifact: {ARTIFACT_PATH}")
    print(f"Total clusters: {artifacts.pipeline.named_steps['kmeans'].n_clusters}")
    print(f"Career clusters mapped: {len(artifacts.cluster_career_map)}")
