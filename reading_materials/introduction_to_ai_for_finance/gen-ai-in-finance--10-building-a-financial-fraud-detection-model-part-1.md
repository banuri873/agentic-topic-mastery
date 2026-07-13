
# Building a Financial Fraud Detection Model | Part 1

In the previous unit, we integrated LangSmith with our trading agent to trace and debug every decision it made.

In this unit, we apply fine-tuning to a real-world problem: building a **fraud detection model** that learns suspicious transaction patterns directly from bank data.

---

## Scenario: Bank Fraud Detection Team

You've probably received a message like this from your bank:

> _"Was this you? $4,500 charged at an electronics store. Reply YES or NO."_

That alert didn't come from a person reading every transaction. It came from a fraud-detection model running silently behind every swipe — flagging anything that doesn't look right.

Over this and the next session, we step into the team that builds and runs exactly that kind of model.

---

## The Daily Struggle

Every day, banks process millions of transactions. The bank's existing rule-checker — a list of hand-written `if-this-then-flag` rules — generates thousands of alerts, but the outcome is rarely clean:

- Most flagged transactions turn out to be **false alarms** (legitimate purchases wrongly flagged as fraud)
- Real fraud still slips through unnoticed
- Analysts waste hours reviewing transactions that were never suspicious
- Customers get interrupted at checkout for purchases they actually made

Sources: <a href="https://www.flagright.com/post/understanding-false-positives-in-transaction-monitoring" target="_blank">Flagright</a> · <a href="https://www.thestack.technology/transaction-monitoring-banking/" target="_blank">The Stack — 95% of bank alerts are false positives (McKinsey)</a>

This is the limit of rule-based systems and human-only review. These methods look at one transaction at a time and miss the bigger picture.

Industry research from IBM and Feedzai shows that real fraud signals hide in **subtle combinations** — transaction type, amount, balance changes, timing — and that this kind of pattern recognition lives across millions of historical transactions, not in any document or rule list a team could write down by hand.

Sources: <a href="https://www.ibm.com/think/topics/ai-fraud-detection-in-banking" target="_blank">IBM — AI Fraud Detection in Banking</a> · <a href="https://www.feedzai.com/blog/what-is-fraud-detection-for-machine-learning/" target="_blank">Feedzai — Fraud Detection for ML</a>

---

## What We're Building

A fraud detector that, given any single transaction:

1. Reads the transaction's details (type, amount, balance changes)
2. Outputs a structured risk verdict — **HIGH** or **LOW**

### Why This Helps the Bank

- One trained model replaces a long list of hand-written rules — no rules to maintain
- Adapts to new fraud patterns by retraining, not by rewriting if-statements
- Reasoning is human-readable, so analysts can audit each call

---

## How We'll Teach the Model Fraud Patterns

Three ways exist to teach an LLM something new:

| Approach | How it works | Why it doesn't fit here |
|---|---|---|
| **Prompt Engineering** | Paste examples in the prompt | The prompt would run out of room long before covering even a small slice of millions of fraud patterns |
| **RAG** | Look up documents when the model is asked a question | We don't have *documents* describing fraud — only *patterns* across 21M table rows. Patterns must be learned, not looked up |
| **Fine-Tuning** | Train the patterns directly into the model itself | Right fit ✓ |

### When to Use What? — Recap

| Need | Solution |
|---|---|
| Better formatting, tone, or style | Prompt Engineering |
| Access to documents | RAG |
| Consistent behavior, domain expertise, or learned patterns | Fine-Tuning |
| All of the above requirements | Combine all three |

### Fine-Tuning — Recap

Fine-tuning is the process of taking a pre-trained language model and further training it on a smaller, specialized dataset to adapt its behavior, style, or knowledge for specific tasks or domains.

It transforms a general-purpose model into a specialized expert using:

- Your data
- Your style
- Your rules
- Task-specific examples

### Solution: Fine-Tuning for Fraud Detection

