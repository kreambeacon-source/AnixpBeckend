import asyncio
import os
import requests
from dotenv import load_dotenv
from playwright.async_api import async_playwright

# Memuat konfigurasi dari file .env
load_dotenv()
MISTRAL_KEY = os.getenv("MISTRAL_API_KEY")

async def tanya_mistral(prompt_teks):
    """Fungsi untuk memanggil Mistral AI menggunakan HTTP API langsung (100% aman dari error import)"""
    if not MISTRAL_KEY:
        print("API Key Mistral tidak ditemukan!")
        return "Error: API Key kosong"
    
    url = "https://api.mistral.ai/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {MISTRAL_KEY}",
        "Content-Type": "application/json"
    }
    payload = {
        "model": "mistral-small-latest",
        "messages": [
            {
                "role": "user",
                "content": prompt_teks
            }
        ]
    }
    
    try:
        response = requests.post(url, json=payload, headers=headers)
        if response.status_code == 200:
            data = response.json()
            return data["choices"][0]["message"]["content"]
        else:
            return f"Error API: {response.text}"
    except Exception as e:
        return f"Error koneksi ke Mistral: {e}"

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
    
