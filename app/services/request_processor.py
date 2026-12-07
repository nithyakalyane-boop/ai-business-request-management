
import json

from app.services.classification import (
    classify_request,
    determine_priority
)

from app.services.summarization import summarize_request


def process_request(request_text: str) -> dict:
    """
    Process a business request using AI classification,
    rule-based priority validation, and summarization.
    """

    # Step 1: Validate input
    if not isinstance(request_text, str) or not request_text.strip():
        raise ValueError("Request text cannot be empty.")

    # Step 2: Classify the request using OpenAI
    classification = classify_request(request_text)

    if not isinstance(classification, dict):
        raise ValueError("Classification must return a dictionary.")

    # Step 3: Validate AI-generated priority using Python rules
    ai_priority = classification.get("priority", "Low")

    classification["priority"] = determine_priority(
        request_text,
        ai_priority
    )

    # Step 4: Generate request summary
    summary = summarize_request(request_text)

    # Step 5: Combine all results
    result = {
        "original_request": request_text,
        "summary": summary,
        "classification": classification
    }

    return result


if __name__ == "__main__":

    sample_request = (
        "My laptop is not working and I cannot access "
        "important company files. I have an urgent client "
        "presentation tomorrow. Please resolve this issue."
    )

    result = process_request(sample_request)

    print("\nComplete AI Request Processing Result:")
    print(json.dumps(result, indent=4))
