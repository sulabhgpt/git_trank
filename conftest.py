from pathlib import Path
import base64
import re

from playwright.sync_api import sync_playwright
import pytest
import pytest_html

from config import BASE_URL

@pytest.fixture
def page(request):
    playwright = sync_playwright().start()
    browser = playwright.chromium.launch(headless=False)

    videos_dir = Path("videos")
    videos_dir.mkdir(exist_ok=True)

    context = browser.new_context(
        ignore_https_errors=True,
        record_video_dir=str(videos_dir.resolve()),
        record_video_size={"width": 1280, "height": 720},
    )
    test_page = context.new_page()
    test_page.goto(BASE_URL)
    test_page.wait_for_load_state("load")

    request.node._video_context = context
    request.node._video_page = test_page

    try:
        yield test_page
    finally:
        if not getattr(request.node, "_video_context_closed", False):
            context.close()
        browser.close()
        playwright.stop()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when != "call":
        return

    extra = getattr(report, "extras", [])

    page = item.funcargs.get("page")

    if page:
        screenshots_dir = Path("screenshots")
        screenshots_dir.mkdir(exist_ok=True)

        safe_name = re.sub(r"[^A-Za-z0-9_.-]+", "_", item.name)
        status = "failed" if report.failed else "passed"
        file_name = screenshots_dir / f"{safe_name}_{status}.png"

        try:
            page.screenshot(path=str(file_name), full_page=True)
            extra.append(pytest_html.extras.image(str(file_name)))
        except Exception as exc:
            extra.append(
                pytest_html.extras.text(
                    f"Screenshot could not be captured: {exc}",
                    name="Screenshot Error",
                )
            )

        video_context = getattr(item, "_video_context", None)
        video_page = getattr(item, "_video_page", None)
        if video_context and video_page:
            try:
                video_context.close()
                item._video_context_closed = True

                video = video_page.video
                video_path = video.path() if video else None
                if video_path:
                    video_file = Path(video_path)
                    if video_file.is_file():
                        video_content = base64.b64encode(
                            video_file.read_bytes()
                        ).decode("ascii")
                        extra.append(
                            pytest_html.extras.video(
                                video_content,
                                name=f"Recording: {item.name}",
                                mime_type="video/webm",
                                extension="webm",
                            )
                        )
                    else:
                        extra.append(
                            pytest_html.extras.text(
                                f"Test recording was not found: {video_file}",
                                name="Recording Error",
                            )
                        )
            except Exception as exc:
                extra.append(
                    pytest_html.extras.text(
                        f"Test recording could not be attached: {exc}",
                        name="Recording Error",
                    )
                )

    test_file = Path(item.location[0])
    if not test_file.is_absolute():
        test_file = Path.cwd() / test_file

    try:
        test_source = test_file.read_text(encoding="utf-8")
        extra.append(
            pytest_html.extras.text(
                test_source,
                name=f"Test Script: {test_file.name}",
            )
        )
    except OSError as exc:
        extra.append(
            pytest_html.extras.text(
                f"Test script could not be attached: {exc}",
                name="Test Script Error",
            )
        )

    report.extras = extra
    