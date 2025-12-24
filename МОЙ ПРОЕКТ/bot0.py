# 8046353897:AAGglsx3BlnMRdAqrlYDW9WarXfwae8Fdls

#!/usr/bin/env python
# -- coding: utf-8 --

from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import Updater, CommandHandler, MessageHandler, Filters, CallbackContext
import logging

# Настройка логирования
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO
)
logger = logging.getLogger(__name__)

# Токен вашего бота
TOKEN = "8046353897:AAGglsx3BlnMRdAqrlYDW9WarXfwae8Fdls"

# База знаний по IT
IT_KNOWLEDGE_BASE = {
    "программирование": "Программирование - процесс создания компьютерных программ.\nОсновные языки: Python, Java, JavaScript, C++, C#.",
    "python": "Python - высокоуровневый язык программирования общего назначения.\nОсобенности: простота, читаемость, большое сообщество.",
    "javascript": "JavaScript - язык программирования для веб-разработки.\nИспользуется для создания интерактивных веб-страниц.",
    "базы данных": "База данных - организованный набор данных.\nПопулярные СУБД: MySQL, PostgreSQL, MongoDB, Oracle.",
    "алгоритмы": "Алгоритм - последовательность шагов для решения задачи.\nВажные алгоритмы: сортировки, поиска, графовые алгоритмы.",
    "html": "HTML - язык разметки для создания веб-страниц.\nОснова веб-разработки вместе с CSS и JavaScript.",
    "css": "CSS - язык стилей для оформления HTML-документов.\nПозволяет задавать цвета, шрифты, расположение элементов.",
    "git": "Git - система контроля версий.\nОсновные команды: git init, git add, git commit, git push, git pull.",
    "docker": "Docker - платформа для контейнеризации приложений.\nПозволяет упаковывать приложения в контейнеры для переносимости.",
    "машинное обучение": "Машинное обучение - раздел ИИ, изучающий алгоритмы, которые обучаются на данных.\nПопулярные библиотеки: TensorFlow, PyTorch, scikit-learn.",
}

# Команда /start
def start(update: Update, context: CallbackContext) -> None:
    user = update.effective_user
    # Создаем клавиатуру с популярными IT-темами
    reply_keyboard = [["Программирование", "Python", "JavaScript"], 
                    ["Базы данных", "Алгоритмы", "Git"]]
    
    update.message.reply_markdown_v2(
        fr'Привет {user.mention_markdown_v2()}\! Я IT\-эксперт бот\. '
        'Спроси меня о чём\-нибудь из мира IT\.',
        reply_markup=ReplyKeyboardMarkup(
            reply_keyboard, resize_keyboard=True, one_time_keyboard=True
        )
    )

# Команда /help
def help_command(update: Update, context: CallbackContext) -> None:
    help_text = """
Я могу ответить на вопросы по следующим IT-темам:
- Программирование
- Python
- JavaScript
- HTML/CSS
- Базы данных
- Алгоритмы
- Git
- Docker
- Машинное обучение

Просто напиши мне название темы или вопрос.
"""
    update.message.reply_text(help_text)

# Обработка текстовых сообщений
def handle_message(update: Update, context: CallbackContext) -> None:
    text = update.message.text.lower()
    response = "Извините, я не знаю ответа на этот вопрос. Попробуйте спросить о другом аспекте IT."
    
    # Проверяем все возможные ключи
    for keyword in IT_KNOWLEDGE_BASE:
        if keyword in text:
            response = IT_KNOWLEDGE_BASE[keyword]
            break
    
    # Специальные случаи
    if "как начать программировать" in text:
        response = "Начните с основ алгоритмов и выберите язык (Python хорош для новичков). Практикуйтесь ежедневно!"
    elif "лучший язык программирования" in text:
        response = "Лучший язык зависит от задачи. Python - для начинающих и Data Science, JavaScript - для веба, Java/C# - для enterprise."
    elif "что изучать в it" in text:
        response = "Советую: 1) Основы программирования 2) Алгоритмы 3) Git 4) Базы данных 5) Фреймворки по вашему направлению."
    
    update.message.reply_text(response)

def main() -> None:
    updater = Updater(TOKEN)
    dispatcher = updater.dispatcher

    # Регистрация обработчиков
    dispatcher.add_handler(CommandHandler("start", start))
    dispatcher.add_handler(CommandHandler("help", help_command))
    dispatcher.add_handler(MessageHandler(Filters.text & ~Filters.command, handle_message))

    updater.start_polling()
    updater.idle()

if __name__ == '__main__':
    main()