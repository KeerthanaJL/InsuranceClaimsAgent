import re


def extract_fields(text):

    fields = {}

    patterns = {
        "Policy Number": r"Policy Number:\s*(.*)",
        "Policyholder Name": r"Policyholder Name:\s*(.*)",
        "Effective Dates": r"Effective Dates:\s*(.*)",
        "Incident Date": r"Incident Date:\s*(.*)",
        "Incident Time": r"Incident Time:\s*(.*)",
        "Location": r"Location:\s*(.*)",
        "Claimant": r"Claimant:\s*(.*)",
        "Third Parties": r"Third Parties:\s*(.*)",
        "Contact Details": r"Contact Details:\s*(.*)",
        "Asset Type": r"Asset Type:\s*(.*)",
        "Asset ID": r"Asset ID:\s*(.*)",
        "Estimated Damage": r"Estimated Damage:\s*(.*)",
        "Claim Type": r"Claim Type:\s*(.*)",
        "Attachments": r"Attachments:\s*(.*)",
        "Initial Estimate": r"Initial Estimate:\s*(.*)"
    }

    for key, pattern in patterns.items():

        match = re.search(pattern, text)

        if match:
            fields[key] = match.group(1).strip()
        else:
            fields[key] = ""

    # Extract Description separately
    description = re.search(
        r"Description:\s*(.*?)\n\s*Claimant:",
        text,
        re.DOTALL
    )

    if description:
        fields["Description"] = description.group(1).strip()
    else:
        fields["Description"] = ""

    return fields