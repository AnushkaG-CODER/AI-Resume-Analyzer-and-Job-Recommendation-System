
import re


def clean_resume_text(text):

    # Convert text into lowercase
    text = text.lower()

    # Remove unnecessary special characters
    # Preserve technical symbols such as +, #, . and -
    text = re.sub(r"[^a-z0-9+#./\-\s]", " ", text)

    # Remove extra spaces and new lines
    text = re.sub(r"\s+", " ", text)

    # Remove spaces from beginning and end
    text = text.strip()

    return text
