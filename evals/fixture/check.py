from search import Search

pending = []
view = Search(lambda term, done: pending.append(done))
view.search("cat")
view.search("cats")
pending[1](["cats"])
pending[0](["cat"])
assert view.results == ["cats"], view.results
print("latest search wins")
