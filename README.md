# Autonomous Insurance Claims Processing Agent

## Project Overview

This project is a Django-based application that automates the initial processing of insurance claims using First Notice of Loss (FNOL) documents. It extracts claim information, validates mandatory fields, recommends a routing workflow, and generates JSON output.

---

## Features

- Upload FNOL documents (.txt and .pdf)
- Extract policy, incident, claimant, and asset information
- Detect missing mandatory fields
- Classify and route claims automatically
- Generate reasoning for routing decisions
- Display extracted information in a user-friendly interface
- Generate JSON output
- Simple API endpoint

---

## Technologies Used

- Python 3
- Django
- pdfplumber
- HTML
- CSS

---

## Project Structure

```
InsuranceClaimsAgent/
│
├── claims/
├── insurance/
├── templates/
├── static/
├── media/
├── sample_documents/
├── requirements.txt
├── README.md
└── manage.py
```

---

## Routing Rules

| Condition | Route |
|-----------|-------|
| Estimated Damage < ₹25,000 | Fast-track |
| Missing Mandatory Fields | Manual Review |
| Description contains fraud, staged, inconsistent | Investigation Flag |
| Claim Type = Injury | Specialist Queue |

---

## JSON Output

Example

```json
{
    "extractedFields": {},
    "missingFields": [],
    "recommendedRoute": "",
    "reasoning": ""
}
```

---

## Installation

1. Clone the repository

```
git clone <repository-url>
```

2. Create a virtual environment

```
python -m venv test
```

3. Activate it

Windows

```
test\Scripts\activate
```

4. Install dependencies

```
pip install -r requirements.txt
```

5. Run the server

```
python manage.py runserver
```

---

## API Endpoint

```
http://127.0.0.1:8000/api/
```

---

## Future Enhancements

- OCR support for scanned PDFs
- AI-based claim summarization
- Fraud detection using Machine Learning
- Email notifications
- Database integration for claim history

---

## Author

Keerthana J L