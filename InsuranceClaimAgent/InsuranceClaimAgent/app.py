import streamlit as st
import json

from extractor import read_file
from extractor import extract_fields

from validator import validate
from router import route_claim

st.set_page_config(page_title="Insurance Claim Agent")

st.title("🚗 Autonomous Insurance Claims Processing Agent")

file = st.file_uploader(
    "Upload FNOL PDF or TXT",
    type=["pdf", "txt"]
)

if file:

    text = read_file(file)

    fields = extract_fields(text)

    missing = validate(fields)

    route, reason = route_claim(fields, missing)

    result = {
        "extractedFields": fields,
        "missingFields": missing,
        "recommendedRoute": route,
        "reasoning": reason
    }

    st.subheader("Extracted Fields")
    st.json(fields)

    st.subheader("Missing Fields")
    st.write(missing)

    st.subheader("Recommended Route")
    st.success(route)

    st.subheader("Reasoning")
    st.write(reason)

    st.subheader("JSON Output")
    st.json(result)

    with open("result.json", "w") as f:
        json.dump(result, f, indent=4)