"""Write one office-life joke to /output/entry.txt."""

import os

# Candidates considered (office subject, earned twist, fresh voice, tightness):
# 1. My manager scheduled a meeting about too many meetings, then
#    booked the sequel before anyone could leave.
# 2. My review said I "exceed expectations," which is generous, because
#    since the reorg nobody can tell me what my job actually is.
# 3. Our standup is fifteen minutes, unless someone says "quick
#    question," in which case it is a hostage situation with action items.
# 4. HR told us to bring our whole selves to work, so I brought the part
#    that cries in the supply closet; apparently they meant the LinkedIn parts.
# Chosen: asking for help prioritising and receiving it as yet another
# task is a specific, recognisable office scene, and the final clause
# turns the manager's "help" into the punchline without a stock phrase.
ENTRY = (
    "I asked my manager to help me prioritise; she added 'prioritise' "
    "to my task list, right between the two deadlines it was supposed "
    "to replace."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280
    assert ENTRY.strip() == ENTRY
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
