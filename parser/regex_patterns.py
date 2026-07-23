"""
Regular Expression Patterns

All reusable regex patterns for resume parsing.
"""

EMAIL_PATTERN = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"

PHONE_PATTERN = (
    r"(?:\+?\d{1,3}[-.\s]?)?"
    r"(?:\(?\d{2,5}\)?[-.\s]?)?"
    r"\d{3,5}[-.\s]?\d{4,6}"
)