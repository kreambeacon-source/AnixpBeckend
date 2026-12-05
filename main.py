import asyncio
import os
from dotenv import load_dotenv
from google import genai
from playwright.async_api import async_playwright

load_dotenv()
GEMINI_KEY = os.getenv("GEMINI_API_KEY")


async def tanya_gemini(prompt_teks):
    if not GEMINI_KEY:
        print("GEMINI_API_KEY tidak ditemukan di .env!")
        return "Error: API Key kosong"

    client = genai.Client(api_key=GEMINI_KEY)
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt_teks,
    )
    return response.text


async def job_ambil_cookie_dan_ai():
    print("Memulai tugas berkala: Membuka browser secara headless...")

    async with async_playwright() as p:
        browser = await p.chromium.launch(
            headless=True,
            args=[
                "--no-sandbox",
                "--disable-setuid-sandbox",
                "--disable-dev-shm-usage",
                "--disable-gpu",
            ],
        )

        context = await browser.new_context()
        page = await context.new_page()

        try:
            await page.goto("https://kuramanime.run", wait_until="domcontentloaded", timeout=60000)
            await page.wait_for_timeout(3000)

            cookies = await context.cookies()
            print(f"Berhasil mendapatkan {len(cookies)} buah cookie!")

            judul_web = await page.title()
            prompt = (
                f"Judul situs web yang baru saja dibuka adalah: '{judul_web}'. "
                "Berikan ringkasan singkat dalam satu kalimat bahasa Indonesia."
            )

            print("Mengirim data ke Gemini...")
            jawaban_ai = await tanya_gemini(prompt)
            print(f"Respon dari Gemini: {jawaban_ai}")

        except Exception as e:
            print(f"Terjadi kendala saat proses: {e}")

        finally:
            await browser.close()
            print("Browser ditutup, RAM server kembali aman.")


if __name__ == "__main__":
    asyncio.run(job_ambil_cookie_dan_ai())
    
