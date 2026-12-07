
import json
from app.services.llm_service import client, OPENAI_MODEL


def classify_request(request_text: str) -> dict:
    """
    Classify a business request using OpenAI.
    """

    prompt = f"""
    Analyze the following business request carefully:

    {request_text}
    
    CLASSIFICATION RULES:
    1. CATEGORY:
    - IT: HArdware, Software, laptop, printer, network issues.
    -HR: Leave, attendence, employee records, payroll details, salary bank account changes.
    -Finance : Reimbursments, invoices, payments, budgets.
    -Operations: General business operations.
    -Other: Requests outside these categories.
    
    2.DEPARTMENT:
    -IT ->IT Support
    -HR -> Human Resources/ Payroll
    -Finance -> Finance
    -Operations -> Operations
    

    
    3. PRIORITY:

    - High:
    Critical system outage, security incident,
    safety issue, or explicit immediate deadline
    with significant business impact.

    - Medium:
    Payroll changes, salary-related updates,
    requests affecting ongoing business operations,
    and requests requiring timely attention.

    - Low:
    Routine leave requests, general information
    updates, and reimbursements without deadlines
    or immediate financial impact.

    IMPORTANT:
    - Payroll-related changes should normally be Medium.
    - Do not classify every administrative request as Low.
    - Do not assume urgency without evidence.
    - Consider business impact and potential consequences.

    Do not automatically assign High Priority just because the user requests assistance.

    Return valid JSON with these fields:
    {{
        "category": "IT/HR/Finance/Operations/Other",
        "priority": "High/Medium/Low",
        "department": "Responsible department",
        "expected_action": "Recommended next action"
    }}
    
    Ensure the category and department are consistent.
    """
    
    response = client.responses.create(
        model=OPENAI_MODEL,
        input=[
            {
                "role": "system",
                "content": "You are an expert business request classification assistant. Return only valid JSON."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        text={"format": {"type": "json_object"}},
        max_output_tokens=300
    )
   

    result = json.loads(response.output_text)
    
   
    if not isinstance(result,dict):
        raise ValueError("OpenAI returned JSON, but it is not a dictionary.")

    return result

    

def determine_priority(request_text, ai_priority="Low"):
    """
    Validate AI-generated priority using business rules.
    """

    text = request_text.lower()

    urgent_deadlines = [
        "tomorrow",
        "today",
        "immediately",
        "urgent",
        "as soon as possible",
        "client presentation",
        "customer deadline"
    ]

    critical_issues = [
        "cannot access company files",
        "cannot access files",
        "laptop is not working",
        "system is down",
        "application is down",
        "cannot access company systems"
    ]

    has_deadline = any(
        keyword in text for keyword in urgent_deadlines
    )

    has_critical_issue = any(
        issue in text for issue in critical_issues
    )

    if has_deadline and has_critical_issue:
        return "High"
    
    #Medium priority conditions
    
    medium_keywords = [
        "bank account details",
        "salary processing",
        "payroll",
        "printer is not working",
        "office printer",
        "employees cannot print",
        "important documents"
    ]
    
    has_medium_issue = any(
        keyword in text for keyword in medium_keywords
    )
    
    if has_medium_issue:
        return "Medium"

    #Retain AI Priority when No Rule MAtches
    valid_priorities = ["High", "Medium", "Low"]

    if ai_priority in valid_priorities:
        return ai_priority

    return "Medium"

        
    high_keywords = [
            "urgent",
            "immedietly",
            "critical",
            "security breach",
            "saftey issue",
            "system outage"
    ]
    medium_keywords = [
            "payroll",
            "salary",
            "bank account",
            "employees cannot",
            "business operations"
    ]
        
    if any(keyword in text for keyword in high_keywords):
        return "High"
        
    if any(keyword in text for keyword in medium_keywords):
        return "Medium"
        
    return "Low"


if __name__ == "__main__":

    sample_request = (
        "My laptop is not working and I cannot access "
        "important company files. Please resolve this urgently."
    )

    result = classify_request(sample_request)

    print("\nAI Classification Result:")
    print(json.dumps(result, indent=4))

