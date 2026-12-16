"""Synthetic catalog for the overlapping lookup diagnostic."""


class Catalog:
    def __init__(self, fetch):
        self.fetch = fetch
        self.cache = {}
        self.waiting = {}

    def lookup(self, language, term, deliver):
        key = language, term
        if key in self.cache:
            deliver(self.cache[key])
            return
        if term in self.waiting:
            self.waiting[term].append(deliver)
            return
        self.waiting[term] = [deliver]

        def finish(rows):
            self.cache[key] = rows
            for callback in self.waiting.pop(term):
                callback(rows)

        self.fetch(language, term, finish)
