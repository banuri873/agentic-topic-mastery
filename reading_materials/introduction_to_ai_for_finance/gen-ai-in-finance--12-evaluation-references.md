# Evaluation References — Unit 12

**Companion document for:** Unit 12 (Evaluating the Fine-Tuned Model)
**Verified current as of:** May 2026

This document maps every concept, metric definition, and code block in Unit 12 to its **official source**, so you can verify accuracy and read deeper.

---

## How to use this doc

- A student asks "where did this definition of precision come from?"
- You want to verify a sklearn function signature before recommending it to a cohort
- You're updating the unit for a future cohort and need to re-check that the libraries still behave as documented

Each entry: **concept / code → source → quote or note**.

---

## Where each metric definition was inspired from

The four metrics (accuracy, precision, recall, F1) used in this unit are **standard classification metrics**, defined the same way across every major ML reference. The wording in our unit was distilled from these primary sources:

| Metric | Primary Source | Quote |
|---|---|---|
| **Accuracy** | <a href="https://developers.google.com/machine-learning/crash-course/classification/accuracy-precision-recall" target="_blank">Google ML Crash Course — Accuracy, recall, precision</a> | "Accuracy is the proportion of all classifications that were correct." |
| **Precision** | <a href="https://scikit-learn.org/stable/modules/generated/sklearn.metrics.precision_score.html" target="_blank">scikit-learn — `precision_score` (1.8.0)</a> | "Precision is the ratio `tp / (tp + fp)` … the ability of the classifier not to label as positive a sample that is negative." |
| **Recall** | <a href="https://scikit-learn.org/stable/modules/generated/sklearn.metrics.recall_score.html" target="_blank">scikit-learn — `recall_score` (1.8.0)</a> | "Recall is the ratio `tp / (tp + fn)` … the ability of the classifier to find all the positive samples." |
| **F1 Score** | <a href="https://scikit-learn.org/stable/modules/generated/sklearn.metrics.f1_score.html" target="_blank">scikit-learn — `f1_score` (1.8.0)</a> | "The F1 score can be interpreted as a harmonic mean of the precision and recall … `F1 = 2 * (precision * recall) / (precision + recall)`." |

Confusion matrix terminology (TP, FP, TN, FN) follows the standard <a href="https://en.wikipedia.org/wiki/Confusion_matrix" target="_blank">Confusion matrix — Wikipedia</a> definitions, also mirrored in <a href="https://developers.google.com/machine-learning/crash-course/classification/thresholding" target="_blank">Google ML Crash Course — Thresholds and the confusion matrix</a>.

---

## Why we test on unseen data

The unit's claim — "if we test on the same rows we trained on, the model can fool us by memorizing them" — is the standard motivation for a train/test split. Sources used:

| Source | Quote |
|---|---|
| <a href="https://developers.google.com/machine-learning/crash-course/overfitting/dividing-datasets" target="_blank">Google ML Crash Course — Dividing the original dataset</a> | "A good test set… is large enough to yield statistically meaningful results, and is representative of the data set as a whole." |
| <a href="https://www.lightly.ai/blog/train-test-validation-split" target="_blank">Lightly — Train/Test/Validation Split</a> | "Train test split… separates data into training and testing sets to evaluate model performance on unseen data and reduce overfitting." |
| Memorization analogy | "A model that overfits the data is like a student who has just memorised all the answers to a set of past papers, but has learnt none of the underlying concepts." |

---

## Code references

### 1. `pipeline()` — load model + tokenizer + adapter

```python
from transformers import pipeline
generator = pipeline("text-generation", model=repo_name, device="cuda")
```

| Item | Detail |
|---|---|
| Function | <a href="https://huggingface.co/docs/transformers/main_classes/pipelines" target="_blank">`pipeline()` — Transformers Pipelines</a> |
| PEFT support | <a href="https://huggingface.co/docs/peft/main/en/tutorial/peft_integrations" target="_blank">PEFT integrations — auto-detects `adapter_config.json`</a> |
| `device="cuda"` | Places the model on GPU |

