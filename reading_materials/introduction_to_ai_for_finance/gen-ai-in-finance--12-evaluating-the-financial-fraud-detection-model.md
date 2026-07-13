
# Evaluating the Financial Fraud Detection Model

In the previous two units, we built and fine-tuned a fraud detection model. We tested it on one or two transactions — it seemed to work. But can we trust those results?

---

## Part 1 and Part 2 — Recap

**Part 1 — Data Preparation**

| Step | What We Did | Output |
|---|---|---|
| Setup | Colab with T4 GPU | GPU runtime ready |
| Load | Downloaded Cifer dataset, took 1M rows | 1M transactions |
| Balance | Filtered fraud/non-fraud, sampled 500 each | 1,000 balanced rows |
| Convert | Wrapped each row in user → assistant messages | `train_dataset` (1,000 conversations) |

**Part 2 — Fine-Tuning**

| Step | What We Did |
|---|---|
| Load Model | Loaded Qwen 2.5-1.5B-Instruct with 4-bit quantization |
| Configure | Set up LoRA adapters with `LoraConfig` |
| Train | Ran `trainer.train()` with `SFTTrainer` |
| Upload | Pushed the trained adapter to HuggingFace Hub |
| Test | Ran two manual transactions — outputs looked correct |

---

## Small Samples Aren't Enough

We fine-tuned Qwen on fraud data and uploaded it to HuggingFace Hub. We tested it on one or two transactions — it worked. But can we trust those results?

**What We Did:**
- Tested 1–2 transactions manually
- Saw reasonable outputs (HIGH for fraud, LOW for legitimate)
- Assumed the model works correctly

**The Problem:**

| Approach | Risk |
|---|---|
| Testing only 1–2 examples | Model might fail on hundreds of other transaction patterns |
| Both examples looked correct | We might have accidentally picked "easy" cases |
| Stopped testing early | Model could miss 50% of actual frauds in real-world data |

---

## The Solution

Test the model on many transactions and measure how many predictions are correct.

```
Many Transactions → Model → Predictions → Compare against correct answers → Accuracy
```

---

## Choosing the Right Evaluation Method

Different model types produce different outputs — and the evaluation method must match.

| Task Type | Model Output | How to Measure |
|---|---|---|
| Chatbot / Q&A | Paragraphs of text | Compare word similarity or meaning |
| RAG System | Retrieved + generated answer | Check answer accuracy and source relevance |
| **Fraud Detector** | **Single label: HIGH or LOW** | **Count correct predictions** |

### Understanding Classification

Our fraud detector:

- Outputs one of two labels (HIGH or LOW)
- We know the correct answer for each transaction
- We can directly compare: "Did the model predict HIGH when fraud was actually present?"

This is called **classification** — predicting categories rather than generating text.

---

## Understanding Classification Outcomes

Every prediction falls into one of four categories:

| Model Prediction | Reality | Result Type | What It Means |
|---|---|---|---|
| HIGH | Fraud | True Positive (TP) | Correctly caught fraud |
| HIGH | Not fraud | False Positive (FP) | False alarm — flagged a safe transaction |
| LOW | Not fraud | True Negative (TN) | Correctly approved safe transaction |
| LOW | Fraud | False Negative (FN) | Missed fraud |

### Key Definitions

- **True** = Model got it right
- **False** = Model got it wrong
- **Positive** = Model predicted HIGH risk
- **Negative** = Model predicted LOW risk

---

## Classification Metrics

Consider we tested our fraud detection model on 100 transactions:

- 50 actual frauds
- 50 legitimate transactions

Model's predictions:
- Flagged 45 as HIGH risk
- Approved 55 as LOW risk

### Breaking Down the Results

| Prediction | Reality | Count | Classification Term |
|---|---|---|---|
| HIGH | Fraud | 40 | True Positive (TP) |
| HIGH | Safe | 5 | False Positive (FP) |
| LOW | Safe | 45 | True Negative (TN) |
| LOW | Fraud | 10 | False Negative (FN) |

With these four counts in hand, we can calculate metrics that tell us how well our model actually performs.

We've used precision, recall, and F1 before for text comparison. Here, they work the same way but use these four counts (TP, FP, TN, FN) instead. Same metrics, simpler math.

