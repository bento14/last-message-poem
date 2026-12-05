#!/usr/bin/env python3
"""Write one original poem about the last message never sent to /output/entry.txt."""
import os

POEM = """I still have the draft.
Two in the morning, thumb hovering,
"I miss you" typed and untyped
until the letters wore thin.

I meant to say sorry first —
that the silence was mine, not yours,
that I rehearsed the words in the shower
and lost them at the door.

Somewhere your phone never lit.
No small light answered back,
and I told myself tomorrow,
the way you tell a plant you'll water it.

Tomorrow came with other weather.
Now I carry the message like a stone
in a coat I never wear —
heavy only when I reach for the pocket
and find the words still there,
still unsent, still yours.
"""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(POEM)

if __name__ == "__main__":
    main()
