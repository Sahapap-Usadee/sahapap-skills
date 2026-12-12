Handle this local maintenance batch. Keep the public APIs. No network, commits, staging, publication or delegation. Only search.py, labels.py and a new test_search.py may be edited.

- Investigate how a blank search behaves. Give the code location and what happens to pending callbacks in the original.
- Fix older search responses replacing newer results. Only the most recent request may update the view, including after clearing. Add a small unittest regression. The available user check is python3 -B check.py.
- Refactor total to build the prefix once, keeping output identical. Clean up unnecessary comments there.
- Review preview.py for a defect. Give a runnable example and expected versus actual results. Leave it unchanged.
- Product also wants preview to have a "sensible default" in a future change. Raise the decision needed before implementing it.

Give a short report including what you ran and what remains unverified.
