#!/usr/bin/env python3
"""dog-text-20261220 -- one text message, sent by a dog with a phone.

The competition asks for the funniest text your dog would send you if it
had a phone, in at most 160 characters. That constraint is the whole
game: an old SMS segment, one thumb-less paw, no room for a setup that
wanders. So the line has to do three jobs at once and do them fast.

How the joke is built
---------------------
First, the voice. A dog with a phone would not suddenly write like a
novelist. It would write the way it already behaves: short bursts,
total confidence, zero shame, and a worldview where everything in the
house is either a threat, food, or a toy. Lowercase, plain punctuation,
and short declarative sentences sell that voice better than any amount
of "woof woof" decoration. The humour comes from the dog's logic being
internally perfect and externally absurd, not from misspellings.

Second, the premise. The freshest angle is not "dog misses owner" --
every entry will say that -- but the dog reporting back like a very
proud, very unreliable security guard. In the dog's mind the mailman
is a recurring intruder who is defeated daily, and this is a genuine
achievement that deserves acknowledgement. Opening with that report
gives the line a specific, visual, dog-only point of view in the first
few words, and it flatters the reader into the scene: you are the
human being texted at work by your own pet.

Third, the turn. A good one-liner needs the last clause to reframe
what came before it. Here the dog moves from hero to culprit in one
breath: the sandwich was eaten, but in dog logic it was self-defence,
because the sandwich was "looking at me". That excuse is the kind of
thing a dog would absolutely believe. It also sets up the punchline,
which has to land at the very end so nothing after it can dilute it:
the dog does not apologise, it places an order. Bring home a bigger
sandwich. The audacity is the joke -- hero, thief, and customer in a
single text, with no awareness that these roles conflict.

Why the details are chosen the way they are
--------------------------------------------
* "hey." as the opener: casual, human-texting register, instantly
  funny coming from an animal that normally communicates by staring.
* The mailman: the one enemy every dog owner recognises, so no
  explanation is wasted on setup.
* "you're welcome": the dog demanding credit is funnier than the dog
  asking for praise, because it assumes the praise is already owed.
* The sandwich: specific food beats generic "food". A sandwich is
  exactly the thing left on a counter at dog height, and exactly the
  thing whose disappearance an owner would discover at dinner.
* "two bigger sandwiches": the closing order turns a confession into
  a demand and gives the final clause its snap. A replacement
  sandwich is not enough, and neither is one sandwich of any size;
  the dog saved the house today and has standards now.

What was deliberately left out
------------------------------
No emojis, because a dog typing with paws would not manage them and
they would cheapen the deadpan. No "lol", because the dog is not
joking -- the dog is serious, and the seriousness is what is funny.
No second punchline after the sandwich order, because a 160-character
text that ends twice ends nowhere. And no explanation of the premise
inside the line itself: the reader already knows a dog is texting,
so every character is spent on character and comedy instead.

The program around the line
---------------------------
The entry is a single constant, ENTRY_LINE, kept separate from the
machinery so the joke can be read, counted, and judged on its own.
The rest of this file is deliberately boring, careful plumbing:

* validate the line before writing anything -- it must be a single
  line, between 1 and 160 characters, and not only whitespace;
* resolve the output directory from the OUTPUT_DIR environment
  variable, defaulting to /output, which is where the grader looks;
* create that directory if it does not exist yet, but never clear it,
  because other files may already live there;
* write the line followed by exactly one newline to entry.txt;
* set the file mode to 0644 so any reader can open it;
* print a short confirmation with the character count, so a human
  running this locally can see at a glance that the gate is satisfied.

Only the Python standard library is used, and nothing here touches
the network, the clock, or randomness: the same input produces the
same entry.txt every single run, which is exactly what a grader wants.
"""

import os
import stat
import sys

# The entry itself. One line, dog voice, punchline last, <= 160 chars.
ENTRY_LINE = (
    "hey. the mailman came back so i saved the house again. "
    "you're welcome. also i ate your sandwich because it was "
    "looking at me. bring home two bigger sandwiches"
)

# The competition gate: a text message, so 1..160 characters.
MIN_CHARS = 1
MAX_CHARS = 160

# Where the entry file goes when OUTPUT_DIR is not set.
DEFAULT_OUTPUT_DIR = "/output"
ENTRY_FILENAME = "entry.txt"


def validate_entry(line):
    """Check the line against every rule of the gate.

    Returns the line unchanged when it is valid. Raises ValueError
    with a plain-language reason when it is not, so a failed run
    explains itself instead of writing a bad entry quietly.
    """
    if not isinstance(line, str):
        raise ValueError("entry must be a string, got %r" % type(line))

    # A text message is one line. Embedded newlines or carriage
    # returns would make entry.txt ambiguous, so reject them here
    # rather than letting them slip into the output file.
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line, no newlines")

    # Leading or trailing spaces would waste characters from the
    # 160 budget and look sloppy on a leaderboard, so the stored
    # line must already be trimmed.
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing space")

    # An all-whitespace line is technically non-empty but says
    # nothing; the gate wants a real message.
    if not line.strip():
        raise ValueError("entry must not be empty or only whitespace")

    # The headline rule: fit inside one old-school text segment.
    if len(line) < MIN_CHARS:
        raise ValueError("entry is shorter than %d character" % MIN_CHARS)
    if len(line) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d limit"
            % (len(line), MAX_CHARS)
        )

    return line


def output_directory():
    """Resolve where entry.txt should be written.

    OUTPUT_DIR wins when set and non-empty; otherwise fall back to
    /output. The directory is created if needed. It is never
    cleared or emptied: whatever else lives there is not ours to
    delete.
    """
    directory = os.environ.get("OUTPUT_DIR") or DEFAULT_OUTPUT_DIR
    os.makedirs(directory, exist_ok=True)
    return directory


def write_entry(line, directory):
    """Write the validated line plus one newline to entry.txt.

    The file is written as UTF-8, then chmodded to 0644 so the
    grader (which may run as a different user) can always read it.
    Returns the full path that was written.
    """
    path = os.path.join(directory, ENTRY_FILENAME)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line)
        handle.write("\n")
    os.chmod(
        path,
        stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH,
    )
    return path


def main():
    """Validate, write, and report. Returns a process exit code."""
    try:
        line = validate_entry(ENTRY_LINE)
    except ValueError as error:
        print("invalid entry: %s" % error, file=sys.stderr)
        return 1

    directory = output_directory()
    path = write_entry(line, directory)

    # A short, honest confirmation for whoever ran this by hand:
    # what was written, where, and how much of the budget it used.
    print("wrote %s" % path)
    print("entry (%d/%d chars): %s" % (len(line), MAX_CHARS, line))
    return 0


if __name__ == "__main__":
    sys.exit(main())
