# import telebot
#
# from time import sleep
#
# TOKEN = '8341633849:AAHXUXe3s30azubXivNmqoaF3fpiQ0fP9uQ'
#
# bot = telebot.TeleBot(TOKEN)
#
# @bot.message_handler(commands=['start'])
# def start(message):
#     bot.send_message(message.chat.id, 'Привет я бот. чем могу помочь?')
#
# @bot.message_handler(content_types=['text'])
# def text(message):
#     if message.text == "Привет" or message.text == "Привет":
#         bot.send_message(message.from_used.id, 'Привет как ты')
#     elif message.text == "все хорошо":
#         sleep(5)
#         bot.send_message(message.from_used.id, 'Пойдет сам как')
#
#     elif message.text == "Какие новости":
#         sleep(2)
#        bot.send_message(message.from_used.id,  'Пока нечего')
#
#     elif message.text == "Что делаешь?":
#         sleep(5)
#         bot.send_message(message.from_used.id, 'Данный момент общаюсь с тобой .')
#
#     else:
#         bot.send_message(message.from_used.id, 'ошибка')
#
# bot.infinity_polling()
#
#
#
#

# оimport telebot  # для работы с телеграм ботом
#
# from time import sleep  # ответ бота через 2 секунды
#
# TOKEN = '8341633849:AAHXUXe3s30azubXivNmqoaF3fpiQ0fP9uQ'
#
# bot = telebot.TeleBot(TOKEN)  # создаем экземпляр бот
#
#
# @bot.message_handler(commands=['start'])  # команды для старта
# def start(message):
#     bot.send_message(message.chat.id, 'салам блять чо нужня пидор?')
#
#
# @bot.message_handler(content_types=['text'])
# def text(message):
#     if message.text == "Привет" or message.text == "привет":
#         bot.send_message(message.from_user.id, 'Привет как ты')
#     elif message.text == "все хорошо":
#         sleep(5)
#         bot.send_message(message.from_user.id, 'привет привет блять заебал')
#
#     elif message.text == "какие новости":
#         sleep(2)
#         bot.send_message(message.from_user.id, 'пока ничег')
#
#     elif message.text == "Что делаешь?":
#         sleep(5)
#         bot.send_message(message.from_user.id, 'Данный момент общаюсь с тобой .')
#
#     else:
#         bot.send_message(message.from_user.id, 'ошибка')
#
#
# bot.infinity_polling()  # запускает бт




# import random
# from aiogram import Bot, Dispatcher, types
# from aiogram.filters import Command
# import asyncio
#
# API_TOKEN = "YOUR_TOKEN_HERE"
#
# bot = Bot('8341521261:AAH05b8OnZQLOpZCgmi3yULBg5YHRgJLL-Y')
# dp = Dispatcher()
#
# # Словарь слов (английский : перевод)
# words = {
#     "apple": "яблоко",
#     "dog": "собака",
#     "book": "книга",
#     "car": "машина",
#     "house": "дом",
# }
#
# # Статистика пользователей
# stats = {}
# # Текущий вопрос
# current_question = {}
#
# @dp.message(Command("start"))
# async def start(message: types.Message):
#     await message.answer("Привет! 📖 Я бот-учитель английского.\n\n"
#                          "Команды:\n"
#                          "/word – случайное слово\n"
#                          "/quiz – угадай перевод\n"
#                          "/stats – твоя статистика")
#
# @dp.message(Command("word"))
# async def send_word(message: types.Message):
#     eng, rus = random.choice(list(words.items()))
#     await message.answer(f"{eng} → {rus}")
#
# @dp.message(Command("quiz"))
# async def quiz(message: types.Message):
#     eng, rus = random.choice(list(words.items()))
#     current_question[message.from_user.id] = (eng, rus)
#
#     await message.answer(f"Как переводится слово: <b>{eng}</b>?", parse_mode="HTML")
#
# @dp.message(Command("stats"))
# async def show_stats(message: types.Message):
#     user_id = message.from_user.id
#     correct, wrong = stats.get(user_id, (0, 0))
#     await message.answer(f"📊 Статистика:\nПравильных: {correct}\nОшибок: {wrong}")
#
# @dp.message()
# async def check_answer(message: types.Message):
#     user_id = message.from_user.id
#
#     if user_id in current_question:
#         eng, rus = current_question[user_id]
#
#         if message.text.lower() == rus.lower():
#             await message.answer("✅ Правильно!")
#             stats[user_id] = (stats.get(user_id, (0, 0))[0] + 1,
#                               stats.get(user_id, (0, 0))[1])
#         else:
#             await message.answer(f"❌ Неправильно! Правильный ответ: {rus}")
#             stats[user_id] = (stats.get(user_id, (0, 0))[0],
#                               stats.get(user_id, (0, 0))[1] + 1)
#
#         del current_question[user_id]
#     else:
#         await message.answer("Я тебя не понял. Напиши /quiz или /word 🙂")
#
# async def main():
#     await dp.start_polling(bot)
#
# if __name__ == "__main__":
#     asyncio.run(main())
#
#
# bot.infinity_polling()  # запускает бот



