import requests
import asyncio
from config import Config, load_config, TgBot
from aiogram import Bot, Dispatcher, F
from aiogram.filters import Command, CommandStart, ChatMemberUpdatedFilter, KICKED, MEMBER
from aiogram.types import Message,ChatMemberUpdated, ContentType

config: Config = load_config()
bot_token = config.bot.token

bot = Bot(token=bot_token)

dp = Dispatcher()
#самописный фильтр для команды "/help"
# def my_help_filter(message: Message) -> bool:
#     return message.text and message.text == "/help"
#
# @dp.message(F.text.startswith("Привет"))
# async def hello_handler(message: Message):
#     await message.answer("Привет")
# # ~ инвертирует результат
# @dp.message(F.text.len() < 80)
# async def short_message_handler(message: Message):
#     await message.answer("wow >= 80")
#
# @dp.message(F.photo)
# async def photo_handler(message: Message):
#     #F.photo
#     #F.video
#     #F.audio
#     #F.voice
#     #F.document
#     #F.sticker
#     #F.animation
#     #F.contact
#     #F.location
#     #F.from_user.id
#     await message.answer("Nice photo")
#
# ADMIN_IDS = {123,456,789}
# @dp.message(F.from_user.id.in_(ADMIN_IDS))#проверяет принадлежность
# async def admin_handler(message: Message):
#     await message.answer("Команда для администраторов")
#
# @dp.message(F.content_type.in_({ContentType.PHOTO,ContentType.VIDEO}))#проверяет принадлежность
# async def media_handler(message: Message):
#     await message.answer("медийка тут")
#
# # @dp.message(Command(commands=["start"], prefix="$"))
# @dp.message(CommandStart())
# async def process_start(message: Message):
#     await message.answer("Привет!")
#
# #изменения со стороны пользователя
# @dp.my_chat_member(ChatMemberUpdatedFilter(member_status_changed=KICKED))
# async def user_blocked_bot(event: ChatMemberUpdated):
#     print(f"Пользователь {event.from_user.id} - {event.from_user.full_name} Заблокировал бота")
#
#
# @dp.my_chat_member(ChatMemberUpdatedFilter(member_status_changed=MEMBER))#фильтр с типом апдейта
# async def user_unblocked_bot(event: ChatMemberUpdated):#объект изменения пользователя
#     print(f"Пользователь {event.from_user.id} - {event.from_user.full_name} разблокировал бота")
#
# # help
# @dp.message(my_help_filter)
# async def process_help(message: Message):
#     await message.answer("Команды:\n/start - Старт \n/help - О боте")
#
#
# #функция - принимает в себя текст не более 80 символов если все ок возвращает количество символов
# def small_message(message: Message) -> bool:
#     return message.text and len(message.text) <= 80
# @dp.message(small_message)
# async def process_80_chr(message: Message):
#     await message.answer(str(len(message.text)))

# Напишите бота, который на текстовые сообщения короче 20 символов отвечает
# "Коротко и ясно!", а на все остальные текстовые сообщения:
# "Многобукв, но я осилил!".
#
# Здесь и далее, если сообщение не содержит текст,
# то оно попадает в последний хендлер, а в пользователю выводится
# "Это не прошло фильтры".

# Напишите бота с командой /secret. Создайте множество с 2-3
# ID пользователей (включите туда свой ID).
# Команда должна работать только для пользователей
# из этого множества и отвечать им: "Добро пожаловать в тайный клуб!".
# Для всех остальных команда должна игнорироваться (не давать никакого ответа).

# VIP = {11944004057, 24324124324, 32424234324}
# @dp.message(Command(commands=["secret"]), F.from_user.id.in_(VIP))
# async def process_help(message: Message):
#     await message.answer("Добро пожаловать в тайный клуб!")

#
# Напишите бота-модератора, который:
# Если в тексте сообщения (без учёта регистра) содержится слово "спам" —
# отвечает: "⚠️ Обнаружено подозрительное сообщение!"
# Если в тексте содержится слово "привет" — отвечает: "👋 И тебе привет!"
# На остальные текстовые сообщения отвечает: "Сообщение чистое ✓"

# @dp.message(F.text)
# async def validate_text(message: Message):
#     if "спам" in message.text.lower():
#         await message.answer("⚠️ Обнаружено подозрительное сообщение!")

# @dp.message(F.text.lower().contains('спам'))
# async def validate_text(message: Message):
#     await message.answer("⚠️ Обнаружено подозрительное сообщение!")

# Напишите бота, который различает обычные сообщения и ответы (reply):
# Если пользователь отвечает на какое-то сообщение (reply), бот пишет: "Вижу, ты кому-то отвечаешь!"
# Если это обычное сообщение без ответа, бот пишет: "Это просто сообщение в пустоту"
# Подсказка: используйте F.reply_to_message —
# этот атрибут существует только у сообщений,
# которые являются ответом на другое сообщение.
# @dp.message(F.reply_to_message)
# async def reply(message: Message):
#     await message.answer("Вижу, ты кому-то отвечаешь!")
#
# @dp.message()
# async def else_text(message: Message):
#     await message.answer("Сообщение чистое ✓")

async def main():
    await dp.start_polling(bot)

if __name__ == '__main__':
    asyncio.run(main())


#git clone -b название_ветки ссылка_на_проект
#git checkout -b название_новой_ветки_hw