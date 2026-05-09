# LoRA Fine-Tuning Example

End-to-end LoRA fine-tuning with Hugging Face PEFT + TRL. The conceptual guide is in [`../05-fine-tuning-with-lora.md`](../05-fine-tuning-with-lora.md). This folder is the runnable companion.

## What it does

Fine-tunes `Qwen2.5-0.5B-Instruct` on 20 examples of "answer questions in pirate-speak." After training, the model answers any prompt — even ones it never saw — in the new style. That's the whole point of fine-tuning: shifting behavior, not memorizing the dataset.

## Files

- **`train.py`** — loads the base model, attaches LoRA, fine-tunes on `dataset.jsonl`, saves the adapter.
- **`inference.py`** — loads the saved adapter on top of the base model and generates a reply.
- **`dataset.jsonl`** — 20 chat-templated training examples.
- **`requirements.txt`** — pinned dependencies.

## Run it

### Option A — Google Colab (recommended if you don't have a GPU)

1. Open [colab.research.google.com](https://colab.research.google.com), `File -> New notebook`, set `Runtime -> Change runtime type -> T4 GPU`.
2. Upload `train.py`, `inference.py`, `dataset.jsonl`, `requirements.txt` into the Colab files panel.
3. In the first cell:
   ```bash
   !pip install -q -r requirements.txt
   ```
4. Colab T4s don't support bf16. Open `train.py` and flip `bf16=True` -> `bf16=False`, `fp16=False` -> `fp16=True`. (A100/H100/RTX 3090+ keep bf16.)
5. Run training:
   ```bash
   !python train.py
   ```
6. Then inference:
   ```bash
   !python inference.py
   ```

### Option B — Local with a CUDA GPU

```bash
cd 05-llm-fundamentals/lora-example
pip install -r requirements.txt
python train.py
python inference.py
```

The 0.5B model + r=16 LoRA needs ~2 GB VRAM. To scale up to `Qwen2.5-3B-Instruct` change `MODEL_ID` in both files; budget ~10 GB VRAM, or enable QLoRA (see notes at the bottom of `train.py`).

## What success looks like

The base model answers "What is gravity?" in plain English. After fine-tuning, the same model answers in pirate-speak even though that exact question is in the dataset. The interesting test is asking it something **not** in `dataset.jsonl`:

```
What is the speed of light?
```
A successful run produces something like:
```
Yarr, light sails through the void at 299,792 kilometers per second...
```
If it sounds normal, train for more epochs or check that `dataset.jsonl` actually loaded.

## Things to try

1. Replace `dataset.jsonl` with your own style — recipes, formal legalese, your own writing. Same code works.
2. Increase `r` from 16 to 32. Compare outputs and adapter file size.
3. Set `lora_alpha=0`. Train. Generate. The adapter contributes nothing — outputs match the base model.
4. Add `gate_proj`, `up_proj`, `down_proj` to `target_modules`. More capacity, ~2x trainable params.
5. After training, add `model = model.merge_and_unload()` to `inference.py`. Confirm it still works — that's the production deployment shape.

## What gets saved

`./qwen_lora_final/` will contain:
- `adapter_config.json` (~1 KB) — the LoRA settings
- `adapter_model.safetensors` (~10 MB for 0.5B model with r=16) — the actual `A` and `B` weights
- tokenizer files

That's the **entire trained model** from your perspective. No 1 GB checkpoint. Ship this folder, attach to the public base at inference time.
