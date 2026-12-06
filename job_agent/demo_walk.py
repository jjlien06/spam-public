"""Offline walkthrough of the public fixture. No employer is contacted and nothing is submitted.

The fictional applicant is Avery Chen. Saved answers are written only under the caller's
SPAM_HOME (or me/) so a recruiter can see the fill path without a private profile.
"""
import argparse
import json
import os
import webbrowser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FIXTURE = ROOT / "fixtures" / "demo" / "application.html"

SAMPLE = {
    "Legal first name": "Avery",
    "Legal last name": "Chen",
    "Email": "avery.chen@example.com",
    "School": "Northwind University",
    "Expected graduation": "2027-05",
    "Are you authorized to work in the United States?": "Yes",
}

SELECTORS = {
    "Legal first name": "#first",
    "Legal last name": "#last",
    "Email": "#email",
    "School": "#school",
    "Expected graduation": "#grad",
    "Are you authorized to work in the United States?": "#work_auth",
}


def sample_profile():
    """A profile a recruiter can inspect. Values are fictional and example.com only."""
    return {
        "core": {
            "legal_first_name": "Avery",
            "legal_last_name": "Chen",
            "email": "avery.chen@example.com",
            "school": "Northwind University",
            "graduation": "2027-05",
            "work_authorized": True,
        },
        "confirmed_facts": ["legal_first_name", "legal_last_name", "email", "school", "graduation", "work_authorized"],
        "facts": {},
        "answers": dict(SAMPLE),
        "patterns": [],
        "text_patterns": [],
        "review_checks": [],
        "library_rules": [],
        "documents": {},
        "targeting": {"categories": ["Software Engineering"], "us_only": True, "company_cap": 4, "exclude_companies": []},
        "note": "Fictional public demo profile. Not a real applicant.",
    }


def ensure_sample_profile(profile_path):
    """Write the fictional profile only when the file does not exist. Never overwrite a real one."""
    profile_path = Path(profile_path)
    profile_path.parent.mkdir(parents=True, exist_ok=True)
    if profile_path.exists():
        return False
    temporary = profile_path.with_suffix(".tmp")
    temporary.write_text(json.dumps(sample_profile(), indent=2) + "\n")
    temporary.chmod(0o600)
    os.replace(temporary, profile_path)
    return True


def fill_fixture(page, answers=None):
    """Fill the local application fixture from saved answers. Returns the labels that were filled."""
    answers = answers if answers is not None else SAMPLE
    filled = []
    for label, selector in SELECTORS.items():
        if label not in answers:
            continue
        control = page.locator(selector)
        tag = control.evaluate("node => node.tagName")
        if tag == "SELECT":
            control.select_option(label=str(answers[label]))
        else:
            control.fill(str(answers[label]))
        filled.append(label)
    return filled


def open_fixture():
    if not FIXTURE.is_file():
        raise FileNotFoundError(FIXTURE)
    webbrowser.open(FIXTURE.resolve().as_uri())
    return FIXTURE


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--open", action="store_true", help="Open the local fixture in the default browser")
    parser.add_argument("--fill", action="store_true", help="Fill the fixture in headless Chromium and print the result")
    parser.add_argument("--profile", type=Path, default=None, help="Profile to seed if missing (default: SPAM_HOME or me/)")
    args = parser.parse_args(argv)
    from . import paths

    profile_path = args.profile or paths.profile()
    created = ensure_sample_profile(profile_path)
    print(f"profile: {profile_path} ({'created fictional sample' if created else 'left existing file untouched'})")
    print(f"fixture: {FIXTURE}")
    if args.fill:
        from playwright.sync_api import sync_playwright

        with sync_playwright() as playwright:
            browser = playwright.chromium.launch(headless=True)
            page = browser.new_page()
            page.goto(FIXTURE.resolve().as_uri())
            filled = fill_fixture(page)
            page.locator("button[type=submit]").click()
            page.wait_for_load_state("load")
            text = page.locator("#answers").inner_text()
            browser.close()
        print(f"filled: {len(filled)} saved answers")
        print(text)
        print("stopped before submit: the fixture's submit button is disabled")
        return
    open_fixture()
    print("Opened the local fixture. No employer was contacted.")


if __name__ == "__main__":
    main()
