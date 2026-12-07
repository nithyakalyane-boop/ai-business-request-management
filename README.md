# AI-Powered Business Request Management System

An LLM-powered application that automates business request processing through intelligent summarization, request classification, priority assessment, and batch processing.

## Project Overview

Organizations receive business requests from different departments, including IT support, HR, data analysis, automation, and AI/ML solutions.

Manually reviewing and categorizing these requests can be time-consuming.

This project explores how Large Language Models (LLMs) can automate this process by analyzing incoming requests, generating concise summaries, assigning appropriate categories, and determining priority levels.

The goal is to improve request handling efficiency and support more consistent business workflows.

## Key Features

- **AI-Powered Summarization:** Converts lengthy business requests into concise summaries.
- **Automatic Request Classification:** Categorizes requests based on their content.
- **Priority Assessment:** Identifies High, Medium, and Low priority requests.
- **Batch Processing:** Processes multiple business requests in a single execution.
- **Model Evaluation:** Compares predicted categories and priorities against expected results.
- **Structured Outputs:** Organizes processed request information in JSON format.
- **LLM Integration:** Uses the OpenAI API for AI-powered request analysis.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| OpenAI API | LLM-powered request analysis |
| Pandas | Data processing and evaluation |
| FastAPI | API development |
| JSON | Structured request data |
| Git & GitHub | Version control |

## Project Structure

```text
ai-business-request-management/
│
├── app/
│   ├── api/
│   ├── database/
│   ├── schemas/
│   └── services/
│
├── data/
├── docs/
├── frontend/
├── notebooks/
├── tests/
│
├── .env.example
├── .gitignore
├── README.md
└── requirements.txt
```

## Initial Model Evaluation

The application was evaluated using a sample of five business requests.

| Evaluation Metric | Initial Result |
|---|---:|
| Category Accuracy | 100% |
| Priority Accuracy | 80% |
| Requests Evaluated | 5 |

*Note: These are preliminary results from a small test dataset and do not represent production-level model performance.*

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/nithyakalyane-boop/ai-business-request-management.git

cd ai-business-request-management
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment

For macOS/Linux:

```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file using `.env.example` as a template.

Add your own OpenAI API key:

```text
OPENAI_API_KEY=your_api_key_here
OPENAI_MODEL=gpt-4o-mini
```

Never commit your actual API key to GitHub.

## Running the Application

Run the batch processing module:

```bash
python -m app.services.batch_processor
```

Run the model evaluation module:

```bash
python -m app.services.evaluation
```

## Future Enhancements

- Complete and validate REST API integration.
- Develop an interactive frontend for request submission.
- Integrate automated business approval workflows.
- Add comprehensive unit and integration tests.
- Expand the evaluation dataset and improve classification accuracy.
- Explore deployment and production monitoring.

## Project Status

Under active development.

## Author

Developed as an applied Generative AI and Python project to explore LLM-powered business process automation.

**GitHub:** https://github.com/nithyakalyane-boop