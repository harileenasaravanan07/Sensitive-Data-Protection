
import re


def detect_access_tokens(text):
    token_pattern = re.compile(
        r"""(?ix)
        \b(?:access[\s_-]?token|bearer[\s_-]?token)\b
        ["']?\s*[:=]\s*
        (?:"([^"]{12,})"|'([^']{12,})'|([A-Za-z0-9._~+/\-]{12,}))
        |
        \bBearer\s+([A-Za-z0-9._~+/\-]{12,})
        |
        \bAuthorization\s*:\s*Bearer\s+([A-Za-z0-9._~+/\-]{12,})
        """
    )

    detected_tokens = []

    for match in token_pattern.finditer(text):
        token = next(
            (group for group in match.groups() if group is not None),
            None
        )

        if token and token not in detected_tokens:
            detected_tokens.append(token)

    return detected_tokens


