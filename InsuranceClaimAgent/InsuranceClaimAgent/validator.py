mandatory = [
    "Policy Number",
    "Policyholder Name",
    "Date",
    "Time",
    "Location",
    "Description",
    "Claimant",
    "Asset Type",
    "Asset ID",
    "Estimated Damage",
    "Claim Type",
    "Attachments",
    "Initial Estimate"
]


def validate(fields):

    missing = []

    for item in mandatory:

        value = fields.get(item)

        if value == "" or value == 0:
            missing.append(item)

    return missing