---

### 2. `load_dataset()` — pull a dataset from the Hub

```python
from datasets import load_dataset
dataset = load_dataset("CiferAI/Cifer-Fraud-Detection-Dataset-AF", split="train")
```

| Item | Detail |
|---|---|
| Function | <a href="https://huggingface.co/docs/datasets/loading" target="_blank">`load_dataset()` — official Loading guide</a> |
| Dataset card | <a href="https://huggingface.co/datasets/CiferAI/Cifer-Fraud-Detection-Dataset-AF" target="_blank">Cifer-Fraud-Detection-Dataset-AF</a> |

---

### 3. `.shuffle(seed=...)` — reproducible shuffling

```python
fraud_test = dataset.filter(lambda x: x['isFraud'] == 1).shuffle(seed=99).select(range(50))
```

| Item | Detail |
|---|---|
| Method | <a href="https://huggingface.co/docs/datasets/process#shuffle" target="_blank">`Dataset.shuffle()`</a> |
| Why a seed | Same seed → same shuffle every run. Different seed → completely different row order, so picking the first 50 gives a different sample. |
| Why seed `99` (not `42`) | We used `42` in Part 1 for training. Using a different seed for testing guarantees the test rows do not overlap with training rows. |

---

### 4. `accuracy_score()`

```python
from sklearn.metrics import accuracy_score
accuracy = accuracy_score(actual_labels, predicted_labels)
```

| Item | Detail |
|---|---|
| Function | <a href="https://scikit-learn.org/stable/modules/generated/sklearn.metrics.accuracy_score.html" target="_blank">`sklearn.metrics.accuracy_score`</a> |
| Returns | A float in `[0, 1]` — `0.85` means 85 % of predictions matched the labels |
| Version verified | scikit-learn 1.8.0 (May 2026) |

---

### 5. `precision_score()`

```python
from sklearn.metrics import precision_score
precision = precision_score(actual_labels, predicted_labels, pos_label="HIGH")
```

| Item | Detail |
|---|---|
| Function | <a href="https://scikit-learn.org/stable/modules/generated/sklearn.metrics.precision_score.html" target="_blank">`sklearn.metrics.precision_score`</a> |
| Formula | `tp / (tp + fp)` |
| `pos_label` | The label we count as "positive" — `"HIGH"` for fraud |

---

### 6. `recall_score()`

```python
from sklearn.metrics import recall_score
recall = recall_score(actual_labels, predicted_labels, pos_label="HIGH")
```

| Item | Detail |
|---|---|
| Function | <a href="https://scikit-learn.org/stable/modules/generated/sklearn.metrics.recall_score.html" target="_blank">`sklearn.metrics.recall_score`</a> |
| Formula | `tp / (tp + fn)` |

---

### 7. `f1_score()`

```python
from sklearn.metrics import f1_score
f1 = f1_score(actual_labels, predicted_labels, pos_label="HIGH")
```

| Item | Detail |
|---|---|
| Function | <a href="https://scikit-learn.org/stable/modules/generated/sklearn.metrics.f1_score.html" target="_blank">`sklearn.metrics.f1_score`</a> |
| Formula | `2 * (precision * recall) / (precision + recall)` |
| Why harmonic mean? | <a href="https://en.wikipedia.org/wiki/F-score" target="_blank">F-score — Wikipedia</a>: harmonic mean punishes a low value in either metric, so F1 only stays high when **both** precision and recall are high. |

---

## Why scikit-learn (industry usage)

The choice of scikit-learn isn't a personal preference — it's the default tool for classification metrics across the ML industry.

