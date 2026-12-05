"""
Cleans the config by changing worlds/__init__.py to no longer import unnecessary worlds.
"""

WORLDS_INIT = 'worlds/__init__.py'
WEBHOST_CONFIG = 'WebHostLib/__init__.py'


def replace_in_file(replace_from: str, replace_to: str, file: str) -> None:
    with open(file, 'r') as fp:
        contents = fp.read()

    contents = contents.replace(
        replace_from,
        replace_to,
    )
    with open(file, 'w') as fp:
        fp.write(contents)


def update_loaded_worlds(restore: bool = False) -> None:
    print("Updating loaded worlds")
    source_string = 'if not entry.name.startswith(("_", ".")):'
    cleaned_string = "if entry.name in ('Archipelago', 'generic', 'sc2', 'wc3'):"
    if restore:
        replace_in_file(cleaned_string, source_string, file=WORLDS_INIT)
    else:
        replace_in_file(source_string, cleaned_string, file=WORLDS_INIT)


def update_webhost(restore: bool = False) -> None:
    print("Updating webhost port")
    source_string = 'app.config["PORT"] = 80'
    cleaned_string = 'app.config["PORT"] = 37777'
    if restore:
        replace_in_file(cleaned_string, source_string, file=WEBHOST_CONFIG)
    else:
        replace_in_file(source_string, cleaned_string, file=WEBHOST_CONFIG)


if __name__ == '__main__':
    import sys
    _restoring = '-r' in sys.argv
    update_loaded_worlds(_restoring)
    update_webhost(_restoring)
