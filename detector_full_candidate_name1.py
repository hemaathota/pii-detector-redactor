import re
import json
import sys
import pandas as pd

# -------------------------------
# Regex patterns for PII detection
# -------------------------------
PII_PATTERNS = {
    "phone": re.compile(r"\b(?:\+91[- ]?)?[6-9]\d{9}\b"),
    "aadhar": re.compile(r"\b\d{4}[- ]?\d{4}[- ]?\d{4}\b"),
    "passport": re.compile(r"\b[A-PR-WYa-pr-wy][1-9]\d{6}\b"),
    "upi": re.compile(r"\b[\w.-]+@[\w]+\b"),
    "email": re.compile(r"\b[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}\b"),
}

# -------------------------------
# Redaction function
# -------------------------------
def redact_value(value: str) -> str:
    if not isinstance(value, str):
        return value

    for key, pattern in PII_PATTERNS.items():
        if pattern.search(value):
            if key == "phone":
                return re.sub(r"\d(?=\d{4})", "X", value)  # Mask all but last 4 digits
            elif key == "aadhar":
                return "XXXX-XXXX-" + value[-4:]
            elif key == "passport":
                return value[0] + "XXXXXX"
            elif key == "upi":
                return "[REDACTED_UPI]"
            elif key == "email":
                return "[REDACTED_EMAIL]"

    return value

# -------------------------------
# Check if record contains PII
# -------------------------------
def contains_pii(record: dict) -> bool:
    text = json.dumps(record)
    for _, pattern in PII_PATTERNS.items():
        if pattern.search(text):
            return True
    return False

# -------------------------------
# Main Program
# -------------------------------
def main(input_file, output_file):
    df = pd.read_csv(input_file)

    output_rows = []

    for _, row in df.iterrows():
        record_id = row["record_id"]
        try:
            data = json.loads(row["Data_json"].replace("'", "\""))
        except:
            # In case JSON is malformed
            data = {}

        # Redact values
        redacted_data = {k: redact_value(str(v)) for k, v in data.items()}

        # Check if record had PII
        is_pii = contains_pii(data)

        output_rows.append({
            "record_id": record_id,
            "redacted_data_json": json.dumps(redacted_data),
            "is_pii": is_pii
        })

    # Save to CSV
    out_df = pd.DataFrame(output_rows)
    out_df.to_csv(output_file, index=False)
    print(f"[+] Redacted file written to {output_file}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python detector_full_candidatename.py <input_csv>")
        sys.exit(1)

    input_csv = sys.argv[1]
    output_csv = "redacted_output_candidate_full_name.csv"
    main(input_csv, output_csv)
