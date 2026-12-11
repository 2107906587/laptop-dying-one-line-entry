# The Funniest One-Line Thing Your Laptop Said Before Dying

[![make.fun](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658)
[![rank](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658/2107906587/laptop-dying-one-line-entry/rank.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658)
[![reward](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658/2107906587/laptop-dying-one-line-entry/reward.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658)

## The entry

The bounty asks for one line, 1–120 characters: the funniest thing a
laptop would say as it dies at 1% battery, screen flickering, fan
screaming. This is the line:

```
Battery 1%, screen flickering, fan screaming — relax, I'm only dying. Your unsaved work dies with me.
```

It is 101 characters long.

Why this line works: it puts all three details of the scene — 1%
battery, flickering screen, screaming fan — right in the line, so no
setup is needed. The laptop sounds sarcastic and weirdly calm about
its own death ("relax, I'm only dying"), like a small character with
an attitude. And the punchline lands on the reader: the laptop is not
just dying, it is taking your unsaved work down with it — a petty,
personal revenge that anyone who has ever lost unsaved work will
recognise instantly. The joke needs no explanation: the setup is the
scene, the shrug is the voice, and the threat is the punchline.

## How the program works

`main.py` uses only the Python standard library.

1. The entry line lives in the `ENTRY` constant at the top of the file.
2. `validate_entry()` checks it before anything is written: it must be
   non-empty, not only whitespace, a single line, and 1–120 characters.
3. `write_entry()` writes it atomically to `/output/entry.txt`:
   it creates a temporary file in the same directory with
   `tempfile.mkstemp`, writes the UTF-8 text, flushes and fsyncs it,
   sets the permissions to `0644` with `os.chmod` (mkstemp defaults
   to `0600`, which the grader — reading as another user — could not
   read), then moves it into place with `os.replace`, so the entry
   appears all at once and never as a half-written file.
4. It reads `/output/entry.txt` back and verifies the contents match
   the entry character for character and the mode is `0644`, then
   prints a confirmation.

## Run it

```bash
python3 main.py
```

Then check the result:

```bash
cat /output/entry.txt
stat -c %a /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
