#!/usr/bin/env python3
"""Write the one-line entry for the make.fun restart-popup bounty."""
import os

LINE = (
    "Restart required to install updates. 'Remind me later' isn't mercy; "
    "it's me rescheduling this ambush for your presentation, so your 40 "
    "unsaved tabs can die in front of an audience."
)


def main() -> None:
    # Gate contract: one UTF-8 line, 1-199 characters, not only whitespace.
    assert 1 <= len(LINE) <= 199, len(LINE)
    assert LINE.strip() == LINE and "\n" not in LINE and "\r" not in LINE
    LINE.encode("utf-8")  # raises if not encodable
    # The kit's local driver substitutes the mount point via this variable;
    # in the grader sandbox it is unset and /output is the real mount.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    # Never chmod the output directory itself: in the sandbox it is created
    # by the grader and the program runs as a non-owner user, so chmod
    # raises PermissionError and the run exits non-zero.
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)  # exactly the line, no trailing newline
    try:
        os.chmod(entry_path, 0o644)
    except OSError:
        pass  # permissions are best-effort; the content is what is graded
    # Read back and verify the exact bytes landed: a short or mangled
    # write should fail loudly here rather than at the grader.
    with open(entry_path, "rb") as f:
        assert f.read() == LINE.encode("utf-8")


if __name__ == "__main__":
    main()
