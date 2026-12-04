
import asyncio
from playwright.async_api import async_playwright

async def job_ambil_cookie_dan_data():
    print("Memulai tugas berkala: Membuka browser secara headless...")
    
    async with async_playwright() as p:
        # Meluncurkan browser dengan argumen ekstra ketat untuk menghemat RAM (Cocok untuk server 1GB)
        browser = await p.chromium.launch(
            headless=True,
            args=[
                "--no-sandbox",
                "--disable-setuid-sandbox",
                "--disable-dev-shm-usage", # Menggunakan disk sementara alih-alih RAM penuh
                "--disable-gpu"
            ]
        )
        
        context = await browser.new_context()
        page = await context.new_page()
        
        try:
            # 1. Buka situs target
            await page.goto("https://kuramanime.run", timeout=60000)
            
            # 2. Ambil cookie atau data yang dibutuhkan
            cookies = await context.cookies()
            print(f"Berhasil mendapatkan {len(cookies)} buah cookie!")
            
        except Exception as e:
            print(f"Terjadi kendala saat proses: {e}")
            
        finally:
            # 3. WAJIB: Tutup browser untuk melepaskan kembali RAM ke server
            await browser.close()
            print("Browser ditutup, RAM server kembali aman.")

if __name__ == "__main__":
    asyncio.run(job_ambil_cookie_dan_data())
  
