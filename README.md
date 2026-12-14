# AI Software Factory F15 Pilot

This repository is a synthetic managed application for the AI Software Factory
F15 delivery pilot. The baseline contains the pinned managed role pack and
offline validation scaffold. Run `python3 scripts/check.py` from the repository
root with Python 3.11 or later.

The scaffold and role instructions come from [AI Software Factory](https://github.com/andrasiuk/ai-software-factory/tree/88bea1042cc591e4bd365c9182172d26c575636e).
See [LICENSE](LICENSE) for the original MIT copyright and permission notice.

## CSV selection

Use `export_selected_csv` with synthetic records containing text `id` and
`name` fields. IDs are unique. The delivery criteria require selected rows
in source order, standard CSV quoting, and a header-only empty selection.

```python
from selected_csv import export_selected_csv

csv_text = export_selected_csv([{"id": "a", "name": "Alice"}], ["a"])
print(csv_text, end="")
```
