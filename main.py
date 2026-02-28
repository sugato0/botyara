import asyncio
from config import Config, load_config
from aiogram import Bot, Dispatcher, F
from aiogram.types import Message, FSInputFile
from pathlib import Path

config: Config = load_config()
bot_token = config.bot.token
bot = Bot(token=bot_token)
dp = Dispatcher()




# домашняя папка пользователя
HOME_DIR = Path.home()
#рабочий стол
DESKTOP_DIR = HOME_DIR / "Desktop"
#папка downloads
DOWNLOAD_DIR = DESKTOP_DIR / "downloads"

@dp.message(F.photo)
async def download_photo(message: Message, bot: Bot):
    photo = message.photo[-1]

    file = await bot.get_file(photo.file_id)
    local_file_path = DOWNLOAD_DIR / f"{photo.file_id}.jpg"
    await bot.download_file(file.file_path, local_file_path)

# @dp.message(F.text.lower() == 'дай фото')
# async def send_photo_url(message: Message):
#     #нельзя отправить текст > 4096
#     #нельзя отправить caption > 1024
#     #отправка файла по ссылке
#     # photo = 'https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcT81dWRAOXVmOY-FKibNvGOmyW2J2uvYTynYkUV_UFJbCWnXv-kEelBtQYp9Jnq7mMFcl9Q1KA2L8BnTtPoU_lAdn-Ipk_8EIKiOptoXiI&s=10'
#     # await message.answer_photo(
#     #     photo,
#     #     caption= "Фото кота"
#     # )
#     #отправка локального файла
#     photo = FSInputFile("files/test_1.jpg")
#     await message.answer_photo(
#         photo = photo,
#         caption = "Вот сохраненое фото"
#     )
#пользователь отправляет фото, вернуть это же фото
#file_id
# @dp.message(F.photo)
# async def reply_photo(message: Message):
#     photo = message.photo[-1]
#     await message.answer_photo(
#         photo = photo.file_id,
#         caption = "Не присылай больше"
#     )

async def main():
    await dp.start_polling(bot)


if __name__ == '__main__':
    asyncio.run(main())


#git clone -b название_ветки ссылка_на_проект
#git checkout -b название_новой_ветки_hw