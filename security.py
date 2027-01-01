DANGEROUS_COMMANDS = [
    "rm -rf",
    "format",
    "mkfs",
    "dd if=",
    "shutdown",
    "reboot"
]

def check_code(code):
    warnings = []

    for command in DANGEROUS_COMMANDS:
        if command.lower() in code.lower():
            warnings.append(
                f"Tehlikeli komut tespit edildi: {command}"
            )

    return {
        "safe": len(warnings) == 0,
        "warnings": warnings
    }
