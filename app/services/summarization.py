from app.services.llm_service import client, OPENAI_MODEL

def summarize_request(request_text:str) ->str:
    """
    Generate a concise summary of a business request.
    """
    
    prompt = f"""
    Summarize the following business request in 2-3 sentences.
    
    Keep the summary clear, concise, and professional.
    Preserve the important details and urgency.
    
    Business Request:
    {request_text}
    """
    
    response = client.responses.create(
        model = OPENAI_MODEL,
        input = prompt,
        max_output_tokens = 150
        
    )
    
    return response.output_text.strip()

if __name__ == "__main__":
    
    sample_request = (
        "My laptop is not working and I cannot access."
        "important company files. I have an urgent client."
        "presentation tomorrow and need this issue resolved."
    )

    summary = summarize_request(sample_request)

    print("\n AI Generated Summary:")
    print(summary)

   