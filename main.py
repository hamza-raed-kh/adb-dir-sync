import sys
import argparse
import subprocess
from pathlib import Path


try:
    from data import ROOTS, PATHS
except ImportError:
    print("Configuration file not found.")
    print("Please copy 'data.example.py' to 'data.py' and configure your paths.")
    sys.exit(1)


ACTIONS: tuple[str, str] = ("push", "pull")


def build_path(key: str, index: int) -> str:
    path = ROOTS[index] + "/" + PATHS[key][index]
    return path if index == 1 else Path(path).expanduser().__str__()


def main() -> int:

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "action", 
        choices=ACTIONS, 
        help="The action (push to phone, pull from phone)"
    )
    parser.add_argument(
        "target", 
        choices=list(PATHS.keys()), 
        help="Target to sync"
    )

    args = parser.parse_args()
    action = args.action
    target = args.target

    if action and action not in ACTIONS:
        print("Invalid action.")
        return 1

    if target and target not in PATHS.keys():
        print("Invalid targt.")
        return 1

    indices = (0, 1) if action == ACTIONS[0] else (1, 0)

    command: list[str] = [
        "adb",
        action,
        build_path(target, indices[0]) + "/.",
        build_path(target, indices[1])
    ]

    print(f"Executing: {' '.join(command)}")
    
    try:
        subprocess.run(command, check=True)
        print("Sync complete.")
        return 0
    except subprocess.CalledProcessError as e:
        print(f"ADB Command failed with return code {e.returncode}")
        return 1        


if __name__ == "__main__":
    sys.exit(main())
