# Code References — Fine-Tuning a Fraud Detection Assistant

**Companion document for:** Part 1 (Unit 10) & Part 2 (Unit 11)
**Verified current as of:** May 2026

This document maps every code block in Parts 1 and 2 to its **official documentation source**, with notes on API freshness, deprecations, and gotchas.

---

## How to use this doc

Use this when:
- A student asks "where can I read more about X?"
- A code line doesn't behave as expected
- You suspect a library has changed behavior
- You're updating the unit for a future cohort and need to re-verify

Each entry: **code → what it does → official source → version note**.

---

## Part 1 — Data Preparation

### 1. Installing the `datasets` library

```python
!pip install -q datasets
```

| Item | Detail |
|---|---|
| Library | <a href="https://huggingface.co/docs/datasets/index" target="_blank">HuggingFace `datasets`</a> |
| PyPI | <a href="https://pypi.org/project/datasets/" target="_blank">pypi.org/project/datasets</a> |
| Verified API | Stable; no breaking changes since v2.x |

---

### 2. Loading a dataset

```python
from datasets import load_dataset
dataset = load_dataset("CiferAI/Cifer-Fraud-Detection-Dataset-AF", split="train")
```

| Item | Detail |
|---|---|
| Function | <a href="https://huggingface.co/docs/datasets/loading" target="_blank">`load_dataset()` — official Loading guide</a> |
| `split` parameter | <a href="https://huggingface.co/docs/datasets/loading#slice-splits" target="_blank">Splits documentation</a> |
| Dataset card | <a href="https://huggingface.co/datasets/CiferAI/Cifer-Fraud-Detection-Dataset-AF" target="_blank">Cifer-Fraud-Detection-Dataset-AF</a> |
| Underlying paper | <a href="https://www.msc-les.org/proceedings/emss/2016/EMSS2016_249.pdf" target="_blank">PaySim — Lopez-Rojas, 2016</a> |

---

### 3. Selecting rows by index

```python
dataset.select(range(min(1_000_000, len(dataset))))
```

| Item | Detail |
|---|---|
| Method | <a href="https://huggingface.co/docs/datasets/process#select-and-filter" target="_blank">`Dataset.select()` — official Process docs</a> |
| Returns | New `Dataset` (not in-place) |

---

### 4. Filtering with a lambda

```python
fraud_data = dataset.filter(lambda x: x['isFraud'] == 1)
```

| Item | Detail |
|---|---|
| Method | <a href="https://huggingface.co/docs/datasets/process#select-and-filter" target="_blank">`Dataset.filter()`</a> |
| Standard pattern | Official example: `ds.filter(lambda x: x["label"] == 1)` |
| Common pitfall | `filter()` is slow on huge datasets — pair with `select()` first to limit row count, as we do |

---

### 5. Shuffling and sampling

```python
fraud_sample = fraud_data.shuffle(seed=42).select(range(500))
```

| Item | Detail |
|---|---|
| Method | <a href="https://huggingface.co/docs/datasets/process#shuffle" target="_blank">`Dataset.shuffle()`</a> |
| `seed` | Reproducibility — same seed yields the same shuffle every run |

---

### 6. Concatenating datasets

```python
from datasets import concatenate_datasets
balanced_dataset = concatenate_datasets([fraud_sample, non_fraud_sample])
```

| Item | Detail |
|---|---|
| Function | <a href="https://huggingface.co/docs/datasets/process#concatenate" target="_blank">`concatenate_datasets()`</a> |
| Constraint | Datasets must share the same column types |

---

### 7. Mapping a function over rows

```python
train_dataset = balanced_dataset.map(create_conversation)
```

| Item | Detail |
|---|---|
| Method | <a href="https://huggingface.co/docs/datasets/process#map" target="_blank">`Dataset.map()`</a> |
| Behavior | Applies the function to every row; returned dict keys become new columns |
| Performance tip | Add `num_proc=4` for parallel processing on multi-core CPUs |

---

## Part 2 — Training, Upload, Test

### 8. Installing the training stack

```python
!pip install -q transformers bitsandbytes accelerate peft trl
```

