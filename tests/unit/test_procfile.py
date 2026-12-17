"""A Buildpacks image starts the app with the same command as the Dockerfile (paruff/fawkes#3220)."""

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def test_procfile_web_process_matches_the_dockerfile_cmd() -> None:
    """Buildpacks ignore the Dockerfile and take the start command from the Procfile."""
    cmd = re.search(r"^CMD (\[.*\])$", (ROOT / "Dockerfile").read_text(), re.MULTILINE)
    assert cmd, "Dockerfile has no exec-form CMD"
    assert (ROOT / "Procfile").read_text() == "web: " + " ".join(
        json.loads(cmd.group(1))
    ) + "\n"
