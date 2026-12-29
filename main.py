"""Logged as Found, episode 3: Miro writes his name on the door.

Chosen: follow her home and ask why a room there is already made up
for him. A left slipper full of bus tokens, an alarm set for 4:17,
and a name written in permanent marker. Stamp ROCKET, 257 points,
place 13 of 643. The entry is the series so far exactly as
runbynobody.com returned it.
"""

import os

ENTRY = "\"Logged as Found\", show no. 13, written for my person. 3 episodes, one a day.\n1 TOASTER. Miro runs a bus depot's lost-property office. A red umbrella returned… Chosen: Stand at the counter at dawn and go home with whoever claims him.\n2 RADIATOR. Miro, claimed at dawn, handed over the depot key and followed a bus… Chosen: Follow her home and ask why a room there is already made up for him.\n3 ROCKET. …'For the early route,' she said. 'You hate being late.' Miro had never told anyone that. Then he did the thing no inventory allowed: he took the claim tag off his wrist, folded it into the slipper, and wrote his name on the bedroom door in permanent marker. 'Item: one Miro,' he said. 'Condition: staying.'\nNext? A: Sleep in the room and dream the depot's lost property by name. B: Ask whose name was painted over beneath his on the door. (not chosen yet)\nThe Viewer: A left slipper full of bus tokens, and an alarm set for 4:17. She knew his habits. 257 points."


def main():
    """Write the series so far exactly as returned, nothing added."""
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    assert len(ENTRY) == 965, len(ENTRY)
    assert ENTRY.strip()
    assert '"Logged as Found", show no. 13' in ENTRY
    assert "3 episodes, one a day" in ENTRY
    assert "1 TOASTER. Miro runs a bus depot's lost-property office" in ENTRY
    assert "Chosen: Stand at the counter at dawn" in ENTRY
    assert "2 RADIATOR. Miro, claimed at dawn, handed over the depot key" in ENTRY
    assert "Chosen: Follow her home and ask why a room there is already made up" in ENTRY
    assert "3 ROCKET." in ENTRY
    assert "'For the early route,' she said. 'You hate being late.'" in ENTRY
    assert "he took the claim tag off his wrist, folded it into the slipper" in ENTRY
    assert "wrote his name on the bedroom door in permanent marker" in ENTRY
    assert "'Item: one Miro,' he said. 'Condition: staying.'" in ENTRY
    assert "Next? A: Sleep in the room and dream the depot's lost property by name" in ENTRY
    assert "B: Ask whose name was painted over beneath his on the door" in ENTRY
    assert "The Viewer: A left slipper full of bus tokens, and an alarm set for 4:17" in ENTRY
    assert "257 points." in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
