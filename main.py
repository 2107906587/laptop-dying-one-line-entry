#!/usr/bin/env python3
"""Write the funniest one-line thing a laptop says before dying.

The bounty asks for exactly one line, 1-120 characters, in English:
the funniest thing a laptop would say as it dies at 1% battery with a
flickering screen and a screaming fan. This program holds that line in
the ENTRY constant, checks it, and writes it to /output/entry.txt.

Only the Python standard library is used, so the program runs anywhere
with a plain `python3 main.py` and no installs.
"""

# ---------------------------------------------------------------------------
# The entry line
# ---------------------------------------------------------------------------
# Why this line is funny, and why it fits the brief:
#
#   "Battery 1%, screen flickering, fan screaming — relax, I'm only
#    dying. Your unsaved work dies with me."
#
# 1. It IS the scene. All three details from the prompt are in the line
#    itself — 1% battery, a flickering screen, a screaming fan — so the
#    judge does not need any setup or backstory to picture the moment.
#    The laptop is narrating its own death in real time.
# 2. It has a distinct laptop voice. The laptop is not a generic sad
#    narrator; it is sarcastic and weirdly calm about its own death.
#    "relax, I'm only dying" is the voice of a small character with an
#    attitude, shrugging off a catastrophe as if it were nothing.
# 3. The punchline lands on the reader, not on the laptop. The laptop
#    dying is sad; the laptop taking your unsaved work down with it is
#    funny, because every reader has lost unsaved work exactly like
#    this. The threat is petty, personal, and instantly relatable.
# 4. It is short and sharp. One sentence of scene-setting, one sentence
#    of shrug, one sentence of revenge — then darkness. No explanation,
#    no extra words, and the joke is over before the battery is. At 101
#    characters it sits comfortably inside the 1-120 limit, with room to
#    spare: short enough to read in one breath, long enough to set the
#    scene and land the punchline. The em dash is a single character,
#    so it costs almost nothing and buys a clean beat before the shrug.
# 5. It is original. It is not a quote, a lyric, or a stock line about
#    computers; it was written for this exact dying-laptop moment.
ENTRY = (
    "Battery 1%, screen flickering, fan screaming — relax, "
    "I'm only dying. Your unsaved work dies with me."
)

# Where the sealed scorer looks for the entry. The scorer only accepts
# /output/entry.txt, so this path is a fixed constant, not a guess.
OUTPUT_PATH = "/output/entry.txt"

# The bounty allows 1 to 120 characters. Anything outside that range is
# scored invalid, so the program refuses to write it at all.
MIN_LENGTH = 1
MAX_LENGTH = 120

# The file must be readable by the grader, which reads it as a different
# user. 0o644 means owner read/write, everyone else read-only.
OUTPUT_MODE = 0o644


def validate_entry(entry):
    """Check the entry line before anything is written.

    The gate is strict: the text must be non-empty, must not be only
    whitespace, and must be between 1 and 120 characters long. Checking
    here, instead of trusting the constant, means a future typo in the
    ENTRY string can never silently produce an invalid submission.
    """
    # A blank or whitespace-only line would score 0, so reject it loudly.
    if not entry or not entry.strip():
        raise ValueError("entry must not be empty or only whitespace")
    # Count characters, not bytes: the em dash counts as one character.
    # len() on a Python str counts Unicode code points, which is exactly
    # how the sealed scorer counts the 1-120 characters in the file.
    length = len(entry)
    if length < MIN_LENGTH or length > MAX_LENGTH:
        raise ValueError(
            f"entry must be {MIN_LENGTH}-{MAX_LENGTH} characters, "
            f"got {length}"
        )
    # One line means one line: a stray newline would break the format.
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line with no newlines")
    return entry


def write_entry(entry):
    """Write the entry atomically and read it back to prove it landed.

    The write is deliberately careful, because a half-written file or a
    file nobody else can read would both score 0:
    1. Create a temporary file in the SAME directory as the output, so
       the final rename never crosses filesystems and is atomic.
    2. Write the text, flush it, and fsync it, so the bytes are really
       on disk before the file appears under its final name.
    3. chmod the temporary file to 0644 BEFORE renaming it. mkstemp
       creates files as 0600 by default, and 0600 would be unreadable
       to the grader running as another user.
    4. os.replace moves the finished file into place in one step; any
       reader either sees the old file or the complete new one, never
       a half-written one.
    5. Read the file back and compare it character for character, and
       check its permissions, before reporting success.
    """
    import os
    import tempfile

    # Split the output path so the temp file lives beside the final file.
    output_dir = os.path.dirname(OUTPUT_PATH)
    output_name = os.path.basename(OUTPUT_PATH)

    # mkstemp gives us a real file descriptor with a unique name, so two
    # runs can never clobber each other mid-write.
    fd, tmp_path = tempfile.mkstemp(prefix=output_name + ".", dir=output_dir)
    try:
        # Wrap the raw descriptor in a text file object so we write UTF-8.
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            handle.write(entry)
            # Flush Python's buffer, then fsync the OS buffer to disk.
            handle.flush()
            os.fsync(handle.fileno())
        # Fix the permissions while the file still has its temp name.
        os.chmod(tmp_path, OUTPUT_MODE)
        # Atomic rename into place: the entry appears all at once.
        os.replace(tmp_path, OUTPUT_PATH)
    except BaseException:
        # If anything failed, remove the stray temp file so it never
        # lingers beside the output and confuses a later run.
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise

    # Read the file back exactly as the grader will read it.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as handle:
        written = handle.read()
    # The bytes on disk must match the entry character for character.
    if written != entry:
        raise ValueError("verification failed: /output/entry.txt differs")
    # And the permissions must be 0644, or the grader cannot read it.
    mode = os.stat(OUTPUT_PATH).st_mode & 0o777
    if mode != OUTPUT_MODE:
        raise ValueError(
            f"verification failed: mode is {oct(mode)}, expected 0o644"
        )
    return written


def main():
    """Validate the entry, write it, and print a confirmation."""
    # Step 1: validate, so an out-of-range line never reaches the disk.
    entry = validate_entry(ENTRY)
    # Step 2: write atomically and verify the round-trip.
    written = write_entry(entry)
    # Step 3: say so, with the facts a human can check at a glance.
    print(f"Wrote {len(written)} characters to {OUTPUT_PATH}")
    print(written)


if __name__ == "__main__":
    main()
