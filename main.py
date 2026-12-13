"""A tiny verdict on the human operating experience.

The joke is built from three small indignities that arrive together
in late-thirties life: a body that can be ambushed by a sneeze, a
kitchen question that resets every single evening, and a digital
life crowded with credentials.  Two stars feels generous, which is
exactly why the rating lands where it does.

Running this module produces one plain-text entry file.  There are
no dependencies, no prompts, and no configuration knobs to argue
with, because the review itself is the whole product.
"""

from pathlib import Path


# The entry is intentionally kept as one sentence so it can be read
# at a glance, quoted without trimming, and judged on timing alone.
REVIEW = (
    "At 39 a sneeze can injure me, dinner needs deciding daily, "
    "and passwords outnumber my friends ★★☆☆☆"
)

OUTPUT_PATH = Path("/output/entry.txt")


def render_review() -> str:
    """Return the finished one-line review exactly as submitted."""
    return REVIEW


def write_entry(destination: Path = OUTPUT_PATH) -> Path:
    """Write the review to ``destination`` and return that path.

    Parent folders are created when needed so the script also works
    in a bare sandbox where the output directory does not exist yet.
    """
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(render_review(), encoding="utf-8")
    return destination


def main() -> None:
    """Console entry point: emit the entry file and nothing else.

    Silence on stdout is deliberate; the file is the deliverable,
    and extra chatter would only dilute a one-line gag.
    """
    write_entry()


if __name__ == "__main__":
    main()