# import random
# from aiogram import Bot, Dispatcher, types
# from aiogram.filters import Command
# import asyncio
#
# API_TOKEN = "YOUR_TOKEN_HERE"
#
# bot = Bot('8346398023:AAENKnC1CSTjP_z8va6YxpRULEX8XZ-jpXI')
# dp = Dispatcher()
#
# # Храним загаданное число для каждого пользователя
# secret_numbers = {}
#
# @dp.message(Command("start"))
# async def start(message: types.Message):
#     await message.answer("🎲 Привет! Я бот-игра 'Угадай число'.\n\n"
#                          "Команды:\n"
#                          "/newgame – начать новую игру")
#
# @dp.message(Command("newgame"))
# async def new_game(message: types.Message):
#     secret_numbers[message.from_user.id] = random.randint(1, 50)
#     await message.answer("Я загадал число от 1 до 50. Попробуй угадать!")
#
# @dp.message()
# async def guess(message: types.Message):
#     user_id = message.from_user.id
#
#     if user_id not in secret_numbers:
#         await message.answer("Сначала начни игру: /newgame")
#         return
#
#     try:
#         guess = int(message.text)
#     except ValueError:
#         await message.answer("Введи число от 1 до 50!")
#         return
#
#     secret = secret_numbers[user_id]
#
#     if guess < secret:
#         await message.answer("🔼 Загаданное число больше!")
#     elif guess > secret:
#         await message.answer("🔽 Загаданное число меньше!")
#     else:
#         await message.answer(f"🎉 Поздравляю! Ты угадал число {secret}!")
#         del secret_numbers[user_id]
#
# async def main():
#     await dp.start_polling(bot)
#
# if __name__ == "__main__":
#     asyncio.run(main())
#
# bot.infinity_polling()


# import logging
# from aiogram import Bot, Dispatcher, types
# from aiogram.filters import Command
# from aiogram.types import Message
# import asyncio
#
#
# API_TOKEN = "8361039134:AAERAmGfQVQYKoIJlMJU-5mqKemX27X0bfQ"
#
# logging.basicConfig(level=logging.INFO)
#
# bot = Bot("8361039134:AAERAmGfQVQYKoIJlMJU-5mqKemX27X0bfQ")
# dp = Dispatcher()
#
#
# tasks = {}
#
#
# @dp.message(Command("start"))
# async def cmd_start(message: Message):
#     await message.answer("Привет! Я ToDo бот 🤖\n"
#                          "Команды:\n"
#                          "/add <текст> — добавить задачу\n"
#                          "/list — показать список\n"
#                          "/done <номер> — отметить выполненной")
#
# # /add
# @dp.message(Command("add"))
# async def cmd_add(message: Message):
#     user_id = message.from_user.id
#     text = message.text.replace("/add", "").strip()
#
#     if not text:
#         await message.answer("Напиши задачу после команды. Например:\n"
#                              "/add Выучить Python")
#         return
#
#     if user_id not in tasks:
#         tasks[user_id] = []
#
#     tasks[user_id].append([text, False])
#     await message.answer(f"✅ Задача добавлена: {text}")
#
# # /list
# @dp.message(Command("list"))
# async def cmd_list(message: Message):
#     user_id = message.from_user.id
#     if user_id not in tasks or len(tasks[user_id]) == 0:
#         await message.answer("У тебя пока нет задач 🙃")
#         return

    # text = "📋 Твои задачи:\n\n"
    # for i, (task, done) in enumerate(tasks[user_id], start=1):
    #     status = "✔️" if done else "❌"
    #     text += f"{i}. {task} [{status}]\n"
    #
    # await message.answer(text)

# /done
# @dp.message(Command("done"))
# async def cmd_done(message: Message):
#     user_id = message.from_user.id
#     if user_id not in tasks or len(tasks[user_id]) == 0:
#         await message.answer("Нет задач для выполнения.")
#         return
#
#     try:
#         num = int(message.text.replace("/done", "").strip())
#     except ValueError:
#         await message.answer("Напиши номер задачи. Например:\n/done 2")
#         return
#
#     if 1 <= num <= len(tasks[user_id]):
#         tasks[user_id][num-1][1] = True
#         await message.answer(f"🎉 Задача №{num} выполнена!")
#     else:
#         await message.answer("Нет такой задачи.")
#
# # запуск
# async def main():
#     await dp.start_polling(bot)
#
# if __name__ == "__main__":
#     asyncio.run(main())




