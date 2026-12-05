import asyncio
import os
from dotenv import load_dotenv
from playwright.async_api import async_playwright
from mistralai.client import MistralClient

# Memuat konfigurasi dari file .env
load_dotenv()
MISTRAL_KEY = os.getenv("MISTRAL_API_KEY")

async def tanya_mistral(prompt_teks):
    """Fungsi untuk memanggil otak Mistral AI"""
    if not MISTRAL_KEY:
        print("API Key Mistral tidak ditemukan!")
        return "Error: API Key kosong"
    
    client = MistralClient(api_key=MISTRAL_KEY)
    response = client.chat(
        model="mistral-small-latest",
        messages=[
            {
                "role": "user",
                "content": prompt_teks,
            },
        ],
    )
    return response.choices[0].message.content

async def job_ambil_cookie_dan_ai():
    print("Memulai tugas berkala: Membuka browser secara headless...")
    
    async with async_playwright() as p:
        browser = await p.chromium.launch(
            headless=True,
            args=[
                "--no-sandbox",
                "--disable-setuid-sandbox",
                "--disable-dev-shm-usage",
                "--disable-gpu"
            ]
        )
        
        context = await browser.new_context()
        page = await context.new_page()
        
        try:
            # 1. Buka situs target
            await page.goto("https://kuramanime.run", timeout=60000)
            
            # 2. Ambil cookie
            cookies = await context.cookies()
            print(f"Berhasil mendapatkan {len(cookies)} buah cookie!")
            
            # 3. Uji coba meminta AI (Mistral) untuk menganalisis judul halaman web
            judul_web = await page.title()
            prompt = f"Judul situs web yang baru saja dibuka adalah: '{judul_web}'. Berikan ringkasan singkat dalam satu kalimat bahasa Indonesia."
            
            print("Mengirim data ke otak Mistral AI...")
            jawaban_ai = await tanya_mistral(prompt)
            print(f"Respon dari Mistral AI: {jawaban_ai}")
            
        except Exception as e:
            print(f"Terjadi kendala saat proses: {e}")
            
        finally:
            await browser.close()
            print("Browser ditutup, RAM server kembali aman.")

if __name__ == "__main__":
    asyncio.run(job_ambil_cookie_dan_ai())
    