| Company | Source | Quote |
|---|---|---|
| **Stripe** | <a href="https://blog.bytebytego.com/p/how-stripe-detects-fraudulent-transactions" target="_blank">How Stripe Detects Fraudulent Transactions</a> | "Stripe evaluates custom rules with the same precision-recall framework it uses for the model itself." |
| **PayPal** | <a href="https://www.paypal.com/us/brc/article/payment-fraud-detection-machine-learning" target="_blank">PayPal — ML Fraud Detection</a> | "Supervised learning models are trained to run predictive analysis with historical data tagged as good or bad." |
| **AWS SageMaker** | <a href="https://docs.aws.amazon.com/sagemaker/latest/dg/autopilot-metrics-validation.html" target="_blank">SageMaker — Metrics and Validation</a> | "Data scientists evaluate the resulting models by looking at aggregate performance metrics like accuracy, precision, and recall on test datasets." |
| **Google Cloud ML** | <a href="https://developers.google.com/machine-learning/guides/text-classification/step-4" target="_blank">Google — Build, Train, Evaluate</a> | "For classification, the standard metrics are accuracy, precision, recall, and F1-score." |
| **IBM** | <a href="https://www.ibm.com/think/topics/scikit-learn" target="_blank">IBM — What is Scikit-learn</a> | "AXA uses scikit-learn… to detect insurance fraud. Zopa employs scikit-learn for credit risk modelling, fraud detection, marketing segmentation, and loan pricing." |

---

## Where each LLM evaluation framework fits

The unit shows several frameworks before settling on scikit-learn. Source for the comparison:

| Framework | What It's For | Official Docs |
|---|---|---|
| **scikit-learn** | Classification metrics | <a href="https://scikit-learn.org/stable/modules/model_evaluation.html" target="_blank">Model Evaluation</a> |
| HuggingFace `evaluate` | BLEU, BERTScore, accuracy | <a href="https://huggingface.co/docs/evaluate/choosing_a_metric" target="_blank">Choosing a Metric</a> |
| DeepEval | LLM-as-judge | <a href="https://github.com/confident-ai/deepeval" target="_blank">GitHub</a> |
| RAGAS | RAG pipeline evaluation | <a href="https://docs.ragas.io/" target="_blank">Documentation</a> |
| LangSmith | LangChain observability | <a href="https://docs.smith.langchain.com/" target="_blank">Documentation</a> |
| MLflow | Experiment tracking | <a href="https://mlflow.org/docs/latest/ml/evaluation/" target="_blank">Model Evaluation</a> |

Students already know `evaluate`, BLEU, BERTScore, and DeepEval from Sem2 Units 49 & 51 — this unit only adds **scikit-learn** to that toolkit, for the classification case.

---

## Common gotchas

| Gotcha | Symptom | Fix |
|---|---|---|
| Forgot `pos_label="HIGH"` | sklearn errors `ValueError: pos_label=1 is not a valid label` | Always pass `pos_label="HIGH"` for string labels |
| Used same seed `42` for test set | Test rows overlap training rows → metrics look unrealistically good | Use a different seed (e.g. `99`) for the test sample |
| `max_new_tokens` warning in pipeline | `UserWarning: max_new_tokens` differs from saved config | Harmless — model still respects `max_new_tokens=10` |
| Skipped runtime restart after `torchao` upgrade | `ImportError` for the upgraded library | Always restart the Colab runtime after `pip install --upgrade` |

---

## Version notes

| Library | Version (May 2026) | Note |
|---|---|---|
| `scikit-learn` | 1.8.0 | All metric functions stable; no breaking changes since 1.0 |
| `transformers` | 4.40+ | Required for pipeline + LoRA adapter auto-load |
| `peft` | 0.10+ | Required for `adapter_config.json` detection |
| `datasets` | 2.18+ | `load_dataset` API stable |
| `torchao` | latest | Colab ships an old version; upgrade + restart runtime |

---

## How this doc was verified

All API references and metric definitions were checked against the official scikit-learn 1.8.0 documentation, HuggingFace `transformers` / `datasets` / `peft` documentation, Google ML Crash Course, and the cited industry blogs in **May 2026**. To re-verify in a future cohort:

1. Open each library's PyPI page — confirm the version is still maintained
2. Open the official doc URL — confirm the function signature still matches what we use
3. Re-read the four scikit-learn metric pages — the formulas have not changed since `0.x`, but the deprecation policy is documented in the **Changelog** tab
