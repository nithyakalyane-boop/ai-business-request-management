
from openai import OpenAI
from app.config import OPENAI_API_KEY, OPENAI_MODEL


# Initialize OpenAI client
client = OpenAI(api_key=OPENAI_API_KEY)


def test_connection():
    """Test the connection to OpenAI API."""

    response = client.responses.create(
        model=OPENAI_MODEL,
        input="Reply with exactly: OpenAI API connection successful.",
        max_output_tokens=30
    )

    return response.output_text


if __name__ == "__main__":
    print(test_connection())
