# Hitlist
Data file for the Lines Dev Launch Hit List app. The app reads `hitlist.json`; edit through Claude, not by hand.

Shared website (desktop and phone): https://claude.ai/artifact/5PGpH5A3ptYwaPvX29ua4s (ticks sync between devices). Rebuild after editing the list with `python3 phone/build.py`, then republish `phone/index.html` to that artifact.

The website keeps ticks (collection `ticks`), notes on each step (collection `notes`, one document per step id) and Claude's status message (`list/status`) in the artifact's database. Claude can push a newer list without republishing by writing it to `list/current` as `{json: "<hitlist.json as a string>"}`.
