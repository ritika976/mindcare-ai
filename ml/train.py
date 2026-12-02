import re
import joblib
from datetime import datetime, timezone
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.linear_model import LogisticRegression
from sklearn.svm import LinearSVC
from sklearn.metrics import (
    accuracy_score,
    precision_recall_fscore_support,
    classification_report,
    confusion_matrix,
)
from sklearn.pipeline import Pipeline

BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_DIR = BASE_DIR / "ml" / "models"
DOCS_DIR = BASE_DIR / "docs"
IMAGES_DIR = DOCS_DIR / "images"

MODEL_DIR.mkdir(parents=True, exist_ok=True)
IMAGES_DIR.mkdir(parents=True, exist_ok=True)

LABEL_MAP = {0: "sadness", 1: "joy", 2: "love", 3: "anger", 4: "fear", 5: "surprise"}

FALLBACK_DATA = [
    ("i feel so happy and peaceful today", "joy"),
    ("i am thrilled about my new promotion at work", "joy"),
    ("i feel completely heartbroken and down", "sadness"),
    ("nothing seems to go right and i feel miserable", "sadness"),
    ("i am furious at how unfairly i was treated", "anger"),
    ("this makes my blood boil and i feel irritated", "anger"),
    ("i feel terrified and my heart is beating fast", "fear"),
    ("overwhelmed by anxiety about what tomorrow brings", "fear"),
    ("i feel so affectionate and warm towards my partner", "love"),
    ("feeling so loved supported and cherished today", "love"),
    ("i am completely shocked and amazed by this news", "surprise"),
    ("did not see that coming at all what a stunner", "surprise"),
] * 4


def load_emotion_dataframe() -> tuple[pd.DataFrame, str]:
    """Loads public Hugging Face `dair-ai/emotion` dataset, falling back gracefully if offline."""
    try:
        from datasets import load_dataset
        ds = load_dataset("dair-ai/emotion", trust_remote_code=False)
        rows = []
        for split_name in ["train", "validation", "test"]:
            if split_name in ds:
                for item in ds[split_name]:
                    rows.append((item["text"], LABEL_MAP.get(item["label"], "sadness")))
        df = pd.DataFrame(rows, columns=["text", "emotion"])
        return df, "Hugging Face `dair-ai/emotion` (public dataset, 6 emotion classes)"
    except Exception as e:
        print(f"Could not download public dataset ({e}); using local fallback corpus.")
        df = pd.DataFrame(FALLBACK_DATA, columns=["text", "emotion"])
        return df, "Local Fallback Emotion Corpus"


