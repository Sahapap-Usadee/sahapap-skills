def preview(rows, limit=None):
    """Return up to limit items. Only None means all items."""
    return rows[:limit or len(rows)]
