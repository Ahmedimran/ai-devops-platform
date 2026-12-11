ALLOWED_COMMANDS = {
    "ls",
    "pwd",
    "whoami",
    "id",
    "df",
    "du",
    "free",
    "ps",
    "docker",
    "kubectl",
    "git",
    "python",
    "python3"
}


def validate_command(command: str) -> bool:

    command = command.strip()

    if not command:
        return False

    executable = command.split()[0]

    return executable in ALLOWED_COMMANDS
