import re
import torch
import unicodedata

from advanced_detector import tokenizer, model


# Text preprocessing
def normalize_text(text):

    text = unicodedata.normalize("NFKC", text)

    text = re.sub(r"[\u200b\ufeff]", "", text)

    text = re.sub(r"\s+", " ", text)

    return text.strip()


# Document analysis
def detect_ai_v4(text):

    text = normalize_text(text)

    word_count = len(text.split())

    if word_count < 30:

        return {
            "prediction": "Insufficient Text",
            "margin": None,
            "word_count": word_count,
            "chunks": 0,
            "details": []
        }

    tokens = tokenizer.encode(
        text,
        add_special_tokens=False,
        truncation=False
    )

    chunk_size = 450

    margins = []
    details = []
    weights = []

    for i in range(0, len(tokens), chunk_size):

        chunk = tokens[i:i + chunk_size]
        input_ids = [
            tokenizer.cls_token_id
        ] + chunk + [
            tokenizer.sep_token_id
        ]

        input_tensor = torch.tensor(
            [input_ids],
            dtype=torch.long
        )

        inputs = {
            "input_ids": input_tensor,
            "attention_mask": torch.ones_like(
                input_tensor
            )
        }

        with torch.inference_mode():

            output = model(**inputs)

            logits = output.logits.float()

        margin = (
            logits[0, 1] - logits[0, 0]
        ).item()

        margins.append(margin)
        weights.append(len(chunk))

        if margin > 0:
            category = "AI-leaning"

        elif margin < 0:
            category = "Human-leaning"

        else:
            category = "Uncertain"

        details.append({
            "section": len(details) + 1,
            "margin": round(margin, 4),
            "category": category
        })

    if not margins:
        raise ValueError("No readable tokens found.")

    average_margin = sum(
        m * w for m, w in zip(margins, weights)
    ) / sum(weights)

    if all(m > 0 for m in margins):

        prediction = "AI-leaning"

    elif all(m < 0 for m in margins):

        prediction = "Human-leaning"

    else:

        prediction = "Uncertain / Mixed Signals"

    return {
        "prediction": prediction,
        "margin": round(average_margin, 4),
        "word_count": word_count,
        "chunks": len(margins),
        "details": details
    }


# Sentence analysis
def analyze_sentences_v4(text):

    sentences = re.split(
        r"(?<=[.!?।])\s+",
        text.strip()
    )

    results = []

    for sentence in sentences:

        if not sentence.strip():
            continue

        result = detect_ai_v4(sentence)

        prediction = result["prediction"]

        if prediction == "AI-leaning":
            color = "#FECACA"

        elif prediction == "Human-leaning":
            color = "#BBF7D0"

        elif prediction == "Insufficient Text":
            color = "#E5E7EB"

        else:
            color = "#FEF08A"

        results.append({
            "sentence": sentence,
            "prediction": prediction,
            "margin": result["margin"],
            "color": color
        })

    return results


# Testing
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

    result = detect_ai_v4(sample)

    print("\n===== PLAGISCAN AI 4.0 =====")

    print("Prediction:", result["prediction"])

    print("Detection Margin:", result["margin"])

    print("Word Count:", result["word_count"])

    print("Sections:", result["chunks"])

    print("===== TEST COMPLETED =====")