We go with **task-specific fine-tuning** — start with a general-purpose LLM and train it on fraud examples until it learns to spot fraud on its own.

1. Start with a general-purpose LLM
2. Train on fraud examples (labeled transactions)
3. Task-specific fine-tuning process
4. Fraud-aware LLM (fine-tuned)
5. Detects fraud on its own

---

## The Process

```
Setup           → Load            → Balance              → Convert           → Ready
Colab + T4 GPU     21M → 1M rows     500 fraud + 500 legit   Chat format         1000 conversations
Step 1             Step 2             Step 3                  Step 4
```

### Prerequisites

- Google Colab with T4 GPU access (free tier works)

---

## The Dataset

To teach the model what fraud looks like, we need **labeled examples** — pairs of transactions and the risk decision for each.

### Where Do Datasets Come From?

Labeled data lives in many places:

- Kaggle datasets
- Public / government data portals
- Company's internal data warehouse
- **HuggingFace Hub**

We pick **HuggingFace** for this project — the dataset is cleaned, tracked by version, and downloadable in a single line of Python.

<a href="https://huggingface.co/datasets/CiferAI/Cifer-Fraud-Detection-Dataset-AF" target="_blank">HuggingFace: Cifer Fraud Detection Dataset</a>

Synthetic financial transactions based on the PaySim simulator — **21 million transactions** labeled as fraud or legitimate.

### Key Columns

| Column | Description | Example |
|---|---|---|
| `type` | Transaction type | TRANSFER, CASH_OUT |
| `amount` | Transaction value | 8500.00 |
| `oldbalanceOrg` | Sender balance before | 10000.00 |
| `newbalanceOrig` | Sender balance after | 1500.00 |
| `isFraud` | Label (0 = legitimate, 1 = fraud) | 1 |

---

## Steps to Build

1. Setting Up Colab
2. Loading and Balancing the Dataset
3. Converting to Conversational Format

**Data flow at a glance:**

```
21M rows (raw Cifer)
    │
    ▼  Step 2 — select 1M, split by label, sample 500 each
1000 rows (500 fraud + 500 legit, shuffled)
    │
    ▼  Step 3 — wrap each row in user/assistant messages
1000 conversations  →  train_dataset (ready for the trainer)
```

---

## Step 1: Setting Up Colab

Fine-tuning a model needs GPU memory — far more than the regular CPU runtime can offer. Google Colab gives us a free T4 GPU with **15 GB of GPU memory**, which fits our model. We pick the GPU runtime upfront — switching later restarts the notebook and loses any data loaded.

Open Google Colab. Go to **Runtime → Change runtime type → T4 GPU**.

<MultiLineNote>Free Colab provides a T4 GPU with 15 GB of memory — sufficient for our fine-tuning project. Ensure you have a Google account created.</MultiLineNote>

---

## Step 2: Loading and Balancing the Dataset

GPU runtime is set up. But the raw Cifer dataset itself isn't ready for training yet — it has two issues blocking us:

| # | Issue | Why It's a Problem |
|---|---|---|
| 1 | **Severely imbalanced** — 99% legitimate, ~1% fraud | Train on this as-is and the model just learns to always say "legitimate" — technically 99% accurate, useless for catching fraud |
| 2 | **Wrong shape** — plain table rows | The model expects chat conversations (`user` → `assistant` turns), not table rows. It won't learn properly from the raw format |

This step fixes **#1 (the imbalance)**. Step 3 fixes **#2 (the shape)**.

We get there in six moves: install the library → load the dataset → take a smaller portion → separate fraud from non-fraud → sample 500 from each → shuffle them together.

### Install the `datasets` Package

To work with HuggingFace datasets, we need the `datasets` library. It provides functions for downloading, filtering, and transforming datasets straight from HuggingFace Hub.

```python
!pip install -q datasets
```

### Load the Dataset

