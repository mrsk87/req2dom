import re

_REQUIREMENT_CODE = re.compile(r"\bRN?F\s*\d+\s*[.:)\-]*\s*", re.IGNORECASE)


def remove_requirement_codes(text: str) -> str:
    """Turn "RF1. O cliente..." into "O cliente...", one requirement per line."""
    parts = _REQUIREMENT_CODE.split(text)
    return "\n".join(" ".join(part.split()) for part in parts if part.strip())