---

## The Four Key Metrics

### Accuracy

What percentage of all predictions were correct?

**Formula:** `(TP + TN) / (TP + TN + FP + FN)`

**Example:**
- Correctly identified: 40 frauds + 45 safe = 85 correct
- Total: 100 transactions
- Accuracy = **85%**

<MultiLineNote>In imbalanced datasets, a model could achieve high accuracy while missing most frauds. A model that always predicts LOW would score 50% accuracy — technically passing, but useless for catching fraud.</MultiLineNote>

### Precision

When we raise an alarm, how often is it real fraud?

**Formula:** `TP / (TP + FP)`

**Example:**
- Flagged 45 as HIGH risk
- 40 were actual fraud, 5 were false alarms
- Precision = 40/45 = **89%**

**Why it matters:** Low precision = wasted investigator time checking false alarms.

### Recall

Out of all real frauds, how many did we catch?

**Formula:** `TP / (TP + FN)`

**Example:**
- 50 total frauds existed
- Caught 40, missed 10
- Recall = 40/50 = **80%**

**Why it matters:** Low recall means genuine fraud cases go undetected, leading to financial losses.

### F1 Score

What is the balance between precision and recall?

**Formula:** `2 × (Precision × Recall) / (Precision + Recall)`

**Example:**
- Precision = 89%, Recall = 80%
- F1 Score = 2 × (0.89 × 0.80) / (0.89 + 0.80) = **84%**

**Why it matters:** In fraud detection, accuracy alone isn't enough. F1 gives one number that balances both catching frauds and avoiding false alarms.

---

## What We'll Build

Now we know:

- Our fraud detector is a classification task (outputs HIGH or LOW)
- We need classification metrics (accuracy, precision, recall, F1)
- We'll compare the base model vs the fine-tuned model to see if training helped

**Goal:** Run both models on 100 transactions and measure their performance.

```
                    100 Transactions
                         │
          ┌──────────────┴──────────────┐
          ▼                             ▼
   Fine-Tuned Model               Base Model
   100 Predictions               100 Predictions
   TP / TN / FP / FN             TP / TN / FP / FN
   Accuracy/Precision/           Accuracy/Precision/
   Recall/F1                     Recall/F1
```

Better metrics on the fine-tuned model = training helped.

---

## Steps to Build

1. Setting Up the Environment
2. Loading Models (Fine-Tuned and Base)
3. Loading and Preparing Test Data
4. Running Predictions on Both Models
5. Calculating and Interpreting Metrics

---

## Step 1: Setting Up the Environment

Open Google Colab. Go to **Runtime → Change runtime type → T4 GPU**.

Upgrade `torchao` to avoid errors when loading PEFT adapters:

```python
!pip install -q --upgrade torchao
```

---

## Step 2: Loading Models (Fine-Tuned and Base)

We need two models:

- **Fine-tuned model** — our trained fraud detector
- **Base model** — original Qwen (no fraud training)

**Why both?** To compare and confirm that fine-tuning actually improved performance.

### Loading the Fine-Tuned Model

```python
!pip install -q transformers peft
```

```python
from transformers import pipeline

repo_name = "YOUR_USERNAME/fraud-detector"  # Replace with your repo

finetuned_model = pipeline("text-generation", model=repo_name, device="cuda")
print("Fine-tuned model loaded!")
```

Loads your trained model from HuggingFace Hub onto the GPU.

### Loading the Base Model

```python
base_model = pipeline(
    "text-generation",
    model="Qwen/Qwen2.5-1.5B-Instruct",
    device="cuda"
)
print("Base model loaded!")
```

Loads the original Qwen model — untrained for fraud detection.

---

## Step 3: Loading and Preparing Test Data

### Why Unseen Data?

Think of a student preparing for an exam:

| Scenario | What It Proves |
|---|---|
| Same questions they practised | Just memorized answers |
| Fresh, unseen questions | Actually understood the topic |

Same idea for our model: we need to test on transactions it has never seen during training.

**What we need:**

- **Same source** — Cifer dataset (so format matches training data)
- **Different rows** — transactions the model hasn't seen before
- **How?** Use a different seed (`99` instead of `42`) to pick different rows

### Understanding the Seed

