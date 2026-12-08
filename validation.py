"""Basic input checks; this demo accepts synthetic data only."""
def validate(text):
    if not isinstance(text, str) or not text.strip():
        return 'Please enter a message.'
    if len(text) > 300 or any(ord(c) < 32 for c in text):
        return 'Please enter a single line of at most 300 characters.'
    return None
