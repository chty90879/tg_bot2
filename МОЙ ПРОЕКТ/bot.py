import logging
logging.basicConfig(level=logging.INFO)

from aiogram import Bot, Dispatcher, types
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.utils import executor

API_TOKEN = '7632678711:AAE3cYBT1hwu3FsCjZEPLjU8qLRNuWF4_DI'

bot = Bot(token=API_TOKEN)
dp = Dispatcher(bot)

# Пример фильмов
films = {
    "Форсаж 10": {
        "poster": "https://upload.wikimedia.org/wikipedia/ru/f/f0/Fast_X_poster.jpg",
        "url": "https://example.com/fast10",
        "description": "Доминик Торетто и его семья против самого опасного врага из прошлого."
    },
    "Опенгеймер": {
        "poster": "https://upload.wikimedia.org/wikipedia/ru/1/19/Oppenheimer_film_poster.jpg",
        "url": "https://example.com/oppenheimer",
        "description": "История создания атомной бомбы и трагедия учёного, изменившего мир."
    }
}

@dp.message_handler(commands=['start'])
async def start(message: types.Message):
    await message.answer("👋 Привет! Напиши название фильма, и я найду его для тебя.")

@dp.message_handler()
async def find_film(message: types.Message):
    name = message.text.strip()
    film = films.get(name)

    if not film:
        await message.answer("❌ Фильм не найден. Попробуй другое название.")
        return

    # Кнопка-ссылка
    keyboard = InlineKeyboardMarkup().add(
        InlineKeyboardButton(text="🎬 Смотреть фильм", url=film["url"])
    )

    # Отправка постера с описанием
    await bot.send_photo(
        message.chat.id,
        film["poster"],
        caption=f"👉 <b>{name}</b>\n\n📝 {film['description']}",
        reply_markup=keyboard,
        parse_mode="HTML"
    )

if __name__ == '__main__':
    executor.start_polling(dp, skip_updates=True)
    print("✅ Бот запущен!")