With the library installed, we can now download the dataset. The `load_dataset()` function pulls a dataset from HuggingFace Hub using its repo name and caches it locally.

**Syntax:**

```python
load_dataset(repo_name, split="train")
```

- `repo_name` — the dataset's repo on HuggingFace Hub
- `split` — which portion to load. Datasets often have `train`, `validation`, and `test` splits. We pick `train` because we're teaching the model on it.

```python
from datasets import load_dataset

dataset = load_dataset("CiferAI/Cifer-Fraud-Detection-Dataset-AF", split="train")
print(f"Total transactions: {len(dataset):,}")
```

### Taking a Subset

The full dataset returns 21M rows — this exceeds free Colab memory. We work with 1M rows.

The dataset's `.select()` method picks rows by index — pass it a range, get back a smaller dataset with just those rows.

```python
dataset = dataset.select(range(min(1_000_000, len(dataset))))
print(f"Working with: {len(dataset):,} transactions")
```

### Filter Fraud and Non-Fraud

We have 1M rows, but most are legitimate. To prevent the model from always predicting legitimate, we need equal fraud and non-fraud samples.

The `dataset.filter()` method works like Python's built-in `filter()`: pass a function that returns `True` or `False` for each row, and `.filter()` keeps only the rows where the function returns `True`.

The `lambda` keyword lets us write a small inline function without `def`:
- `lambda x: x['isFraud'] == 1` reads as: _"given a row x, return True if its isFraud value is 1"_

```python
fraud_data = dataset.filter(lambda x: x['isFraud'] == 1)
non_fraud_data = dataset.filter(lambda x: x['isFraud'] == 0)

print(f"Fraud transactions: {len(fraud_data):,}")
print(f"Non-fraud transactions: {len(non_fraud_data):,}")
```

**What's happening?**
- The first line keeps only rows where `isFraud == 1` (fraud)
- The second line keeps only rows where `isFraud == 0` (non-fraud)

### Sampling the Dataset

Sample 500 random rows per group: large enough to train, small enough for free Colab, random to avoid early-data bias.

| Method | What It Does |
|---|---|
| `.shuffle(seed=42)` | Randomize the row order. The seed ensures the same random pick every run |
| `.select(range(500))` | Take the first 500 rows (after shuffling, these are random) |

```python
fraud_sample = fraud_data.shuffle(seed=42).select(range(500))
non_fraud_sample = non_fraud_data.shuffle(seed=42).select(range(500))
```

### Combine and Shuffle

We combine the 500 fraud + 500 non-fraud rows, then shuffle. This prevents the model from learning **position patterns** instead of actual fraud patterns.

**Why shuffle?** Without shuffling, all fraud rows come first, then all non-fraud rows. The model could learn _"early rows = fraud"_ instead of real fraud patterns.

| Before (combined, not shuffled) | After (shuffled) |
|---|---|
| Rows 1–500: all fraud | Mixed fraud and non-fraud throughout |
| Rows 501–1000: all legitimate | Model learns actual fraud signals |

The `concatenate_datasets()` function joins multiple datasets together (rows of A, then rows of B). After joining, we call `.shuffle()` again to mix the rows.

```python
from datasets import concatenate_datasets

balanced_dataset = concatenate_datasets([fraud_sample, non_fraud_sample])
balanced_dataset = balanced_dataset.shuffle(seed=42)

print(f"Final training set: {len(balanced_dataset)} transactions")
```

**What's happening?**
- `concatenate_datasets([A, B])` — puts all rows of A first, then all rows of B
- `.shuffle(seed=42)` — randomly mixes all rows together; the seed ensures reproducibility

**Result:** A balanced, shuffled dataset with equal fraud and non-fraud examples — ready for the next step.

---

## Step 3: Converting to Conversational Format

The data is balanced, but still in table format. Our model needs **conversations**, not tables. We reshape each row into a user-assistant conversation structure.

### Why This Format?

