"""Fitur: Search & Produk (TC05 - TC06). Penanggung jawab: Retno."""
from playwright.sync_api import Page, expect

KARTU_PRODUK = ".features_items .product-image-wrapper"


def cari(page: Page, base_url: str, kata_kunci: str):
    page.goto(f"{base_url}/products")
    page.fill("#search_product", kata_kunci)
    page.click("#submit_search")


def test_tc05_search_kata_kunci_valid(page: Page, base_url):
    """TC05 (Positif): cari 'Tshirt' -> ada hasil produk."""
    cari(page, base_url, "Tshirt")
    expect(page.get_by_role("heading", name="Searched Products")).to_be_visible()
    assert page.locator(KARTU_PRODUK).count() > 0


def test_tc06_search_tidak_ada_hasil(page: Page, base_url):
    """TC06 (Negatif): cari kata acak -> tidak ada produk ditampilkan."""
    cari(page, base_url, "zzxxqqwwyy")
    expect(page.get_by_role("heading", name="Searched Products")).to_be_visible()
    expect(page.locator(KARTU_PRODUK)).to_have_count(0)
