.# PlainSpeak 🇵🇰

**PlainSpeak** is an AI assistant fine-tuned to explain Pakistani utility bills, bank SMS alerts, and official government/regulatory notices in **simple, everyday Urdu**, complete with automated **scam detection**.

It translates complex English, Urdu, or Roman Urdu messages into a structured 5-point Urdu summary so anyone can immediately understand what a message means, what action to take, and whether it is legitimate or fraudulent.

---

## Key Features

Every PlainSpeak explanation follows a strict **5-point Urdu output contract**:

1. **🔎 یہ کیا ہے (What it is):** Plain-language summary of the bill, transaction, or notice.
2. **💰 رقم (Amount):** Exact payable amount, late fee, or confirmation that no payment is required.
3. **📅 آخری تاریخ (Deadline):** Due date or urgency window.
4. **✅ کیا کرنا ہے (What to do):** Clear, actionable next steps (e.g., pay via JazzCash/EasyPaisa/1Bill, visit branch, or ignore/block).
5. **⚠️ دھوکہ چیک (Scam Check):** Automated fraud assessment flagging suspicious mobile numbers, fake disconnection threats, or OTP/CNIC phishing attempts.

---

## Project Structure

```text
.
├── app.py                              # Gradio web demo comparing Base vs. Fine-Tuned outputs
├── validate_dataset.py                 # Data QA script verifying schema & 5-point contract
├── Decoded .ipynb                      # Google Colab notebook for QLoRA fine-tuning with Unsloth
├── PlainSpeak_Implementation_Plan.pdf  # End-to-end implementation plan & architecture guide
├── plainspeak_dataset.jsonl            # Full dataset (1,000 samples)
├── plainspeak_dataset_1000.jsonl       # Full dataset copy audited by validate_dataset.py (1,000 samples)
├── plainspeak_train.jsonl              # Training split (850 samples / 85%)
├── plainspeak_val.jsonl                # Validation split (50 samples / 5%)
├── plainspeak_test.jsonl               # Test split (100 samples / 10%)
└── README.md
```

> **Note:** `*.jsonl` files and `Decoded .ipynb` are listed in `.gitignore` to avoid committing potentially sensitive dataset content to version control.

---

## Getting Started

### 1. Prerequisites

- Python 3.10+
- A virtual environment (e.g., `.venv`)

### 2. Install Dependencies

For running the Gradio demo and dataset validation locally:

```bash
python -m venv .venv
source .venv/bin/activate
pip install gradio
```

*(For fine-tuning, see `Decoded .ipynb`, which is designed for Google Colab on a T4 GPU using `unsloth`, `trl`, `peft`, `accelerate`, `bitsandbytes`, and `datasets`.)*

### 3. Run the Gradio Demo

```bash
python app.py
```

The Gradio app launches a local web UI featuring:
- Input box for English, Urdu, or Roman Urdu messages
- Mode toggle between **PlainSpeak Fine-Tuned** and **Base Qwen2.5-3B** (demonstrating typical base-model failure modes such as failing to detect scams)
- Built-in presets including LESCO Electricity Bill, WAPDA Disconnection Scam, BISP/Ehsaas Prize Scam, HBL ATM Debit Alert, and PTA DIRBS Notice

> **Demo Mode Note:** `app.py` currently uses simulated/preset responses for UI testing and live presentation. To run live inference, load the fine-tuned LoRA adapter weights and call `model.generate()` inside `explain_message()`.

### 4. Validate the Dataset

Run the QA audit script to verify JSONL schema integrity, 5-point contract compliance, scam/authentic distribution, and word-count statistics:

```bash
python validate_dataset.py
```

---

## Dataset Format

All `.jsonl` files use the standard chat `messages` format (`system`, `user`, `assistant`):

```json
{
  "messages": [
    {
      "role": "system",
      "content": "آپ PlainSpeak ہیں۔ آپ بلز، بینک پیغامات اور سرکاری نوٹس کو سادہ اور عام فہم اردو میں سمجھاتے ہیں۔ ہر جواب میں لازمی بتائیں: یہ کیا ہے، رقم، آخری تاریخ، کیا کرنا ہے، اور دھوکہ چیک۔"
    },
    {
      "role": "user",
      "content": "Apka PESCO bijli ka bill Consumer #50-95139-5675638 Rs. 15,100 ha..."
    },
    {
      "role": "assistant",
      "content": "🔎 یہ کیا ہے: ...\n💰 رقم: ...\n📅 آخری تاریخ: ...\n✅ کیا کرنا ہے: ...\n✅ دھوکہ چیک: ..."
    }
  ]
}
```

- **Total samples:** 1,000 (`plainspeak_dataset_1000.jsonl`)
- **Splits:** 850 train / 50 validation / 100 test

---

## Fine-Tuning Overview

The training pipeline in `Decoded .ipynb` (and outlined in `PlainSpeak_Implementation_Plan.pdf`) uses:

- **Framework:** [Unsloth](https://github.com/unslothai/unsloth) + Hugging Face `trl` (`SFTTrainer`)
- **Method:** 4-bit QLoRA (`load_in_4bit=True`, `r=16`, `lora_alpha=16`) with `train_on_responses_only` so loss is computed only on the assistant's Urdu explanations
- **Base Model:** `unsloth/Qwen3.5-4B` in `Decoded .ipynb` (`unsloth/Qwen2.5-3B-Instruct` in the implementation plan)
- **Hardware:** Designed to run on a free Google Colab T4 GPU

---

## Disclaimer

PlainSpeak is an educational/assistive tool that explains messages in plain Urdu. It does **not** replace official utility, banking, or government channels—always verify critical notices directly through official helplines or apps.
