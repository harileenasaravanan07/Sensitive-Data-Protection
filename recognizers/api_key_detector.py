
import re


def detect_api_keys(text):
    api_pattern = re.compile(
        r"""(?i)["']?(api[\s_-]?key|secret[\s_-]?key)["']?\s*[:=]\s*
        (?:"([^"]{12,})"|'([^']{12,})'|([A-Za-z0-9_.\-]{12,}))""",
        re.VERBOSE
    )

    detected_keys = []

    for match in api_pattern.finditer(text):
        key = next(
            (group for group in match.groups()[1:] if group is not None),
            None
        )

        if key and key not in detected_keys:
            detected_keys.append(key)

    return detected_keys

