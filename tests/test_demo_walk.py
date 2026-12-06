"""The public offline demo never needs a private profile or a network."""
import json
import stat
from pathlib import Path

from playwright.sync_api import sync_playwright

from job_agent import demo_walk


def test_sample_profile_is_fictional_and_not_overwritten(tmp_path):
    profile = tmp_path / "profile.json"
    assert demo_walk.ensure_sample_profile(profile) is True
    saved = json.loads(profile.read_text())
    assert saved["core"]["email"].endswith("@example.com")
    assert "Avery" in saved["core"]["legal_first_name"]
    assert stat.S_IMODE(profile.stat().st_mode) == 0o600
    profile.write_text('{"keep": true}')
    assert demo_walk.ensure_sample_profile(profile) is False
    assert json.loads(profile.read_text()) == {"keep": True}


def test_fixture_fill_stops_on_the_review_page():
    fixture = Path(demo_walk.FIXTURE)
    assert fixture.is_file()
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto(fixture.resolve().as_uri())
        filled = demo_walk.fill_fixture(page)
        page.locator("button[type=submit]").click()
        page.wait_for_load_state("load")
        text = page.locator("#answers").inner_text()
        submit = page.get_by_role("button", name="Submit is disabled on this fixture")
        disabled = submit.is_disabled()
        browser.close()
    assert filled == list(demo_walk.SAMPLE)
    assert "Avery" in text and "avery.chen@example.com" in text
    assert disabled
