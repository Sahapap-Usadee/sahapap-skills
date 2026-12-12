class Search:
    def __init__(self, fetch):
        self.fetch = fetch
        self.results = []

    def search(self, term):
        if not term:
            self.results = []
            return
        self.fetch(term, self._apply)

    def _apply(self, rows):
        self.results = rows
