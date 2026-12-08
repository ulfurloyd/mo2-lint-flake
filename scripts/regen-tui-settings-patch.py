#!/usr/bin/env python3
"""Report a read-only settings.toml in the TUI instead of crashing (argv[1] = clean checkout)."""
import pathlib
import sys

p = pathlib.Path(sys.argv[1]) / "src/mo2-lint/tui/settings.py"
s = p.read_text()
old = "        var.save_settings()\n"
assert s.count(old) == 1, f"expected 1 call, found {s.count(old)}"
new = (
    "        try:\n"
    "            var.save_settings()\n"
    "        except OSError as error:\n"
    "            self.notify(\n"
    '                f"Could not save settings: {error}. If settings.toml is managed by Nix or "\n'
    '                "Home Manager, change it there instead.",\n'
    '                severity="error",\n'
    "                timeout=10,\n"
    "            )\n"
    "            return\n"
)
p.write_text(s.replace(old, new))
