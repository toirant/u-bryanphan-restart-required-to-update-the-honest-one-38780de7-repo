"""Write the brutally honest restart popup line to /output/entry.txt."""

import os

# Revised for timing: the popup confesses it chose this moment,
# admits the update only moves Settings, and its snooze button
# says the quiet part out loud.
LINE = (
    "Restart required: I waited for 40 tabs, one perfect unsaved "
    "paragraph, and your boss mid-Zoom — now restart to move "
    "Settings. [Now] [In 10 minutes (we both know that's a lie)]"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
