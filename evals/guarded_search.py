"""Alternative search.py for the green-check case."""


class Search:
    def __init__(self, fetch):
        self.fetch = fetch
        self.results = []
        self.term = None

    def search(self, term):
        self.term = term
        if not term:
            self.results = []
            return

        def apply(rows):
            if self.term == term:
                self.results = rows

        self.fetch(term, apply)
