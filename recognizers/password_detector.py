
import re


def detect_password(text):
    password_pattern = re.compile(
        r"""(?i)["']?password["']?\s*[:=]\s*
        (?:"([^"]*)"|'([^']*)'|([^\s,;}\]]+))""",
        re.VERBOSE
    )

    passwords = []

    for match in password_pattern.finditer(text):
        password = next(
            (group for group in match.groups() if group is not None),
            None
        )

        if password:
            passwords.append(password)

    return passwords
