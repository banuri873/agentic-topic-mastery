# =============================================================================
# Fine-Tuning a Fraud Detection Assistant — Full Code (Parts 1 & 2)
# Course: Generative AI in Finance | Units 10 & 11
# Run cell-by-cell in Google Colab with a T4 GPU runtime.
# =============================================================================


# -----------------------------------------------------------------------------
# PART 1 — Data Preparation (Unit 10)
# -----------------------------------------------------------------------------

# --- Step 1: Setting Up Colab ---
# In Colab UI: Runtime -> Change runtime type -> T4 GPU


# --- Step 2: Loading and Balancing the Dataset ---

# Install datasets library
!pip install -q datasets

# Load the dataset
from datasets import load_dataset

dataset = load_dataset("CiferAI/Cifer-Fraud-Detection-Dataset-AF", split="train")
print(f"Total transactions: {len(dataset):,}")

# Take a 1M-row subset
dataset = dataset.select(range(min(1_000_000, len(dataset))))
print(f"Working with: {len(dataset):,} transactions")

# Filter fraud and non-fraud rows
fraud_data = dataset.filter(lambda x: x['isFraud'] == 1)
non_fraud_data = dataset.filter(lambda x: x['isFraud'] == 0)

print(f"Fraud transactions: {len(fraud_data):,}")
print(f"Non-fraud transactions: {len(non_fraud_data):,}")

# Sample 500 from each group
fraud_sample = fraud_data.shuffle(seed=42).select(range(500))
non_fraud_sample = non_fraud_data.shuffle(seed=42).select(range(500))

print(f"Sampled: {len(fraud_sample)} fraud + {len(non_fraud_sample)} non-fraud")

# Combine and shuffle
from datasets import concatenate_datasets

balanced_dataset = concatenate_datasets([fraud_sample, non_fraud_sample])
balanced_dataset = balanced_dataset.shuffle(seed=42)

print(f"Final training set: {len(balanced_dataset)} transactions")


# --- Step 3: Converting to Conversational Format ---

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

# Apply the function to all rows
train_dataset = balanced_dataset.map(create_conversation)
print(f"Created {len(train_dataset)} training conversations")

# Verify the format
print(train_dataset[0]['messages'])


# -----------------------------------------------------------------------------
# PART 2 — Training, Upload, Test (Unit 11)
# -----------------------------------------------------------------------------

# --- Step 1: Loading the Model with Quantization ---

# Install training stack (RESTART RUNTIME after this cell, then re-run Part 1
# Step 2 + Step 3 cells to bring `train_dataset` back into memory)
!pip install -q transformers bitsandbytes accelerate

# Configure 4-bit quantization
from transformers import BitsAndBytesConfig
import torch

bnb_config = BitsAndBytesConfig(
    load_in_4bit=True,
    bnb_4bit_quant_type="nf4",
    bnb_4bit_compute_dtype=torch.bfloat16
)

# Load tokenizer + model
from transformers import AutoModelForCausalLM, AutoTokenizer

model_id = "Qwen/Qwen2.5-1.5B-Instruct"

tokenizer = AutoTokenizer.from_pretrained(model_id)
model = AutoModelForCausalLM.from_pretrained(
    model_id,
    quantization_config=bnb_config,
    device_map="auto"
)

print(f"Model loaded: {model_id}")


# --- Step 2: Configuring LoRA Adapters ---

# Install peft
!pip install -q peft

# Create LoRA configuration
from peft import LoraConfig

lora_config = LoraConfig(
    r=16,
    lora_alpha=32,
    target_modules=["q_proj", "v_proj", "k_proj", "o_proj"],
    lora_dropout=0.05,
    bias="none",
    task_type="CAUSAL_LM"
)


# --- Step 3: Training with SFTTrainer ---

# Install datasets and trl
!pip install -q datasets trl

# (If runtime was restarted, re-run Part 1 Step 2 + Step 3 cells now)

# Configure training arguments
from trl import SFTConfig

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

# Create the trainer
from trl import SFTTrainer

trainer = SFTTrainer(
    model=model,
    train_dataset=train_dataset,
    peft_config=lora_config,
    processing_class=tokenizer,
    args=training_args
)

# Run training (~10–15 minutes on T4)
trainer.train()


# --- Step 4: Uploading to HuggingFace Hub ---

# Log in to HuggingFace
from huggingface_hub import notebook_login
notebook_login()

# Push the trained adapter to Hub
repo_name = "YOUR_USERNAME/fraud-detector-qwen"  # Replace YOUR_USERNAME with your HuggingFace username

trainer.push_to_hub(repo_name)

print(f"Uploaded to: https://huggingface.co/{repo_name}")


# --- Step 5: Testing the Fine-Tuned Model ---

# Upgrade torchao (Colab ships with outdated version that causes PEFT errors)
!pip install -q --upgrade torchao
# Then: Runtime -> Restart runtime before continuing

# After restart, redefine repo_name and load with pipeline
from transformers import pipeline

repo_name = "YOUR_USERNAME/fraud-detector-qwen"  # Replace with your repo

generator = pipeline("text-generation", model=repo_name, device="cuda")

# Test on a suspicious transaction
question = """Analyze this transaction for fraud risk:
- Type: TRANSFER
- Amount: $85,000.00
- Sender Balance Before: $85,000.00
- Sender Balance After: $0.00
- Recipient Balance Before: $0.00
- Recipient Balance After: $0.00"""

output = generator([{"role": "user", "content": question}], max_new_tokens=150, return_full_text=False)[0]
print(output["generated_text"])

# Test on a normal transaction
question = """Analyze this transaction for fraud risk:
- Type: PAYMENT
- Amount: $150.00
- Sender Balance Before: $5,000.00
- Sender Balance After: $4,850.00
- Recipient Balance Before: $1,000.00
- Recipient Balance After: $1,150.00"""

output = generator([{"role": "user", "content": question}], max_new_tokens=150, return_full_text=False)[0]
print(output["generated_text"])
