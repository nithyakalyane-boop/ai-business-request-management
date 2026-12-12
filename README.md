
# AI-Powered Business Request Management System

An end-to-end Generative AI application that automates
business request analysis, summarization, classification,
priority assessment, department routing, and persistent
request storage using Large Language Models (LLMs).

## Project Overview

Organizations receive numerous business requests across
departments such as IT, Human Resources, Finance,
Data Analytics, and Automation.

Manually reviewing, categorizing, and prioritizing these
requests can be time-consuming and inconsistent.

This project demonstrates how Generative AI can streamline
business request management by combining LLM-powered
analysis, rule-based decision-making, REST APIs, and
persistent database storage.

## Business Objectives

- Reduce manual effort in business request processing.
- Generate concise summaries of employee requests.
- Automatically classify requests into relevant categories.
- Determine request priority based on business urgency.
- Identify appropriate departments and recommended actions.
- Maintain a centralized record of processed requests.
- Support consistent and efficient business workflows.

## Key Features

- **AI-Powered Summarization:** Generates concise summaries
  of incoming business requests.
- **Intelligent Classification:** Identifies relevant
  request categories using an LLM.
- **Hybrid Priority Assessment:** Combines LLM predictions
  with rule-based business logic.
- **Department Routing:** Identifies the appropriate
  department responsible for handling a request.
- **Action Recommendations:** Generates suggested
  next steps for request resolution.
- **Batch Processing:** Processes multiple requests
  in a single execution.
- **REST API Integration:** Provides endpoints for
  submitting and retrieving business requests.
- **Persistent Storage:** Stores processed requests
  in a SQLite database.
- **Automatic Database Initialization:** Creates the
  required database table during application startup.
- **Input Validation:** Validates incoming requests
  using Pydantic.
- **Error Handling:** Returns appropriate HTTP error
  responses for invalid or nonexistent requests.
- **Model Evaluation:** Measures classification and
  priority prediction accuracy against expected results.
- **Interactive API Documentation:** Provides Swagger UI
  for testing and demonstrating API functionality.

## System Architecture

```mermaid
flowchart TD
    A[Employee Business Request] --> B[FastAPI REST API]
    B --> C[Pydantic Input Validation]
    C --> D[Request Processing Engine]
    D --> E[OpenAI LLM Classification]
    D --> F[OpenAI LLM Summarization]
    E --> G[Rule-Based Priority Assessment]
    G --> H[Structured Request Result]
    F --> H
    H --> I[SQLite Database]
    I --> J[Structured JSON Response]
```

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.11 | Application development |
| OpenAI API | LLM integration |
| GPT-4o-mini | Request analysis and summarization |
| FastAPI | REST API development |
| Uvicorn | ASGI application server |
| Pydantic | Input and response validation |
| SQLite | Persistent database storage |
| Pandas | Exploratory data analysis |
| NumPy | Numerical and data analysis |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Jupyter Notebook | Data exploration |
| JSON | Structured data exchange |
| Git and GitHub | Version control |

## Project Structure

```text
ai-business-request-management/
|
|-- app/
|   |-- api/
|   |   |-- routes.py
|   |
|   |-- database/
|   |   |-- db.py
|   |   |-- models.py
|   |   |-- crud.py
|   |
|   |-- prompts/
|   |   |-- request_analysis.txt
|   |
|   |-- schemas/
|   |   |-- request_schema.py
|   |
|   |-- services/
|   |   |-- llm_service.py
|   |   |-- classification.py
|   |   |-- summarization.py
|   |   |-- request_processor.py
|   |   |-- batch_processor.py
|   |   |-- evaluation.py
|   |
|   |-- config.py
|   |-- main.py
|
|-- data/
|   |-- raw/
|   |   |-- business_requests.csv
|   |-- sample_requests.json
|   |-- processed_requests.json
|
|-- docs/
|   |-- architecture.md
|   |-- test_cases.md
|   |-- workflow.md
|
|-- frontend/
|   |-- dashboard.py
|
|-- notebooks/
|   |-- request_analysis.ipynb
|
|-- tests/
|   |-- test_api.py
|   |-- test_llm.py
|
|-- .env.example
|-- .gitignore
|-- README.md
|-- requirements.txt
|-- requirements-dev.txt
```

The local SQLite database is generated automatically
during application startup and is excluded from Git.

## Installation and Setup

### Prerequisites

- Python 3.11
- Git
- OpenAI API key
- OpenAI API billing or available credits

### 1. Clone the repository

```bash
git clone https://github.com/nithyakalyane-boop/ai-business-request-management.git

cd ai-business-request-management
```

### 2. Create a virtual environment

```bash
python3.11 -m venv venv
```

### 3. Activate the virtual environment

macOS/Linux:

```bash
source venv/bin/activate
```

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install application dependencies

```bash
python -m pip install -r requirements.txt
```

For notebook development and additional development tools:

```bash
python -m pip install -r requirements-dev.txt
```

### 5. Configure environment variables

Copy `.env.example` to `.env`.

macOS/Linux:

```bash
cp .env.example .env
```

Windows PowerShell:

```powershell
Copy-Item .env.example .env
```

Update the `.env` file with your own API key:

```ini
OPENAI_API_KEY=your_api_key_here
OPENAI_MODEL=gpt-4o-mini
```

Never commit your actual API key to GitHub.

## Running the Application

Start the FastAPI application:

```bash
python -m uvicorn app.main:app --reload
```

The SQLite database table is initialized automatically
when the application starts.

### Application URLs

