from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import Optional

from ._cli import ExitCodes, confirm
from .data_manager import config_file, load_existing_config

INSTANCE_NAME_RE = re.compile(
    r"""
    [a-z0-9]              # starts with letter or digit
    (?:
        (?!.*[_\.\-]{2})  # ensure no consecutive dots, hyphens, or underscores
        [a-z0-9_\.\-]*    # match allowed characters
        [a-z0-9]          # ensure string ends with letter or digit
    )?                    # optional to allow strings of length 1
    """,
    re.VERBOSE | re.IGNORECASE,
)


def save_config(name: str, data: dict, remove: bool = False) -> None:
    _config = load_existing_config()
    if remove and name in _config:
        _config.pop(name)
    else:
        _config[name] = data
    with config_file.open("w", encoding="utf-8") as fs:
        json.dump(_config, fs, indent=4)


def get_name(name: str = "", *, confirm_overwrite: bool = False) -> str:
    instance_data = load_existing_config() or {}
    if name:
        if INSTANCE_NAME_RE.fullmatch(name) is None:
            print(
                "ERROR: Instance names need to start and end with a letter or a number"
                " and can only include characters A-z, numbers,"
                " and non-consecutive underscores (_) and periods (.)."
            )
            sys.exit(ExitCodes.INVALID_CLI_USAGE)
        if name in instance_data and not confirm_overwrite:
            print(
                "An instance with this name already exists.\n"
                "If you want to remove the existing instance and replace it with this one,"
                " run this command with --overwrite-existing-instance flag."
            )
            sys.exit(ExitCodes.INVALID_CLI_USAGE)
        return name

    name = ""
    while not name:
        print(
            "Please enter a name for your instance,"
            " it will be used to run your bot from here on out.\n"
            "This name is case-sensitive, needs to start and end with a letter or a number"
            " and should only include characters A-z, numbers,"
            " and non-consecutive underscores (_) and periods (.)."
        )
        name = input("> ").strip()
        if not name:
            pass
        elif INSTANCE_NAME_RE.fullmatch(name) is None:
            print(
                "ERROR: Instance names need to start and end with a letter or a number"
                " and can only include characters A-z, numbers,"
                " and non-consecutive underscores (_) and periods (.)."
            )
            name = ""
        elif "-" in name and not confirm(
            "Hyphens (-) in instance names may cause issues. Are you sure you want to continue with this instance name?",
            default=False,
        ):
            name = ""
        elif name in instance_data and not confirm_overwrite:
            print(
                "WARNING: An instance already exists with this name."
                " Continuing will overwrite the existing instance config."
            )
            if not confirm(
                "Are you absolutely certain you want to continue with this instance name?",
                default=False,
            ):
                name = ""
        print()
    return name


def get_default_data_path(instance_name: str) -> Path:
    from .data_manager import appdir
    return Path(appdir.user_data_dir) / "data" / instance_name


def get_data_dir(
    *,
    instance_name: str,
    data_path: Optional[Path],
    interactive: bool,
) -> str:
    if data_path is not None:
        return str(data_path.resolve())
    default_data_path = get_default_data_path(instance_name)
    if not interactive:
        return str(default_data_path.resolve())

    print(
        "We've attempted to figure out a sane default data location which is printed below."
        " If you don't want to change this default please press [ENTER],"
        " otherwise input your desired data location."
    )
    print()
    print(f"Default: {default_data_path}")

    while True:
        data_path_input = input("> ").strip()
        if data_path_input != "":
            data_path = Path(data_path_input)
        else:
            data_path = default_data_path

        try:
            exists = data_path.exists()
        except OSError:
            print(
                "We were unable to check your chosen directory."
                " Provided path may contain an invalid character."
                " Data location will remain unchanged."
            )
            continue

        if not exists:
            try:
                data_path.mkdir(parents=True, exist_ok=True)
            except OSError:
                print(
                    "We were unable to create your chosen directory."
                    " You may need to create the directory and set proper permissions"
                    " for it manually before it can be used as the data directory."
                )
                continue

        print(f"You have chosen {str(data_path)!r} to be your data directory.")
        if confirm("Please confirm", default=True):
            break

    return str(data_path.resolve())
