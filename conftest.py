import os
import pytest

BASE_URL = "https://automationexercise.com"

# Domain iklan yang sering menutupi tombol dan bikin test flaky
AD_DOMAINS = (
    "googlesyndication.com",
    "doubleclick.net",
    "googleadservices.com",
    "adservice.google.com",
    "pagead2",
)


def _load_dotenv():
    """Baca file .env sederhana (tanpa library tambahan)."""
    if os.path.exists(".env"):
        for line in open(".env", encoding="utf-8"):
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                k, v = line.split("=", 1)
                os.environ.setdefault(k.strip(), v.strip())


_load_dotenv()


@pytest.fixture(scope="session")
def base_url():
    return BASE_URL


@pytest.fixture(scope="session")
def creds():
    email = os.getenv("TEST_EMAIL")
    password = os.getenv("TEST_PASSWORD")
    if not email or not password:
        pytest.skip("TEST_EMAIL / TEST_PASSWORD belum diisi (lihat README)")
    return {"email": email, "password": password}


@pytest.fixture
def page(page):
    """Override fixture page bawaan: blokir iklan supaya test stabil."""
    def block_ads(route):
        if any(d in route.request.url for d in AD_DOMAINS):
            route.abort()
        else:
            route.continue_()

    page.route("**/*", block_ads)
    page.set_default_timeout(15000)
    return page
