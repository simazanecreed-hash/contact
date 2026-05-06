import asyncio
import os
import re
from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart
from aiogram.types import Contact

# Render.com dagi Environment Variables'dan tokenni olamiz
BOT_TOKEN = os.getenv("BOT_TOKEN")

# Bot va Dispatcher obyektlarini yaratamiz
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

@dp.message(CommandStart())
async def start_cmd(message: types.Message):
    await message.answer("Salom! Menga istalgan telefon raqamini yuboring, men uni Kontakt (Share Contact) qilib qaytarib beraman.\n\nMasalan: +998901234567")

@dp.message()
async def send_contact_card(message: types.Message):
    text = message.text
    
    # Xabardan faqat raqamlarni va "+" belgisini ajratib olamiz
    phone_number = re.sub(r'[^\d+]', '', text)
    
    # Raqam uzunligini tekshiramiz (eng kamida 7 xonali bo'lishi kerak)
    if len(phone_number) >= 7:
        try:
            # Kontakt qilib jo'natish
            # Telegram API send_contact uchun first_name kiritishni majburiy qilgan
            await message.answer_contact(
                phone_number=phone_number,
                first_name="Kontakt",
                last_name=phone_number
            )
        except Exception as e:
            await message.answer(f"Xatolik yuz berdi: {e}")
    else:
        await message.answer("Iltimos, to'g'ri formatdagi telefon raqamini yuboring.")

async def main():
    print("Bot ishga tushdi...")
    # Botni polling usulida ishlatamiz
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
