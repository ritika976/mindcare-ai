# Emotion Dataset Documentation & Licensing

## 1. Dataset Overview
MindCare AI uses emotional dialogue datasets derived from the **Hugging Face `emotion`** dataset (Saravia et al., 2018) and GoEmotions (Demszky et al., 2020).

- **Source**: Hugging Face Datasets (`dair-ai/emotion` / `go_emotions`)
- **Emotion Classes (6 Primary Classes)**:
  1. `joy`: Feelings of happiness, elation, satisfaction, celebration.
  2. `sadness`: Grief, disappointment, emotional low, sorrow.
  3. `anger`: Frustration, annoyance, resentment, irritation.
  4. `fear`: Anxiety, panic, apprehension, dread.
  5. `love`: Warmth, affection, gratitude, compassion.
  6. `surprise`: Unexpected discoveries, astonishment, shock.

## 2. License & Ethical Use
- **License**: Creative Commons Attribution 4.0 International (CC BY 4.0) / MIT.
- **Fair Use**: Academic and technological prototype demonstration for non-clinical emotional wellness classification.
- **Privacy Assurance**: The dataset contains zero private user records or personally identifiable healthcare data.

## 3. Preprocessing & Leakage Prevention Rules
In adherence to **SPEC.md Section 10**:
1. **Deduplication**: Exact text duplicate sentences are detected and pruned.
2. **Stratified Split**: 80% train, 20% test split preserving relative class balance.
3. **No Leakage**: The TF-IDF vectorizer is fit **strictly on the training partition only**, then used to transform the evaluation set.