- API: http://127.0.0.1:8000
- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## REST API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Application welcome message |
| GET | /health | Check application health |
| POST | /requests | Process and store a business request |
| GET | /requests | Retrieve stored business requests |
| GET | /requests/{request_id} | Retrieve a request by ID |

## Example API Request

Submit a business request using the POST endpoint:

```json
{
  "request_text": "My laptop is not working and I cannot access company files. I have a client presentation tomorrow."
}
```

### Illustrative API Response

```json
{
  "original_request": "My laptop is not working and I cannot access company files. I have a client presentation tomorrow.",
  "summary": "Employee requires urgent laptop support before a client presentation.",
  "classification": {
    "category": "IT",
    "priority": "High",
    "department": "IT Support",
    "expected_action": "Investigate and resolve the laptop issue."
  },
  "request_id": 4,
  "status": "Pending",
  "created_at": "2026-12-09 15:00:00"
}
```

The response is illustrative. Generated summaries,
recommended actions, request IDs, and timestamps
may vary during actual execution.

## Database Design

The application uses SQLite to maintain persistent
records of processed business requests.

### Business Requests Table

| Column | Description |
|---|---|
| request_id | Unique request identifier |
| original_request | Original employee request |
| summary | AI-generated summary |
| category | Predicted request category |
| priority | Assigned priority level |
| department | Recommended department |
| expected_action | Suggested resolution action |
| status | Current request status |
| created_at | Request creation timestamp |

The database layer supports:

- Creating business request records.
- Retrieving individual records by ID.
- Retrieving all stored requests.
- Automatic table initialization.
- Persistent storage across application restarts.

## Batch Processing

Process multiple sample business requests:

```bash
python -m app.services.batch_processor
```

Processed results are saved to:

```text
data/processed_requests.json
```

## Model Evaluation

Run the evaluation module:

```bash
python -m app.services.evaluation
```

### Evaluation Results

The system was evaluated using five sample business
requests with predefined expected categories and
priority levels.

| Metric | Initial Result | Final Result |
|---|---:|---:|
| Category Accuracy | 100% | 100% |
| Priority Accuracy | 60% | 100% |
| Requests Evaluated | 5 | 5 |

### Batch Processing Results

| Metric | Result |
|---|---:|
| Total Requests | 5 |
| Successfully Processed | 5 |
| Failed Requests | 0 |

Priority accuracy improved by 40 percentage points
after incorporating rule-based business logic into
the LLM-powered classification workflow.

These results are based on a small development
evaluation dataset. They do not establish production-level
accuracy or generalization to unseen business requests.

## Testing and Validation

The following scenarios were manually tested:

| Test Scenario | Expected Result | Status |
|---|---|---|
| Application health check | HTTP 200 | Passed |
| Valid request submission | HTTP 200 | Passed |
| Automatic database storage | Record saved | Passed |
| Retrieve all requests | HTTP 200 | Passed |
| Retrieve request by ID | HTTP 200 | Passed |
| Nonexistent request ID | HTTP 404 | Passed |
| Empty request submission | HTTP 422 | Passed |
| Database persistence after restart | Records retained | Passed |
| Database initialization on startup | Successful startup | Passed |
| Dependency compatibility | No broken requirements | Passed |
| Fresh database initialization | Database and table created | Passed |
| Clean-environment core installation | Dependencies installed | Passed |
| Clean-environment development installation | Dependencies installed | Passed |
| Python syntax verification | No syntax errors | Passed |
| Notebook dependency verification | All required imports successful | Passed |
Core and development dependencies were successfully installed
and verified in an isolated Python 3.11 environment on macOS.

Comprehensive automated testing and cross-platform
compatibility verification remain future improvements.

## Error Handling

The API provides structured error responses.

### Request Not Found

HTTP 404:

```json
{
  "detail": "Business request not found."
}
```

### Invalid Request

HTTP 422 is returned when required input validation
fails, including requests containing fewer than
five characters.

## Security and Configuration

- API credentials are managed through environment variables.
- The `.env` file is excluded from version control.
- SQLite database files are excluded from version control.
- Database queries use parameterized SQL statements.
- Incoming API requests are validated using Pydantic.
- Core and development dependencies are maintained separately.

This project is intended for demonstration and development.
Use synthetic or non-sensitive business requests when
testing the application.

Authentication, authorization, and production-level
security controls are not yet implemented.

## Engineering Highlights

- End-to-end LLM application development.
- Prompt engineering and structured AI outputs.
- Hybrid AI and rule-based decision-making.
- Modular Python service architecture.
- REST API development and integration.
- SQL database design and persistence.
- Input validation and API error handling.
- Batch processing and evaluation workflows.
- Dependency management and version control.

## Future Enhancements

- Develop an interactive frontend dashboard.
- Implement request status updates and management.
- Add authentication and role-based access control.
- Introduce duplicate request detection.
- Improve summary accuracy and department consistency.
- Expand the evaluation dataset.
- Implement comprehensive automated tests.
- Add business approval workflows.
- Explore Docker-based deployment.
- Implement application monitoring and logging.

## Project Status

Functional backend portfolio prototype.

The core AI processing engine, REST API, and SQLite
database integration have been implemented and manually
validated in the development environment.

Frontend development, expanded evaluation, automated
testing, and production deployment remain future work.

## Author

**Nithyakalyane Rengasamy**

Developed as an applied Generative AI and Python
engineering project demonstrating intelligent business
process automation and end-to-end AI application
development.

GitHub: https://github.com/nithyakalyane-boop