The model is instruction-tuned — it was trained to respond to conversations. Training data must match this format: each transaction becomes a **user message** (input) + **assistant message** (fraud/legitimate label).

**Example: one row → one conversation**

| | Content |
|---|---|
| **Original row** | type=TRANSFER, amount=15200.00, isFraud=1 |
| **User message** | "Analyze this transaction for fraud risk: Type: TRANSFER, Amount: $15,200.00, ..." |
| **Assistant message** | "HIGH" |

The standard shape for an instruction-tuned model:

```python
{
    "messages": [
        { "role": "user",      "content": "Your input here" },
        { "role": "assistant", "content": "Expected output here" }
    ]
}
```

### Build the Converter Function

We write one function that takes a single transaction row and returns a `messages` dict:

- The **user message** — transaction details, formatted as a question
- The **assistant message** — `HIGH` for fraud, `LOW` for legitimate

```python
def create_conversation(example):
    txn_type = example['type']
    amount = example['amount']
    old_orig = example['oldbalanceOrg']
    new_orig = example['newbalanceOrig']
    old_dest = example['oldbalanceDest']
    new_dest = example['newbalanceDest']

    user_msg = f"""Analyze this transaction for fraud risk:
- Type: {txn_type}
- Amount: ${amount:,.2f}
- Sender Balance Before: ${old_orig:,.2f}
- Sender Balance After: ${new_orig:,.2f}
- Recipient Balance Before: ${old_dest:,.2f}
- Recipient Balance After: ${new_dest:,.2f}"""

    if example['isFraud'] == 1:
        asst_msg = "HIGH"
    else:
        asst_msg = "LOW"

    return {"messages": [
        {"role": "user",      "content": user_msg},
        {"role": "assistant", "content": asst_msg}
    ]}
```

**What this does:**
- Turns each table row into a question the model understands
- Provides the correct answer (`HIGH` or `LOW` risk) for the model to learn
- Produces data in the exact conversation format required for instruction-tuned models

### Apply the Function to All Rows

Our function works on one row at a time. To run it across all 1,000 rows, we use the dataset's `.map()` method — it applies the function to every row and adds the function's output as a new column.

```
balanced_dataset (1,000 rows, table format)
    │
    ▼  .map(create_conversation)
train_dataset (1,000 rows, + new "messages" column)
```

```python
train_dataset = balanced_dataset.map(create_conversation)
print(f"Created {len(train_dataset)} training conversations")
```

**What's happening under the hood:**

1. Dataset has 1,000 rows
2. `.map()` applies our function to each row
3. Function returns a dict with `"messages"`
4. `.map()` adds it as a new column for that row
5. Result: new dataset with 1,000 rows + `messages` column

### Verify the Format

```python
print(train_dataset[0]['messages'])
```

You should see a list containing two dictionaries — one with `role: user` and one with `role: assistant`.

---

# References

- Cifer Fraud Detection Dataset — <a href="https://huggingface.co/datasets/CiferAI/Cifer-Fraud-Detection-Dataset-AF" target="_blank">huggingface.co/datasets/CiferAI/Cifer-Fraud-Detection-Dataset-AF</a>
- IBM — AI Fraud Detection in Banking — <a href="https://www.ibm.com/think/topics/ai-fraud-detection-in-banking" target="_blank">ibm.com/think/topics/ai-fraud-detection-in-banking</a>
- Feedzai — Fraud Detection for Machine Learning — <a href="https://www.feedzai.com/blog/what-is-fraud-detection-for-machine-learning/" target="_blank">feedzai.com/blog</a>
- Flagright — False Positives in Transaction Monitoring — <a href="https://www.flagright.com/post/understanding-false-positives-in-transaction-monitoring" target="_blank">flagright.com/post</a>
- The Stack — Transaction Monitoring in Banking — <a href="https://www.thestack.technology/transaction-monitoring-banking/" target="_blank">thestack.technology</a>
