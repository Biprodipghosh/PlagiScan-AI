import torch
import unicodedata

from transformers import (
    AutoTokenizer,
    AutoModelForSequenceClassification
)


MODEL_NAME = "textsightai/textsight-detector-v23-custom"

print("Loading Advanced AI Detector...")

tokenizer = AutoTokenizer.from_pretrained(
    MODEL_NAME
)

model = AutoModelForSequenceClassification.from_pretrained(
    MODEL_NAME,
    use_safetensors=True
)

model.eval()


def advanced_detect(text):

    text = unicodedata.normalize("NFKC", text)
    text = " ".join(text.split())

    if not text:
        raise ValueError("Empty text")

    inputs = tokenizer(
        text,
        return_tensors="pt",
        truncation=True,
        max_length=512
    )

    with torch.inference_mode():

        logits = model(**inputs).logits.float()

    margin = (
        logits[0, 1] - logits[0, 0]
    ).item()

    return round(margin, 4)


if __name__ == "__main__":

    sample = """
    Artificial intelligence has emerged as one
    of the most transformative technologies
    of the modern era, revolutionizing industries
    and reshaping human interactions across the globe.

    The integration of advanced computational
    algorithms with large datasets has enabled
    organizations to improve operational efficiency
    and enhance decision-making processes.

    Furthermore, technological advancements
    continue to create unprecedented opportunities
    for innovation and sustainable development.
    """

    score = advanced_detect(sample)

    print("\n==========================")
    print("ADVANCED AI DETECTION")
    print("==========================")

    print("AI Detection Margin:", score)

    if score > 0:
        print("Model preference: AI")
    elif score < 0:
        print("Model preference: Human")
    else:
        print("Model preference: Uncertain")

    print("==========================")
    print("TEST COMPLETED")