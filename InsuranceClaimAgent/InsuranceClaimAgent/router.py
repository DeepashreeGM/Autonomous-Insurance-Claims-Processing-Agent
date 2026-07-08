def route_claim(fields, missing):

    description = fields["Description"].lower()
    claim_type = fields["Claim Type"].lower()
    damage = fields["Estimated Damage"]

    if (
        "fraud" in description
        or "staged" in description
        or "inconsistent" in description
    ):
        return (
            "Investigation Flag",
            "Description indicates possible fraud."
        )

    if claim_type == "injury":
        return (
            "Specialist Queue",
            "Claim type is injury."
        )

    if len(missing) > 0:
        return (
            "Manual Review",
            "Mandatory fields are missing."
        )

    if damage < 25000:
        return (
            "Fast-track",
            "Estimated damage is below ₹25,000."
        )

    return (
        "Standard Processing",
        "Normal processing."
    )