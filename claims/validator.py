def validate_fields(fields):

    mandatory_fields = [

        "Policy Number",
        "Policyholder Name",
        "Effective Dates",
        "Incident Date",
        "Incident Time",
        "Location",
        "Description",
        "Claimant",
        "Third Parties",
        "Contact Details",
        "Asset Type",
        "Asset ID",
        "Estimated Damage",
        "Claim Type",
        "Attachments",
        "Initial Estimate"

    ]

    missing = []

    for field in mandatory_fields:

        if fields.get(field, "").strip() == "":
            missing.append(field)

    return missing