from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import Message
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
import os
import logging
import sys
import asyncio
from dotenv import load_dotenv

from app.models import User 
from app.middlwares import BaseMiddleware
load_dotenv()


BOT_TOKEN = os.getenv("BOT_TOKEN")
bot = Bot(token=BOT_TOKEN)

dp = Dispatcher()



@dp.message(CommandStart())
async def start_handler(message: Message) -> None:
    await message.answer(f"Hello {message.from_user.first_name}")
    await message.reply(f"Your username is @{message.from_user.username}")





# --------------Main runtime bot-------------

async def main() -> None:
    bot = Bot(token=BOT_TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))

    await dp.start_polling(bot)

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, stream=sys.stdout)
    asyncio.run(main())