# Recording the demo GIF

The GIF in the README is a recording of the offline fixture, not a live employer.
Record it only from `fixtures/demo/`. Do not record a real application, a browser
profile, or anything under `me/`.

```sh
./scripts/bootstrap.sh
.venv/bin/job-agent demo --fill     # headless check; prints the review
.venv/bin/job-agent demo --open     # same fixture, in your browser, for the recording
```

Suggested framing, about 12 seconds, 1100×700, no bookmarks bar:

1. The Northwind Labs application, empty.
2. `job-agent demo --fill` filling the six saved answers.
3. The review page, with Submit disabled.

Keep the file under about 2 MB. `docs/demo/walkthrough.gif` is the path the README links.
