
import re


def clean_resume_text(text):

    # Normalize different newline formats
    text = text.replace("\r\n", "\n").replace("\r", "\n")

    # Convert text into lowercase for consistent skill matching
    text = text.lower()

    # Preserve technical symbols such as +, #, . and -
    text = re.sub(r"[^a-z0-9+#./\-\s]", " ", text)

    # Remove extra spaces within each line without removing line breaks
    text = re.sub(r"[ \t]+", " ", text)

    # Remove spaces at the beginning and end of each line
    lines = [line.strip() for line in text.split("\n")]

    # Remove excessive blank lines
    text = "\n".join(line for line in lines if line)

    return text.strip()
