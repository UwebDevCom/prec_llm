"""
Run inference with the LoRA adapter you trained in train.py.

Two ways to use the adapter:
  1. Lazy attach (this script):    PeftModel.from_pretrained(base, adapter)
     - Fast to swap between adapters, slight per-call overhead.
  2. Merge and unload:              model = model.merge_and_unload()
     - Folds the adapter back into the base weights. Zero runtime overhead,
       but you lose the ability to switch adapters without reloading the base.
"""

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer
from peft import PeftModel

BASE_MODEL_ID = "Qwen/Qwen2.5-0.5B-Instruct"   # must match what you used in train.py
ADAPTER_PATH  = "./qwen_lora_final"

# ---------------------------------------------------------------------------
# 1. Load base model + tokenizer
# ---------------------------------------------------------------------------
tokenizer = AutoTokenizer.from_pretrained(BASE_MODEL_ID)
base_model = AutoModelForCausalLM.from_pretrained(
    BASE_MODEL_ID,
    torch_dtype=torch.bfloat16,
    device_map="auto",
)

# ---------------------------------------------------------------------------
# 2. Attach the LoRA adapter on top of the frozen base
# ---------------------------------------------------------------------------
model = PeftModel.from_pretrained(base_model, ADAPTER_PATH)
model.eval()

# Optional: collapse adapter into base weights for fastest inference.
# model = model.merge_and_unload()

# ---------------------------------------------------------------------------
# 3. Generate
# ---------------------------------------------------------------------------
# Use the chat template so the model gets the same format it was trained on.
messages = [
    {"role": "user", "content": "What is the secret to good sourdough?"},
]
prompt = tokenizer.apply_chat_template(messages, tokenize=False, add_generation_prompt=True)

inputs = tokenizer(prompt, return_tensors="pt").to(model.device)

with torch.no_grad():
    outputs = model.generate(
        **inputs,
        max_new_tokens=200,
        do_sample=True,
        temperature=0.7,
        top_p=0.9,
        pad_token_id=tokenizer.eos_token_id,
    )

# Strip the prompt from the output so we only print the model's reply
generated = outputs[0][inputs["input_ids"].shape[1]:]
print(tokenizer.decode(generated, skip_special_tokens=True))
