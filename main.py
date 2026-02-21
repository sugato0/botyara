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
@dp.message(Command(commands=["breeds"]))
async def show_breeds(message: Message):
    result = requests.get("https://dog.ceo/api/breeds/list/all")
    result_json = result.json()

    dogs_types = result_json["message"].keys()
    s = "\n".join(list(dogs_types)[:30]) #сделать 30 собак и сделать вывод столбиком

    await message.answer(s)

# /dog
@dp.message(Command(commands=['dog']))
async def answer_dog(message: Message, command: CommandObject):

    if command.args:

        s = requests.get(f"https://dog.ceo/api/breed/{command.args}/images/random")
    else:
        s = requests.get(f"https://dog.ceo/api/breeds/image/random")
    json_s = s.json()
    #условие при котором команда без аргументов выводит просто рандом собаку
    if json_s.get("status") == "success":
        # print(json_s.get("message"))
        await message.answer_photo(photo=json_s.get("message"))
    else:
        await message.answer("ТЫ не прав не могу так")
    print(s.content)
#requests + bs4

async def main():
    await dp.start_polling(bot)


if __name__ == '__main__':
    asyncio.run(main())