| Seed | Result |
|---|---|
| `seed=42` | Always picks the same 1,000 rows (used in training) |
| `seed=99` | Picks completely different 100 rows (for testing) |

Seed = recipe for shuffling. The Cifer dataset has 21 million transactions, so there is plenty of fresh data available.

<MultiLineNote>You can use any number as a seed (1, 100, 999, etc.) — what matters is using different seeds for training vs testing to ensure different data samples.</MultiLineNote>

### Install and Load the Dataset

```python
!pip install -q datasets
```

```python
from datasets import load_dataset

dataset = load_dataset("CiferAI/Cifer-Fraud-Detection-Dataset-AF", split="train")
print(f"Dataset size: {len(dataset):,} transactions")
```

### Creating the Balanced Test Sample

We use a 50-50 mix (50 fraud + 50 legitimate) so metrics aren't biased toward either class.

```python
from datasets import concatenate_datasets

# Get 50 fraud transactions
fraud_test = dataset.filter(lambda x: x['isFraud'] == 1)
fraud_test = fraud_test.shuffle(seed=99).select(range(50))

# Get 50 legitimate transactions
non_fraud_test = dataset.filter(lambda x: x['isFraud'] == 0)
non_fraud_test = non_fraud_test.shuffle(seed=99).select(range(50))
```

| Line | What It Does |
|---|---|
| `dataset.filter(...)` | Filters transactions by fraud status |
| `.shuffle(seed=99)` | Randomly reorders (differently from training) |
| `.select(range(50))` | Picks first 50 from the shuffled list |

```python
# Combine and shuffle
test_data = concatenate_datasets([fraud_test, non_fraud_test])
test_data = test_data.shuffle(seed=99)

print(f"Test set: {len(test_data)} transactions")
```

- `concatenate_datasets([...])` — combines fraud and legitimate lists
- `.shuffle(seed=99)` — final shuffle so fraud/legitimate are mixed throughout

### Format Prompts

Each transaction needs to match the format used during training. The model was trained on this exact format — a different format would confuse it.

```python
def create_prompt(row):
    prompt = f"""Analyze this transaction for fraud risk:
- Type: {row['type']}
- Amount: ${row['amount']:,.2f}
- Sender Balance Before: ${row['oldbalanceOrg']:,.2f}
- Sender Balance After: ${row['newbalanceOrig']:,.2f}
- Recipient Balance Before: ${row['oldbalanceDest']:,.2f}
- Recipient Balance After: ${row['newbalanceDest']:,.2f}"""
    return prompt
```

### Get Correct Labels

Create a list of what the correct answer should be for each transaction.

```python
actual_labels = []

for row in test_data:
    if row['isFraud'] == 1:
        actual_labels.append("HIGH")
    else:
        actual_labels.append("LOW")

print(f"Prepared {len(actual_labels)} labels")
```

Creates a list of 100 correct answers to compare against model predictions.

---

## Step 4: Running Predictions on Both Models

### Extract Prediction Function

The model outputs text. We search for `"HIGH"` or `"LOW"` in the response.

```python
def get_prediction(model, prompt):
    messages = [{"role": "user", "content": prompt}]
    output = model(messages, max_new_tokens=10, return_full_text=False)[0]
    response = output["generated_text"].upper()
    if "HIGH" in response:
        return "HIGH"
    elif "LOW" in response:
        return "LOW"
    else:
        return "LOW"  # Default if unclear
```

| Line | What It Does |
|---|---|
| `messages = [{"role": "user", ...}]` | Formats input as conversation |
| `model(messages, max_new_tokens=10, ...)` | Generates model response (max 10 tokens) |
| `output["generated_text"].upper()` | Extracts text and converts to uppercase |
| `if "HIGH" in response:` | Checks if response contains HIGH |
| `return "LOW"` (else) | Default to LOW if response is unclear |

<MultiLineNote>You may see warnings about `max_new_tokens` and `max_length`. These are harmless.</MultiLineNote>

### Running Both Models

```python
finetuned_predictions = []
base_predictions = []

for i in range(len(test_data)):
    row = test_data[i]
    prompt = create_prompt(row)

    finetuned_predictions.append(get_prediction(finetuned_model, prompt))
    base_predictions.append(get_prediction(base_model, prompt))

    if (i + 1) % 10 == 0:
        print(f"Processed {i + 1}/{len(test_data)}...")

print("Done!")
```