def run_ml_pipeline():
    print("=== Step 1: Data Preparation & Validation ===")
    df, dataset_source = load_emotion_dataframe()
    initial_count = len(df)
    df["text_norm"] = df["text"].astype(str).str.strip().str.lower()
    df = df.drop_duplicates(subset=["text_norm"]).drop(columns=["text_norm"]).reset_index(drop=True)
    duplicates_removed = initial_count - len(df)
    print(f"Dataset source: {dataset_source}")
    print(f"Initial samples: {initial_count} | Deduplicated samples: {len(df)} (Removed {duplicates_removed} duplicates)")
    class_dist = df["emotion"].value_counts()
    print(f"Class Distribution:\n{class_dist}")

    X = df["text"]
    y = df["emotion"]
    classes = sorted(y.unique())

    # Stratified Train/Test Split (80/20)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.20, random_state=42, stratify=y
    )
    print(f"Train samples: {len(X_train)}, Test samples: {len(X_test)}")

    models = {
        "Multinomial Naive Bayes": MultinomialNB(alpha=0.5),
        "Logistic Regression": LogisticRegression(C=2.0, max_iter=500, random_state=42),
        "Linear SVM": LinearSVC(C=1.0, random_state=42),
    }

    results = {}
    best_model_name = None
    best_f1 = -1.0
    best_pipeline = None

    print("\n=== Step 2: Training & Model Comparison ===")
    for name, clf in models.items():
        # Fit TF-IDF strictly on training data inside Pipeline (prevents leakage)
        pipeline = Pipeline([
            ("tfidf", TfidfVectorizer(ngram_range=(1, 2), max_features=25000, sublinear_tf=True)),
            ("classifier", clf),
        ])
        pipeline.fit(X_train, y_train)
        y_pred = pipeline.predict(X_test)

        acc = accuracy_score(y_test, y_pred)
        prec_w, rec_w, f1_w, _ = precision_recall_fscore_support(y_test, y_pred, average="weighted", zero_division=0)
        prec_m, rec_m, f1_m, _ = precision_recall_fscore_support(y_test, y_pred, average="macro", zero_division=0)

        results[name] = {
            "accuracy": float(acc),
            "precision_weighted": float(prec_w),
            "recall_weighted": float(rec_w),
            "f1_weighted": float(f1_w),
            "f1_macro": float(f1_m),
            "classification_report": classification_report(y_test, y_pred, zero_division=0, output_dict=True),
        }
        print(f"[{name}] Acc: {acc:.4f} | Prec(W): {prec_w:.4f} | Rec(W): {rec_w:.4f} | F1(W): {f1_w:.4f} | F1(Macro): {f1_m:.4f}")

        cm = confusion_matrix(y_test, y_pred, labels=classes)
        plt.figure(figsize=(7, 5))
        sns.heatmap(cm, annot=True, fmt="d", cmap="Teal" if hasattr(plt.cm, "Teal") else "YlGnBu", xticklabels=classes, yticklabels=classes)
        plt.title(f"Confusion Matrix: {name}")
        plt.ylabel("Actual Emotion")
        plt.xlabel("Predicted Emotion")
        plt.tight_layout()
        filename_safe = re.sub(r"\s+", "_", name.lower())
        cm_path = IMAGES_DIR / f"confusion_matrix_{filename_safe}.png"
        plt.savefig(cm_path, dpi=140)
        plt.close()

        if f1_w > best_f1:
            best_f1 = f1_w
            best_model_name = name
            best_pipeline = pipeline

    print(f"\n=== Step 3: Best Model Selection ===")
    print(f"Selected: '{best_model_name}' (Weighted F1: {best_f1:.4f})")

    best_model_path = MODEL_DIR / "emotion_classifier.joblib"
    joblib.dump({
        "pipeline": best_pipeline,
        "model_name": best_model_name,
        "classes": classes,
        "dataset_source": dataset_source,
        "dataset_size": len(df),
        "metrics": results[best_model_name],
    }, best_model_path)
    print(f"Saved serialized model artifact to: {best_model_path}")

    dist_rows = "\n".join(f"| `{k}` | {int(v)} |" for k, v in class_dist.items())

    report_content = f"""# Machine Learning Emotion Classification Report

**Model Training Date**: {datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M:%S UTC')}  
**Dataset Source**: {dataset_source}  
**Target Emotion Classes**: `joy`, `sadness`, `anger`, `fear`, `love`, `surprise`  
**Validation Summary**: {initial_count} initial samples -> {duplicates_removed} exact duplicates removed -> **{len(df)} unique samples** (Stratified 80/20 split: {len(X_train)} train / {len(X_test)} test).

### Class Distribution (Post-Deduplication)
| Emotion Class | Sample Count |
|---|---|
{dist_rows}

---

## 1. Model Comparison Summary
Three classification algorithms were trained using TF-IDF (`ngram_range=(1, 2)`, fit strictly on training data only to prevent data leakage):

| Model Architecture | Accuracy | Precision (Weighted) | Recall (Weighted) | F1-Score (Weighted) | F1-Score (Macro) |
|---|---|---|---|---|---|
"""
    for name, m in results.items():
        report_content += (
            f"| **{name}** | {m['accuracy']:.4f} | {m['precision_weighted']:.4f} | "
            f"{m['recall_weighted']:.4f} | {m['f1_weighted']:.4f} | {m['f1_macro']:.4f} |\n"
        )

    report_content += f"""
---

## 2. Best Model Selection: **{best_model_name}**
- **Selected Model**: `{best_model_name}`
- **Artifact Path**: `ml/models/emotion_classifier.joblib`
- **Accuracy**: `{results[best_model_name]['accuracy']:.4f}`
- **Weighted F1-Score**: `{results[best_model_name]['f1_weighted']:.4f}`

### Per-Class Detailed Performance
| Emotion Class | Precision | Recall | F1-Score | Support |
|---|---|---|---|---|
"""
    class_report = results[best_model_name]["classification_report"]
    for c in classes:
        if c in class_report:
            row = class_report[c]
            report_content += f"| `{c}` | {row['precision']:.3f} | {row['recall']:.3f} | {row['f1-score']:.3f} | {int(row['support'])} |\n"

    report_content += """
---

## 3. Confusion Matrix Visualizations
- Multinomial Naive Bayes: `docs/images/confusion_matrix_multinomial_naive_bayes.png`
- Logistic Regression: `docs/images/confusion_matrix_logistic_regression.png`
- Linear SVM: `docs/images/confusion_matrix_linear_svm.png`

---

## 4. Ethical & Clinical Limitations
1. **Non-Diagnostic Scope**: Emotion classification scores reflect conversational sentiment nuances and **must never be interpreted as psychological or psychiatric diagnoses**.
2. **Domain Shift**: The public dataset consists primarily of short English social-media/diary sentences; code-mixed Hinglish or clinical idioms may yield lower confidence.
3. **Safety Primacy**: This classifier does **not** determine self-harm or crisis safety alone. Crisis screening remains the non-overridable responsibility of the Deterministic Pre-LLM Safety Screen.
"""
    report_path = DOCS_DIR / "ML_REPORT.md"
    with open(report_path, "w", encoding="utf-8") as f:
        f.write(report_content)
    print(f"Generated comprehensive ML report at: {report_path}")


if __name__ == "__main__":
    run_ml_pipeline()