| Library | Purpose | Official docs |
|---|---|---|
| `transformers` | Model + tokenizer loading | <a href="https://huggingface.co/docs/transformers" target="_blank">huggingface.co/docs/transformers</a> |
| `bitsandbytes` | 4-bit / 8-bit quantization | <a href="https://huggingface.co/docs/bitsandbytes" target="_blank">huggingface.co/docs/bitsandbytes</a> |
| `accelerate` | Device placement (`device_map="auto"`) | <a href="https://huggingface.co/docs/accelerate" target="_blank">huggingface.co/docs/accelerate</a> |
| `peft` | LoRA / QLoRA adapters | <a href="https://huggingface.co/docs/peft" target="_blank">huggingface.co/docs/peft</a> |
| `trl` | `SFTTrainer`, `SFTConfig` | <a href="https://huggingface.co/docs/trl" target="_blank">huggingface.co/docs/trl</a> |

---

### 9. 4-bit quantization config

```python
bnb_config = BitsAndBytesConfig(
    load_in_4bit=True,
    bnb_4bit_quant_type="nf4",
    bnb_4bit_compute_dtype=torch.bfloat16
)
```

| Item | Detail |
|---|---|
| Class | <a href="https://huggingface.co/docs/transformers/main_classes/quantization#transformers.BitsAndBytesConfig" target="_blank">`BitsAndBytesConfig` — official reference</a> |
| NF4 origin | <a href="https://arxiv.org/abs/2305.14314" target="_blank">QLoRA paper (Dettmers et al., 2023, arXiv:2305.14314)</a> — section 4 introduces NF4 |
| Companion blog | <a href="https://huggingface.co/blog/4bit-transformers-bitsandbytes" target="_blank">HF blog — 4-bit transformers with bitsandbytes</a> |
| Why bfloat16 compute | Wider exponent range than float16 → fewer overflow/underflow errors during training |

---

### 10. Loading the base model

```python
model = AutoModelForCausalLM.from_pretrained(
    model_id,
    quantization_config=bnb_config,
    device_map="auto"
)
```

| Item | Detail |
|---|---|
| Class | <a href="https://huggingface.co/docs/transformers/model_doc/auto#transformers.AutoModelForCausalLM" target="_blank">`AutoModelForCausalLM`</a> |
| `device_map="auto"` | <a href="https://huggingface.co/docs/accelerate/usage_guides/big_modeling#designing-a-device-map" target="_blank">Accelerate — designing a device map</a> |
| Model card | <a href="https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct" target="_blank">Qwen/Qwen2.5-1.5B-Instruct</a> |

---

### 11. LoRA configuration

```python
lora_config = LoraConfig(
    r=16,
    lora_alpha=32,
    target_modules=["q_proj", "v_proj", "k_proj", "o_proj"],
    lora_dropout=0.05,
    bias="none",
    task_type="CAUSAL_LM"
)
```

| Item | Detail |
|---|---|
| Class | <a href="https://huggingface.co/docs/peft/package_reference/lora#peft.LoraConfig" target="_blank">`LoraConfig` — official PEFT reference</a> |
| Original paper | <a href="https://arxiv.org/abs/2106.09685" target="_blank">LoRA paper (Hu et al., 2021, arXiv:2106.09685)</a> |
| `target_modules` for Qwen | Attention-only `["q_proj","k_proj","v_proj","o_proj"]` is a recommended pattern; PEFT defaults to `["q_proj","v_proj"]` if omitted |
| Hyperparameter guide | <a href="https://docs.unsloth.ai/get-started/fine-tuning-llms-guide/lora-hyperparameters-guide" target="_blank">Unsloth — LoRA hyperparameters guide</a> |

---

### 12. Training arguments

```python
training_args = SFTConfig(
    output_dir="./fraud-detector",
    num_train_epochs=3,
    per_device_train_batch_size=4,
    gradient_accumulation_steps=2,
    learning_rate=2e-4,
    logging_steps=10,
    save_strategy="epoch",
    max_length=512
)
```

| Item | Detail |
|---|---|
| Class | <a href="https://huggingface.co/docs/trl/sft_trainer#trl.SFTConfig" target="_blank">`SFTConfig` — official TRL reference</a> |
| Source code | <a href="https://github.com/huggingface/trl/blob/main/trl/trainer/sft_config.py" target="_blank">trl/trainer/sft_config.py</a> |
| **Version note** | `max_length` replaced `max_seq_length` in `trl 0.16+`. Old code using `max_seq_length` will trigger a `FutureWarning` and stops working in `trl 1.0`. |

---

### 13. Creating the trainer

```python
trainer = SFTTrainer(
    model=model,
    train_dataset=train_dataset,
    peft_config=lora_config,
    processing_class=tokenizer,
    args=training_args
)
```

