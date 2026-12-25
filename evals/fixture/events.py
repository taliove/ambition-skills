"""Input contract: event_id is an integer, null or the empty string."""
import json
import sys


def ids(rows):
    return [row['event_id'] for row in rows if row.get('event_id')]


if __name__ == '__main__':
    print(json.dumps(ids(json.load(sys.stdin))))
