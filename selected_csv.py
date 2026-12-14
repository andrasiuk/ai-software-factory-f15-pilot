"""CSV export for synthetic selection records."""

import csv
from collections.abc import Iterable, Mapping
from io import StringIO


def export_selected_csv(
    records: Iterable[Mapping[str, str]], selected_ids: Iterable[str]
) -> str:
    """Return CSV text with an id,name header for an ordered source."""
    selected = set(selected_ids)
    output = StringIO(newline="")
    writer = csv.writer(output)
    writer.writerow(("id", "name"))

    for record in records:
        if record["id"] in selected:
            writer.writerow((record["id"], record["name"]))

    return output.getvalue()
