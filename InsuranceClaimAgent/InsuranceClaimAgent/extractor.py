import pdfplumber
import re


def read_file(file):
    """
    Reads PDF or TXT file and returns extracted text.
    """

    text = ""

    if file.name.endswith(".pdf"):
        with pdfplumber.open(file) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
    else:
        text = file.read().decode("utf-8")

    return text


def search(field, text):
    """
    Finds the value for a given field.
    Example:
    Policy Number: POL12345
    """

    pattern = rf"^{re.escape(field)}\s*:\s*(.+)$"

    match = re.search(
        pattern,
        text,
        re.MULTILINE | re.IGNORECASE
    )

    if match:
        return match.group(1).strip()

    return ""


def extract_fields(text):

    fields = {}

    # Policy Information
    fields["Policy Number"] = search("Policy Number", text)
    fields["Policyholder Name"] = search("Policyholder Name", text)
    fields["Effective Dates"] = search("Effective Dates", text)

    # Incident Information
    fields["Date"] = search("Date", text)
    fields["Time"] = search("Time", text)
    fields["Location"] = search("Location", text)
    fields["Description"] = search("Description", text)

    # Involved Parties
    fields["Claimant"] = search("Claimant", text)
    fields["Third Parties"] = search("Third Parties", text)
    fields["Contact Details"] = search("Contact Details", text)

    # Asset Details
    fields["Asset Type"] = search("Asset Type", text)
    fields["Asset ID"] = search("Asset ID", text)

    damage = search("Estimated Damage", text)

    try:
        damage = int(re.sub(r"[^\d]", "", damage))
    except:
        damage = 0

    fields["Estimated Damage"] = damage

    # Other Information
    fields["Claim Type"] = search("Claim Type", text)
    fields["Attachments"] = search("Attachments", text)
    fields["Initial Estimate"] = search("Initial Estimate", text)

    return fields