| Item | Detail |
|---|---|
| Class | <a href="https://huggingface.co/docs/trl/sft_trainer" target="_blank">`SFTTrainer` — official TRL guide</a> |
| Source | <a href="https://github.com/huggingface/trl/blob/main/trl/trainer/sft_trainer.py" target="_blank">trl/trainer/sft_trainer.py</a> |
| **Version note** | `processing_class` replaced the old `tokenizer=` argument in `trl 0.16+`. Both worked transitionally; `tokenizer=` is removed in newer versions. |
| PEFT integration | <a href="https://huggingface.co/docs/trl/peft_integration" target="_blank">TRL — PEFT integration</a> |

---

### 14. Running training

```python
trainer.train()
```

| Item | Detail |
|---|---|
| Method | <a href="https://huggingface.co/docs/transformers/main_classes/trainer#transformers.Trainer.train" target="_blank">`Trainer.train()` — base method</a> |
| Loss curve | Watch the printed loss every 10 steps; expected pattern: starts ~2.5–3.5, drops to ~0.5–1.0 by epoch 3 for our 1000-row dataset |

---

### 15. HuggingFace Hub authentication

```python
from huggingface_hub import notebook_login
notebook_login()
```

| Item | Detail |
|---|---|
| Function | <a href="https://huggingface.co/docs/huggingface_hub/package_reference/login#huggingface_hub.notebook_login" target="_blank">`notebook_login()` — official reference</a> |
| Token settings | <a href="https://huggingface.co/settings/tokens" target="_blank">huggingface.co/settings/tokens</a> — needs **Write** permission for `push_to_hub` |

---

### 16. Pushing to Hub

```python
trainer.push_to_hub(repo_name)
```

| Item | Detail |
|---|---|
| Method | <a href="https://huggingface.co/docs/transformers/main_classes/trainer#transformers.Trainer.push_to_hub" target="_blank">`Trainer.push_to_hub()` — official reference</a> |
| Artifact size | LoRA adapters typically ~10–100 MB (we ship only the adapter, not the 3 GB base model) |

---

### 17. Loading a fine-tuned model with pipeline

```python
from transformers import pipeline

generator = pipeline("text-generation", model=repo_name, device="cuda")
```

| Item | Detail |
|---|---|
| Function | <a href="https://huggingface.co/docs/transformers/main_classes/pipelines" target="_blank">`pipeline()` — Transformers Pipelines</a> |
| PEFT support | <a href="https://huggingface.co/docs/peft/main/en/tutorial/peft_integrations" target="_blank">Automatically detects adapters if repo has `adapter_config.json`</a> |
| What it does | Reads adapter config → downloads base model → applies adapter → sets up tokenizer — all in one call |
| `device="cuda"` | Places model on GPU |

---

### 18. Running inference with pipeline

```python
output = generator(messages, max_new_tokens=10, return_full_text=False)[0]
print(output["generated_text"])
```

| Item | Detail |
|---|---|
| Input format | List of message dicts: `[{"role": "user", "content": "..."}]` |
| `max_new_tokens` | Maximum tokens to generate (10 is enough for "HIGH" or "LOW" output) |
| `return_full_text=False` | Returns only the generated response, not the input prompt |
| Output | `output["generated_text"]` contains the model's response |

---

## Common gotchas (cohort feedback)

| Gotcha | Symptom | Fix |
|---|---|---|
| Used `tokenizer=` instead of `processing_class=` | `FutureWarning` or `TypeError` | Use `processing_class=tokenizer` (trl ≥ 0.16) |
| Used `max_seq_length=` instead of `max_length=` | Silent fallback or `TypeError` | Use `max_length=512` in `SFTConfig` |
| Forgot to restart runtime after install | `ImportError` for `bitsandbytes` or `peft` | Always restart Colab runtime after installing this stack |
| Pipeline fails to load adapter | Model loads without adapter | Ensure repo has `adapter_config.json` file |

---

## How this doc was verified

All API references were checked against the official HuggingFace `transformers`, `datasets`, `peft`, `trl`, and `huggingface_hub` documentation in **May 2026**. If you re-verify in a future cohort:

1. Open each library's PyPI page — confirm the version is still maintained
2. Open the official doc URL — confirm the function signature still matches the code we use
3. Check the library's **What's New / Changelog** page for any deprecations affecting our code
