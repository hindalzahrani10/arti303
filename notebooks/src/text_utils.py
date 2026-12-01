"""Module for cleaning text and names."""


def clean_name(raw):
    """Clean whitespace and capitalise a name."""
    return " ".join(raw.split()).title()
