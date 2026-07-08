def route_claim(fields, missing_fields):

    # Rule 1: Missing mandatory fields
    if missing_fields:
        return {
            "route": "Manual Review",
            "reason": "One or more mandatory fields are missing."
        }

    # Rule 2: Injury claims
    claim_type = fields.get("Claim Type", "").lower()

    if claim_type == "injury":
        return {
            "route": "Specialist Queue",
            "reason": "Claim type is Injury."
        }

    # Rule 3: Investigation
    description = fields.get("Description", "").lower()

    keywords = ["fraud", "staged", "inconsistent"]

    for word in keywords:
        if word in description:
            return {
                "route": "Investigation Flag",
                "reason": f"Description contains '{word}'."
            }

    # Rule 4: Fast-track
    try:
        damage = int(fields.get("Estimated Damage", "0"))

        if damage < 25000:
            return {
                "route": "Fast-track",
                "reason": "Estimated damage is less than ₹25,000."
            }

    except:
        pass

    # Default
    return {
        "route": "Standard Review",
        "reason": "No routing rule matched."
    }