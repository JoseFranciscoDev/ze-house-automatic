from platform import system
from subprocess import run

systems = {
    "Windows": ["cmd", "/c", "cls"],
    "Linux": ["clear"],
    "Darwin": ["clear"],
}


def cut_option_key(option: str):
    return option.strip()[0]


def clear_console():
    command = systems.get(
        system(),
        [
            "echo",
            "WTF system is this?",
        ],
    )
    run(
        command,
        check=False,
    )
