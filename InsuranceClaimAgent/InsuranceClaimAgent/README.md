# Autonomous Insurance Claims Processing Agent

## Project Overview

The Autonomous Insurance Claims Processing Agent is a lightweight Python application developed to automate the initial processing of First Notice of Loss (FNOL) documents. The application extracts important claim details from PDF or TXT files, validates mandatory information, classifies the claim based on predefined business rules, and generates the result in JSON format.

This project was developed as part of the Dhee Coding Lab placement assessment.

---

## Features

* Upload FNOL documents in **PDF** or **TXT** format.
* Extract key claim information automatically.
* Validate mandatory fields.
* Detect missing information.
* Apply routing rules to classify the claim.
* Generate a structured JSON response.
* Simple and interactive Streamlit user interface.

---

## Fields Extracted

### Policy Information

* Policy Number
* Policyholder Name
* Effective Dates

### Incident Information

* Date
* Time
* Location
* Description

### Involved Parties

* Claimant
* Third Parties
* Contact Details

### Asset Details

* Asset Type
* Asset ID
* Estimated Damage

### Other Information

* Claim Type
* Attachments
* Initial Estimate

---

## Routing Rules

The application routes claims according to the following rules:

* **Fast-track**

  * Estimated Damage is less than ₹25,000.

* **Manual Review**

  * One or more mandatory fields are missing.

* **Investigation Flag**

  * The description contains keywords such as **fraud**, **inconsistent**, or **staged**.

* **Specialist Queue**

  * Claim Type is **Injury**.

* **Standard Processing**

  * Applied when none of the above conditions are met.

---

## Technologies Used

* Python
* Streamlit
* pdfplumber
* Regular Expressions (re)
* JSON

---

## Project Structure

```text
InsuranceClaimAgent/
│
├── app.py
├── extractor.py
├── validator.py
├── router.py
├── requirements.txt
├── README.md
├── sample_docs/
│   ├── claim1.pdf
│   ├── claim2.pdf
│   └── claim3.pdf
└── result.json
```

---

## Installation

1. Clone the repository.

```bash
git clone <repository-url>
```

2. Move into the project folder.

```bash
cd InsuranceClaimAgent
```

3. Install the required packages.

```bash
pip install -r requirements.txt
```

---

## Run the Application

Start the Streamlit application:

```bash
streamlit run app.py
```

The application will open automatically in your web browser.

---

## How to Use

1. Launch the Streamlit application.
2. Upload an FNOL document in PDF or TXT format.
3. The application extracts the required fields.
4. Missing mandatory fields are identified.
5. The routing logic is applied.
6. The extracted data, routing decision, reasoning, and JSON output are displayed.

---

## Sample Output

```json
{
  "extractedFields": {
    "Policy Number": "POL123456",
    "Policyholder Name": "John Smith",
    "Estimated Damage": 18000
  },
  "missingFields": [],
  "recommendedRoute": "Fast-track",
  "reasoning": "Estimated damage is below ₹25,000."
}
```

---

## Future Enhancements

* AI-powered extraction for unstructured FNOL documents.
* OCR support for scanned PDF files.
* Database integration for claim storage.
* User authentication.
* Dashboard for claim history and analytics.

---

## Author

**DeepaShree**

Python Full Stack Developer Intern

Dhee Coding Lab

