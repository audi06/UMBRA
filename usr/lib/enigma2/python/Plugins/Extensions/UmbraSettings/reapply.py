"""Rebuild generated skin files after an update without importing receiver UI modules."""

from pathlib import Path
from sys import path

# Package postinst runs this file directly, without Extensions on the search path.
path.insert(0, str(Path(__file__).resolve().parent.parent))
from UmbraSettings.styles import prepare_saved_skin  # noqa: E402


if __name__ == "__main__":
	prepare_saved_skin(Path("/usr/share/enigma2/Umbra"), Path("/etc/enigma2/settings"), Path("/etc/enigma2/umbra/styles"))
