# import telebot
# import json
# from telebot import types


# bot = telebot.TeleBot("7770274854:AAHsuNNru_2t6PMQDEzWV0ExFeij05OJUIc")
# data = {}


# @bot.message_handler(commands=['start'])
# def start(message):
#     w = types.ReplyKeyboardMarkup(resize_keyboard=True)
#     w.add("О боте", "Пройти опрос", "Команды")
#     bot.send_message(
#         message.chat.id,
#         f"Привет {message.from_user.first_name}",
#         reply_markup=w
#     )


# @bot.message_handler(func=lambda m: m.text == "О боте")
# def about(message):
#     bot.send_message(
#         message.chat.id,
#         "Я учебный бот созданный студентом    ????    на Python"
#     )


# @bot.message_handler(func=lambda m: m.text == "Команды")
# def commands(message):
#     bot.send_message(
#         message.chat.id,
#         "/start\n/help\n/whoami\n/survey"
#     )


# @bot.message_handler(commands=['whoami'])
# def whoami(message):
#     u = message.from_user
#     bot.send_message(
#         message.chat.id,
#         f"ID: {u.id}\nИмя: {u.first_name}\nUsername: @{u.username}"
#     )


# @bot.callback_query_handler(func=lambda c: c.data == "hi")
# def callback(c):
#     bot.send_message(c.message.chat.id, "Привет от меня  😒")


# @bot.message_handler(func=lambda m: m.text == "Пройти опрос" or m.text == "/survey")
# def ask_name(message):
#     bot.send_message(message.chat.id, "Как тебя зовут >.<?")
#     bot.register_next_step_handler(message, ask_age)


# def ask_age(message):
#     data[message.chat.id] = {"name": message.text}
#     bot.send_message(message.chat.id, "Сколько тебе лет  UwU?")
#     bot.register_next_step_handler(message, ask_favorite)


# def ask_favorite(message):
#     data[message.chat.id]["age"] = message.text
#     bot.send_message(message.chat.id, "Какая твоя любимая книга или фильм  :D?")
#     bot.register_next_step_handler(message, finish)


# def finish(message):
#     data[message.chat.id]["favorite"] = message.text
#     d = data[message.chat.id]

#     bot.send_message(
#         message.chat.id,
#         f"Спасибо, {d['name']}. "
#         f"Тебе {d['age']} лет, и твоя любимая книга или фильм 😢😢😢😢😢😢 — {d['favorite']}."
#     )


#     with open("answers.json", "a", encoding="utf-8") as f:
#         f.write(
#             json.dumps(
#                 {"user_id": message.chat.id, **d},
#                 ensure_ascii=False
#             ) + "\n"
#         )

# bot.infinity_polling()






