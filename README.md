# Automation Testing - automationexercise.com

Tugas Mata Kuliah Quality Assurance. Kelompok: Finda, Retno, Novi.
Tool: **Playwright + Pytest (Python)**.

## Test case otomatis
| ID | Fitur | Skenario | File |
|---|---|---|---|
| TC01 | Login | Login valid | tests/test_login.py |
| TC02 | Login | Password salah | tests/test_login.py |
| TC03 | Login | Email tidak terdaftar | tests/test_login.py |
| TC05 | Search | Kata kunci valid | tests/test_search.py |
| TC06 | Search | Tidak ada hasil | tests/test_search.py |
| TC09 | Cart | Tambah ke keranjang | tests/test_cart.py |
| TC10 | Cart | Hapus dari keranjang | tests/test_cart.py |

Test case manual (TC04, TC07, TC08, TC11, TC12) ada di file `Test_Case_QA.xlsx`.

## Prasyarat
- Python 3.9+
- Akun dummy yang sudah didaftarkan **manual** di https://automationexercise.com

## Cara menjalankan
```bash
# 1. Clone repo lalu masuk foldernya
git clone <URL-REPO-KELOMPOK>
cd <nama-folder>

# 2. (Disarankan) buat virtual environment
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # Mac/Linux

# 3. Install dependensi dan browser
pip install -r requirements.txt
playwright install

# 4. Isi akun dummy: salin .env.example menjadi .env lalu edit isinya

# 5. Jalankan semua test
pytest

# Opsi lain
pytest --headed                  # browser terlihat
pytest tests/test_login.py       # satu file saja
pytest -k tc01                   # satu test case saja
pytest --browser firefox         # ganti browser
```

## Hasil / bukti
Setelah `pytest`, buka `report/report.html` (laporan), serta screenshot dan video
(jika gagal) ada di folder `report/artifacts/`.

## Catatan
- Iklan pada situs diblokir lewat `conftest.py` agar test tidak flaky.
- Gunakan hanya akun dummy. Jangan mengubah/menghapus data akun orang lain.
