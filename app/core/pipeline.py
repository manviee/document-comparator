from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
from config.config_loader import load_config

config = load_config()

print("✅ Loading FLAN-T5 model...")

# Load tokenizer and model
tokenizer = AutoTokenizer.from_pretrained(config["model"]["name"])
model = AutoModelForSeq2SeqLM.from_pretrained(config["model"]["name"])

print("✅ Model loaded successfully")


def generate_text(prompt: str):
    inputs = tokenizer(prompt, return_tensors="pt", truncation=True)

    outputs = model.generate(
        **inputs,
        max_length=config["model"]["max_length"]
    )

    return tokenizer.decode(outputs[0], skip_special_tokens=True)