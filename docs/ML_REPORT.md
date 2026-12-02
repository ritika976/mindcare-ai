# Machine Learning Emotion Classification Report

**Model Training Date**: 2026-12-02 08:24:04 UTC  
**Dataset Source**: Hugging Face `dair-ai/emotion` (public dataset, 6 emotion classes)  
**Target Emotion Classes**: `joy`, `sadness`, `anger`, `fear`, `love`, `surprise`  
**Validation Summary**: 20000 initial samples -> 52 exact duplicates removed -> **19948 unique samples** (Stratified 80/20 split: 15958 train / 3990 test).

### Class Distribution (Post-Deduplication)
| Emotion Class | Sample Count |
|---|---|
| `joy` | 6739 |
| `sadness` | 5793 |
| `anger` | 2703 |
| `fear` | 2369 |
| `love` | 1630 |
| `surprise` | 714 |

---

## 1. Model Comparison Summary
Three classification algorithms were trained using TF-IDF (`ngram_range=(1, 2)`, fit strictly on training data only to prevent data leakage):

| Model Architecture | Accuracy | Precision (Weighted) | Recall (Weighted) | F1-Score (Weighted) | F1-Score (Macro) |
|---|---|---|---|---|---|
| **Multinomial Naive Bayes** | 0.6837 | 0.7613 | 0.6837 | 0.6281 | 0.4659 |
| **Logistic Regression** | 0.8501 | 0.8534 | 0.8501 | 0.8451 | 0.7954 |
| **Linear SVM** | 0.8880 | 0.8873 | 0.8880 | 0.8872 | 0.8531 |

---

## 2. Best Model Selection: **Linear SVM**
- **Selected Model**: `Linear SVM`
- **Artifact Path**: `ml/models/emotion_classifier.joblib`
- **Accuracy**: `0.8880`
- **Weighted F1-Score**: `0.8872`

### Per-Class Detailed Performance
| Emotion Class | Precision | Recall | F1-Score | Support |
|---|---|---|---|---|
| `anger` | 0.902 | 0.867 | 0.884 | 540 |
| `fear` | 0.877 | 0.800 | 0.837 | 474 |
| `joy` | 0.900 | 0.927 | 0.913 | 1348 |
| `love` | 0.798 | 0.785 | 0.791 | 326 |
| `sadness` | 0.905 | 0.936 | 0.920 | 1159 |
| `surprise` | 0.809 | 0.741 | 0.774 | 143 |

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
