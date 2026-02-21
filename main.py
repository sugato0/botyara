import requests
import asyncio
from config import Config, load_config, TgBot
from aiogram import Bot, Dispatcher
from aiogram.filters import Command, CommandObject
from aiogram.types import Message

config: Config = load_config()
bot_token = config.bot.token

bot = Bot(token=bot_token)

dp = Dispatcher()

@dp.message(Command(commands=["start"]))
async def process_start(message: Message):
    await message.answer("Привет!")

# help
@dp.message(Command(commands=["help"]))
async def process_help(message: Message):
    await message.answer("Команды:\n/start - Старт \n/help - О боте")


async def main():
    await dp.start_polling(bot)


if __name__ == '__main__':
    asyncio.run(main())