# import asyncio
# from aiogram import Bot, Dispatcher, Router, types, F
# from aiogram.filters import Command
# from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
#
# API_TOKEN = "8358839342:AAFhItCJsgPmmMII9C7MxIThuqw11zcebWw"
#
# router = Router()
#
# # --- ВОПРОСЫ НА РУССКОМ ---
# QUESTIONS = [
#     {
#         "q": "Столицей Кыргызстана является ...?",
#         "options": ["Бишкек", "Ош", "Талас", "Нарын"],
#         "correct": 0
#     },
#     {
#         "q": "Сколько дней в неделе?",
#         "options": ["5", "6", "7", "8"],
#         "correct": 2
#     },
#     {
#         "q": "5*8",
#         "options": ["67", "40", "93", "12"],
#         "correct": 1
#     },
#     {
#         "q": "73+23",
#         "options": ["35", "87", "96", "26"],
#         "correct": 2
#     }
# ]
#
# # user_id -> индекс текущего вопроса
# progress: dict[int, int] = {}
#
# def make_keyboard(opts: list[str]) -> InlineKeyboardMarkup:
#     return InlineKeyboardMarkup(inline_keyboard=[
#         [InlineKeyboardButton(text=opt, callback_data=f"ans:{i}")]
#         for i, opt in enumerate(opts)
#     ])
#
# @router.message(Command("start"))
# async def cmd_start(message: types.Message):
#     progress[message.from_user.id] = 0
#     await message.answer("Добро пожаловать в викторину! 🎯")
#     await send_question(message.from_user.id, message)
#
# async def send_question(user_id: int, message: types.Message):
#     idx = progress.get(user_id, 0)
#     if idx >= len(QUESTIONS):
#         await message.answer("Викторина завершена! ✅ Отправь /start, чтобы начать заново.")
#         return
#     q = QUESTIONS[idx]
#     await message.answer(q["q"], reply_markup=make_keyboard(q["options"]))
#
# @router.callback_query(F.data.startswith("ans:"))
# async def on_answer(callback: types.CallbackQuery):
#     user_id = callback.from_user.id
#     idx = progress.get(user_id, 0)
#     q = QUESTIONS[idx]
#     chosen = int(callback.data.split(":")[1])
#
#     if chosen == q["correct"]:
#         await callback.message.answer("✅ Правильно!")
#     else:
#         await callback.message.answer(
#             f"❌ Неправильно. Верный ответ: {q['options'][q['correct']]}"
#         )
#
#     progress[user_id] = idx + 1
#     await callback.answer()
#     await send_question(user_id, callback.message)
#
# async def main():
#     bot = Bot(API_TOKEN)
#     dp = Dispatcher()
#     dp.include_router(router)
#     print("Бот запущен. Ожидаю сообщения…")
#     await dp.start_polling(bot, allowed_updates=dp.resolve_used_update_types())
#
# if __name__ == "__main__":
#     asyncio.run(main())


# import asyncio
# from aiogram import Bot, Dispatcher, Router, types
# from aiogram.filters import Command
#
# API_TOKEN = "8463704009:AAEtO2w-7oJv1iDPGQXzFEJFakrWrL-YFD8"
#
# router = Router()
#
#
# notes: dict[int, list[str]] = {}
#
# @router.message(Command("start"))
# async def cmd_start(message: types.Message):
#     await message.answer(
#         "Привет! Я бот для заметок 📝\n\n"
#         "Команды:\n"
#         "/add <текст> — добавить заметку\n"
#         "/list — показать все заметки\n"
#         "/clear — удалить все заметки"
#     )
#
# @router.message(Command("add"))
# async def cmd_add(message: types.Message):
#     user_id = message.from_user.id
#     text = message.text.replace("/add", "").strip()
#
#     if not text:
#         await message.answer("❗️ Напиши заметку после команды.\nПример: /add купить хлеб", parse_mode="Markdown")
#         return
#
#     if user_id not in notes:
#         notes[user_id] = []
#     notes[user_id].append(text)
#
#     await message.answer(f"✅ Заметка добавлена. Всего: {len(notes[user_id])}")
#
# @router.message(Command("list"))
# async def cmd_list(message: types.Message):
#     user_id = message.from_user.id
#     user_notes = notes.get(user_id, [])
#
#     if not user_notes:
#         await message.answer("📭 У тебя пока нет заметок.")
#         return
#
#     text = "\n".join([f"{i+1}. {n}" for i, n in enumerate(user_notes)])
#     await message.answer(f"📒 Твои заметки:\n\n{text}")
#
# @router.message(Command("clear"))
# async def cmd_clear(message: types.Message):
#     user_id = message.from_user.id
#     notes[user_id] = []
#     await message.answer("🗑 Все заметки удалены.")
#
# async def main():
#     bot = Bot(API_TOKEN)
#     dp = Dispatcher()
#     dp.include_router(router)
#     print("Notes bot запущен…")
#     await dp.start_polling(bot)
#
# if __name__ == "__main__":
#     asyncio.run(main())



















