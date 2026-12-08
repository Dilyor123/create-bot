
import asyncio
import logging
import os

from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import Message
from dotenv import find_dotenv, load_dotenv

load_dotenv(find_dotenv())
TOKEN = os.getenv("TOKEN")

bot = Bot(TOKEN)
dp = Dispatcher()

@dp.message(CommandStart())
async def start(message: Message):
    await message.answer(
        f"Hi, {message.from_user.first_name}! I'm your first bot.\n"
        "Send me any message and I'll repeat it."
    )


@dp.message()
async def echo(message: Message):
    if message.text:
        await message.answer(message.text)
    else:
        await message.answer("I can only repeat text for now 🙂")


async def main():
    logging.basicConfig(level=logging.INFO)
    if not TOKEN:
        raise SystemExit("Заполните BOT_TOKEN в .env")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
