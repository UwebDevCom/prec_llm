"""
Fine-tune a small instruct model with LoRA using Hugging Face PEFT + TRL.

This is the practical, real-world pattern — the same code shape works for
3B, 7B, 70B models. The only thing you change is the model_id and the GPU.

Run:
    pip install -r requirements.txt
    python train.py

Hardware:
    - Default model is Qwen2.5-0.5B-Instruct (~1 GB in bf16). Trains on a
      free Colab T4 in minutes.
    - For Qwen2.5-3B-Instruct, you want 16 GB+ VRAM (RTX 3090/4090, A100,
      or T4 with 4-bit QLoRA — see notes at bottom of file).
    - LoRA needs CUDA. Pure CPU training of a 0.5B model technically works
      but takes hours, not minutes — use Colab if you don't have a GPU.
"""

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer
from peft import LoraConfig, get_peft_model
from trl import SFTTrainer, SFTConfig
from datasets import load_dataset

# ---------------------------------------------------------------------------
# 1. Load the base model and tokenizer
# ---------------------------------------------------------------------------
# Pick a model that fits your GPU. Smaller = faster iteration while learning.
MODEL_ID = "Qwen/Qwen2.5-0.5B-Instruct"   # swap to "Qwen/Qwen2.5-3B-Instruct" on a real GPU

model = AutoModelForCausalLM.from_pretrained(
    MODEL_ID,
    torch_dtype=torch.bfloat16,   # bf16 halves memory; needs Ampere+ GPU. Use float16 on T4.
    device_map="auto",            # let HF place layers on whatever device(s) you have
)
tokenizer = AutoTokenizer.from_pretrained(MODEL_ID)
tokenizer.pad_token = tokenizer.eos_token   # most causal LMs lack a dedicated pad token

# ---------------------------------------------------------------------------
# 2. Configure LoRA
# ---------------------------------------------------------------------------
# These four knobs are 90% of LoRA tuning. Re-read 05-fine-tuning-with-lora.md
# for the math intuition behind each one.
peft_config = LoraConfig(
    r=16,                        # rank — adapter capacity. 8 / 16 / 32 are typical.
    lora_alpha=32,               # scaling. Rule of thumb: alpha = 2 * r.
    target_modules=[             # which projections to wrap with adapters
        "q_proj", "k_proj", "v_proj", "o_proj",   # attention (the canonical targets)
        # "gate_proj", "up_proj", "down_proj",     # MLP — uncomment for harder tasks
    ],
    lora_dropout=0.05,           # regularization; helps with small datasets
    bias="none",                 # don't train bias vectors
    task_type="CAUSAL_LM",       # tells PEFT which model head to expect
)

# Wrap. From this point on, only the LoRA matrices have requires_grad=True.
model = get_peft_model(model, peft_config)
model.print_trainable_parameters()
# Expected output something like:
#   trainable params: 4,399,104 || all params: 498,431,872 || trainable%: 0.88

# ---------------------------------------------------------------------------
# 3. Load the dataset
# ---------------------------------------------------------------------------
# dataset.jsonl has one record per line: {"text": "<formatted prompt+response>"}
# The "text" field is already chat-templated so SFTTrainer can train on it directly.
dataset = load_dataset("json", data_files="dataset.jsonl", split="train")
print(f"loaded {len(dataset)} training examples")

# ---------------------------------------------------------------------------
# 4. Training configuration
# ---------------------------------------------------------------------------
training_args = SFTConfig(
    output_dir="./qwen_lora_output",
    per_device_train_batch_size=2,
    gradient_accumulation_steps=4,    # effective batch size = 2 * 4 = 8
    learning_rate=2e-4,               # 10-100x higher than full fine-tuning — LoRA needs it
    num_train_epochs=3,               # tiny dataset -> a few epochs is fine
    logging_steps=5,
    save_strategy="epoch",
    bf16=True,                        # bf16 on Ampere+ GPUs (3090/4090/A100/H100)
    fp16=False,                       # set fp16=True, bf16=False if you're on a T4
    max_length=512,                   # was max_seq_length in older TRL versions
    dataset_text_field="text",
    report_to="none",                 # disable wandb/tensorboard for the tutorial
)

# ---------------------------------------------------------------------------
# 5. Train
# ---------------------------------------------------------------------------
trainer = SFTTrainer(
    model=model,                      # already wrapped with LoRA above
    train_dataset=dataset,
    args=training_args,
    # NOTE: in TRL 1.x you pass peft_config here *or* pre-wrap with get_peft_model,
    # not both. We pre-wrap so we can call print_trainable_parameters() up top.
)

trainer.train()

# ---------------------------------------------------------------------------
# 6. Save ONLY the adapter (a few MB), not the full base model
# ---------------------------------------------------------------------------
# This produces adapter_config.json + adapter_model.safetensors in the folder.
# Ship this folder; users combine it with the public base model at inference time.
ADAPTER_DIR = "./qwen_lora_final"
model.save_pretrained(ADAPTER_DIR)
tokenizer.save_pretrained(ADAPTER_DIR)
print(f"\nadapter saved to {ADAPTER_DIR}")
print("-> run `python inference.py` to test it")

# ---------------------------------------------------------------------------
# Memory-tight? Use QLoRA: load the base in 4-bit, train LoRA on top.
# ---------------------------------------------------------------------------
# Replace the AutoModelForCausalLM.from_pretrained call above with:
#
#   from transformers import BitsAndBytesConfig
#   bnb = BitsAndBytesConfig(
#       load_in_4bit=True,
#       bnb_4bit_compute_dtype=torch.bfloat16,
#       bnb_4bit_quant_type="nf4",
#       bnb_4bit_use_double_quant=True,
#   )
#   model = AutoModelForCausalLM.from_pretrained(
#       MODEL_ID, quantization_config=bnb, device_map="auto"
#   )
#
# This is how you fine-tune 7B-70B models on a single consumer GPU.
