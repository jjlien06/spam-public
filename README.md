# SPAM — Super Powered Application Machine

Local-first job applications that stop at Review. SPAM imports listings, fills forms from answers you already confirmed, checks the result, and leaves Submit to you.

Early public alpha. Fixture tests do not prove a hiring site still works after it changes. Profiles, credentials, and application records are not in this repo.

![Offline fill of the Northwind Labs fixture, stopping before submit](docs/demo/walkthrough.gif)

## One command

```sh
git clone https://github.com/jjlien06/spam-public.git
cd spam-public
./scripts/bootstrap.sh
```

That creates `.venv`, installs the package and Chromium, and makes a private `me/` if you do not have one. Then:

```sh
.venv/bin/job-agent demo --fill   # fills a local fixture; no employer is contacted
.venv/bin/job-agent setup         # confirm your own facts, local page on 127.0.0.1:8771
```

Python 3.11+. macOS is the primary target. Set `SPAM_SKIP_BROWSER=1` if you only want the library and tests.

## What a recruiter is looking at

The interesting part is not "it clicks Apply." It is the refusal to invent an answer.

- Unknown or conflicting facts stop the run. A missing work-authorization answer is a stop, not a guess.
- Confirmed answers, shared question rules, and an Answer Deck with preview-before-save.
- Playwright integrations for native and custom controls, repeated education and work sections, uploads, and a review check before anything can be approved.
- A loopback-only console. Standalone `--submit` exists and is a real external action; keep it off while evaluating.

`job_agent/queue.py` is the queue. `runner.py` fills and stops. `profile.py`, `facts.py`, and `library.py` resolve saved answers. `review_check.py` checks the review page.

## Boundaries

Filling a live form can autosave before Submit. Optional Claude or Codex help can send selected facts, resume text, or mailbox content to that provider. Account files may hold plaintext passwords behind file permissions. Read [SECURITY.md](SECURITY.md) before turning any of that on.

Do not use this to bypass a CAPTCHA, or to take an assessment or interview for someone else.

## Development

```sh
.venv/bin/python -m pytest -q tests/test_demo_walk.py   # seconds, no network
.venv/bin/python -m pytest -q                            # full fixture suite; can take minutes
```

Reproduce browser bugs with synthetic markup and fictional answers. Do not commit employer pages, screenshots, or application records. [CONTRIBUTING.md](CONTRIBUTING.md).

More: [setup](docs/agent/SETUP.md) · [daily workflow](docs/RUNBOOK.md) · [answers](docs/agent/ANSWERING.md) · [safety](docs/agent/SAFETY.md) · [what this release includes](docs/PUBLIC_RELEASE.md)

## License

MIT. Copyright © 2026 Jeremy Lien. Third-party sites, models, and dependencies keep their own terms.
