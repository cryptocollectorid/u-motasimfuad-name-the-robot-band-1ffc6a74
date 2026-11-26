"""Name the Robot Band — make.fun entry.

Writes one funny robot band name plus a few words on its hit song to
/output/entry.txt (gate: 1-200 characters).
"""

import os

LINE = "The Unplugged — a robot band whose hit 'Battery Low' ends mid-chorus, because the lead singer dies on stage every single night."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"{len(LINE)} chars: {LINE}")


if __name__ == "__main__":
    main()
