#!/usr/bin/env python
# A scheduling script that takes in an array of items from `items_to_list`, and redacts all
# identifying information from them, removing the title, body, and location, and redacting
# subtasks recursively, leaving only timestamps and IDs intact. This is intended to be used
# on calendar events to produce a "busy calendar" that can be shared with others without
# revealing sensitive information about the user's schedule.

import json
import sys

def process_items(items, filter):
    return [res for item in items if (res := filter(item)) is not None]

def redact_full(item):
    """
    Fully redacts all information from an item, leaving only the timestamp and ID intact.
    """
    item["title"] = "🔒 BUSY"
    item["body"] = "The details of this event have been redacted for privacy."
    item["location"] = None
    item["subtasks"] = process_items(item["subtasks"], redact_full)
    item["private"] = False
    return item

def remove_private(item):
    """
    Only returns the item if it is not marked as private.
    """
    return item if not item["private"] else None

if __name__ == "__main__":
    data = json.load(sys.stdin)

    redact_type = sys.argv[1]

    if redact_type == "redact_full":
        transformed = process_items(data, redact_full)
    elif redact_type == "remove_private":
        transformed = process_items(data, remove_private)
    else:
        print(f"Unknown redaction type {redact_type}")
        sys.exit(1)

    json.dump(transformed, sys.stdout)