| Line | What It Does |
|---|---|
| `for i in range(len(test_data)):` | Loop through all 100 transactions |
| `prompt = create_prompt(row)` | Format transaction as prompt |
| `get_prediction(finetuned_model, prompt)` | Get fine-tuned model's prediction |
| `get_prediction(base_model, prompt)` | Get base model's prediction |
| `if (i + 1) % 10 == 0:` | Print progress every 10 transactions |

---

## Step 5: Calculating and Interpreting Metrics

We have predictions from both models. Now we compare them against correct labels.

### Evaluation Frameworks — What Fits?

You've seen several evaluation frameworks in earlier sessions. Here's how they fit our fraud detector:

| Framework | Built For | Why It Doesn't Fit |
|---|---|---|
| BLEU, BERTScore | Scoring text generation against reference sentences | Our output is a binary label, not a generated sentence |
| DeepEval | LLM-as-judge for open-ended, subjective outputs | HIGH/LOW labels need no LLM judge |
| RAGAS | Evaluating RAG pipelines (retrieval + generation quality) | No retrieval step in our pipeline |
| LangSmith | Production observability — tracing agent runs end-to-end | Monitoring platform, not an offline classification metrics library |

### scikit-learn

**scikit-learn** is the standard library for classification metrics — used by Stripe, PayPal, AWS SageMaker, and Google Cloud ML for production fraud and classification models.

```python
!pip install -q scikit-learn
```

### Syntax

```python
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

accuracy_score(y_true, y_pred)
precision_score(y_true, y_pred, pos_label="HIGH")
recall_score(y_true, y_pred, pos_label="HIGH")
f1_score(y_true, y_pred, pos_label="HIGH")
```

| Parameter | What It Does |
|---|---|
| `y_true` | List of correct answers (the truth) |
| `y_pred` | List of model predictions |
| `pos_label` | Which label counts as "positive" — `"HIGH"` since that's the fraud case we want to catch |

Each call returns a float between 0 and 1 — `0.85` means 85%. `accuracy_score` doesn't need `pos_label` because it just counts matches. The other three need to know which label is "positive" so they can compute TP, FP, and FN correctly.

### Calculating Fine-Tuned Model Metrics

```python
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

# Fine-tuned model
ft_accuracy  = accuracy_score(actual_labels, finetuned_predictions)
ft_precision = precision_score(actual_labels, finetuned_predictions, pos_label="HIGH")
ft_recall    = recall_score(actual_labels, finetuned_predictions, pos_label="HIGH")
ft_f1        = f1_score(actual_labels, finetuned_predictions, pos_label="HIGH")
```

### Calculating Base Model Metrics

```python
# Base model
base_accuracy  = accuracy_score(actual_labels, base_predictions)
base_precision = precision_score(actual_labels, base_predictions, pos_label="HIGH")
base_recall    = recall_score(actual_labels, base_predictions, pos_label="HIGH")
base_f1        = f1_score(actual_labels, base_predictions, pos_label="HIGH")
```

### Compare Results

```python
print("=" * 50)
print("MODEL COMPARISON")
print("=" * 50)
print(f"Metric       Base Model    Fine-tuned")
print("-" * 50)
print(f"Accuracy     {base_accuracy:.0%}            {ft_accuracy:.0%}")
print(f"Precision    {base_precision:.0%}            {ft_precision:.0%}")
print(f"Recall       {base_recall:.0%}            {ft_recall:.0%}")
print(f"F1 Score     {base_f1:.0%}            {ft_f1:.0%}")
print("=" * 50)
```

---

# References

- scikit-learn — Model Evaluation — <a href="https://scikit-learn.org/stable/modules/model_evaluation.html" target="_blank">scikit-learn.org/stable/modules/model_evaluation</a>
- DeepEval Docs — <a href="https://deepeval.com/" target="_blank">deepeval.com</a>
- RAGAS Docs — <a href="https://docs.ragas.io/" target="_blank">docs.ragas.io</a>
- BERTScore GitHub — <a href="https://github.com/Tiiiger/bert_score" target="_blank">github.com/Tiiiger/bert_score</a>
