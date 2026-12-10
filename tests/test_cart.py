"""Fitur: Cart (TC09 - TC10). Penanggung jawab: Novi."""
from playwright.sync_api import Page, expect


def tambah_produk_pertama(page: Page, base_url: str):
    page.goto(f"{base_url}/products")
    page.locator('.productinfo a.add-to-cart[data-product-id="1"]').click()
    expect(page.locator("#cartModal")).to_be_visible()


def test_tc09_tambah_ke_keranjang(page: Page, base_url):
    """TC09 (Positif): tambah produk ke keranjang -> produk muncul di cart."""
    tambah_produk_pertama(page, base_url)
    page.locator('#cartModal a[href="/view_cart"]').click()
    expect(page.locator("#product-1")).to_be_visible()


def test_tc10_hapus_dari_keranjang(page: Page, base_url):
    """TC10 (Positif): hapus produk dari keranjang -> keranjang kosong."""
    tambah_produk_pertama(page, base_url)
    page.locator('#cartModal a[href="/view_cart"]').click()
    page.locator(".cart_quantity_delete").first.click()
    expect(page.locator("#empty_cart")).to_be_visible()
