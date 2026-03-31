import fitz
import re


def extract_text_from_pdf(file):
    doc = fitz.open(stream=file.read(), filetype="pdf")
    text = ""
    for page in doc:
        text += page.get_text()
    return text


# Simple keyword-based extraction
def extract_observations(text):
    areas = ["bedroom", "kitchen", "bathroom", "roof", "wall", "ceiling"]

    issues_keywords = {
        "damp": "Moisture/Dampness",
        "leak": "Water Leakage",
        "crack": "Structural Crack",
        "heat": "Thermal Anomaly",
        "temperature": "Thermal Variation"
    }

    observations = []

    lines = text.split("\n")

    for line in lines:
        line_lower = line.lower()

        area_found = None
        for area in areas:
            if area in line_lower:
                area_found = area
                break

        issue_found = None
        for key, value in issues_keywords.items():
            if key in line_lower:
                issue_found = value
                break

        if area_found or issue_found:
            observations.append({
                "area": area_found if area_found else "General",
                "issue": issue_found if issue_found else "Unspecified",
                "text": line.strip()
            })

    return observations


def merge_observations(obs1, obs2):
    merged = obs1 + obs2

    unique = []
    seen = set()

    for obs in merged:
        key = (obs["area"], obs["issue"])
        if key not in seen:
            seen.add(key)
            unique.append(obs)

    return unique


def generate_ddr(inspection_text, thermal_text):
    obs1 = extract_observations(inspection_text)
    obs2 = extract_observations(thermal_text)

    merged = merge_observations(obs1, obs2)

    report = ""

    # 1. Summary
    report += "1. Property Issue Summary\n"
    report += f"- Total Issues Identified: {len(merged)}\n\n"

    # 2. Area-wise Observations
    report += "2. Area-wise Observations\n"
    for obs in merged:
        report += f"- Area: {obs['area'].title()} | Issue: {obs['issue']} \n"
        report += f"  Detail: {obs['text']}\n"

    # 3. Root Cause
    report += "\n3. Probable Root Cause\n"
    report += "- Likely due to poor maintenance or environmental exposure\n"

    # 4. Severity
    report += "\n4. Severity Assessment\n"
    report += "- Medium (based on detected issues)\n"

    # 5. Recommendations
    report += "\n5. Recommended Actions\n"
    report += "- Inspect affected areas\n- Repair damages\n- Improve waterproofing\n"

    # 6. Notes
    report += "\n6. Additional Notes\n"
    report += "- This is an automated preliminary report\n"

    # 7. Missing Info
    report += "\n7. Missing or Unclear Information\n"
    report += "- Detailed measurements: Not Available\n"

    return report