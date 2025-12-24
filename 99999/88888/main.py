import logging
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

# Конфигурация бота
BOT_TOKEN = "7632678711:AAE3cYBT1hwu3FsCjZEPLjU8qLRNuWF4_DI"

# Настройка логирования
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# База данных телефонов
PHONES_DB = {
    "Apple": {
        "iPhone 15 Pro": {
            "price": "999$",
            "specs": {
                "Дисплей": "6.1\" Super Retina XDR, 120Hz",
                "Процессор": "A17 Pro, 3nm",
                "Память": "128GB/256GB/512GB/1TB",
                "Камеры": "48MP + 12MP + 12MP",
                "Батарея": "3274 mAh, до 23ч видео",
                "Особенности": "Titanium корпус, USB-C, 5G"
            }
        },
        "iPhone 14": {
            "price": "699$",
            "specs": {
                "Дисплей": "6.1\" Super Retina XDR",
                "Процессор": "A15 Bionic",
                "Память": "128GB/256GB/512GB",
                "Камеры": "12MP + 12MP",
                "Батарея": "3279 mAh, до 20ч видео",
                "Особенности": "Ceramic Shield, 5G"
            }
        },
        "iPhone SE (2022)": {
            "price": "429$",
            "specs": {
                "Дисплей": "4.7\" Retina HD",
                "Процессор": "A15 Bionic",
                "Память": "64GB/128GB/256GB",
                "Камеры": "12MP",
                "Батарея": "2018 mAh, до 15ч видео",
                "Особенности": "Touch ID, компактный"
            }
        },
        "iPhone 13 mini": {
            "price": "599$",
            "specs": {
                "Дисплей": "5.4\" Super Retina XDR",
                "Процессор": "A15 Bionic",
                "Память": "128GB/256GB/512GB",
                "Камеры": "12MP + 12MP",
                "Батарея": "2406 mAh, до 17ч видео",
                "Особенности": "Компактный флагман"
            }
        },
        "iPhone 12 Pro Max": {
            "price": "799$",
            "specs": {
                "Дисплей": "6.7\" Super Retina XDR",
                "Процессор": "A14 Bionic",
                "Память": "128GB/256GB/512GB",
                "Камеры": "12MP + 12MP + 12MP + LiDAR",
                "Батарея": "3687 mAh, до 20ч видео",
                "Особенности": "Ceramic Shield, 5G"
            }
        },
        "iPhone 11": {
            "price": "499$",
            "specs": {
                "Дисплей": "6.1\" Liquid Retina HD",
                "Процессор": "A13 Bionic",
                "Память": "64GB/128GB/256GB",
                "Камеры": "12MP + 12MP",
                "Батарея": "3110 mAh, до 17ч видео",
                "Особенности": "Face ID, отличная камера"
            }
        }
    },
    "Samsung": {
        "Galaxy S23 Ultra": {
            "price": "1199$",
            "specs": {
                "Дисплей": "6.8\" Dynamic AMOLED 2X, 120Hz",
                "Процессор": "Snapdragon 8 Gen 2",
                "Память": "12GB RAM, 256GB/512GB/1TB",
                "Камеры": "200MP + 12MP + 10MP + 10MP",
                "Батарея": "5000 mAh, 45W зарядка",
                "Особенности": "S Pen, 8K видео"
            }
        },
        "Galaxy Z Fold5": {
            "price": "1799$",
            "specs": {
                "Дисплей": "7.6\" складной + 6.2\" внешний",
                "Процессор": "Snapdragon 8 Gen 2",
                "Память": "12GB RAM, 256GB/512GB/1TB",
                "Камеры": "50MP + 12MP + 10MP",
                "Батарея": "4400 mAh, 25W зарядка",
                "Особенности": "Складной дисплей, S Pen"
            }
        },
        "Galaxy A54": {
            "price": "449$",
            "specs": {
                "Дисплей": "6.4\" Super AMOLED, 120Hz",
                "Процессор": "Exynos 1380",
                "Память": "8GB RAM, 128GB/256GB",
                "Камеры": "50MP + 12MP + 5MP",
                "Батарея": "5000 mAh, 25W зарядка",
                "Особенности": "IP67, stereo speakers"
            }
        },
        "Galaxy S23+": {
            "price": "999$",
            "specs": {
                "Дисплей": "6.6\" Dynamic AMOLED 2X, 120Hz",
                "Процессор": "Snapdragon 8 Gen 2",
                "Память": "8GB RAM, 256GB/512GB",
                "Камеры": "50MP + 12MP + 10MP",
                "Батарея": "4700 mAh, 45W зарядка",
                "Особенности": "Armor Aluminum 2.0"
            }
        },
        "Galaxy Z Flip5": {
            "price": "999$",
            "specs": {
                "Дисплей": "6.7\" складной + 3.4\" внешний",
                "Процессор": "Snapdragon 8 Gen 2",
                "Память": "8GB RAM, 256GB/512GB",
                "Камеры": "12MP + 12MP",
                "Батарея": "3700 mAh, 25W зарядка",
                "Особенности": "Компактный складной"
            }
        },
        "Galaxy S21 FE": {
            "price": "599$",
            "specs": {
                "Дисплей": "6.4\" Dynamic AMOLED 2X, 120Hz",
                "Процессор": "Exynos 2100",
                "Память": "6GB/8GB RAM, 128GB/256GB",
                "Камеры": "12MP + 12MP + 8MP",
                "Батарея": "4500 mAh, 25W зарядка",
                "Особенности": "Флагманский опыт за меньше"
            }
        }
    },
    "Xiaomi": {
        "Xiaomi 13 Pro": {
            "price": "999$",
            "specs": {
                "Дисплей": "6.73\" AMOLED, 120Hz LTPO",
                "Процессор": "Snapdragon 8 Gen 2",
                "Память": "12GB RAM, 256GB/512GB",
                "Камеры": "50MP (1-inch) + 50MP + 50MP",
                "Батарея": "4820 mAh, 120W зарядка",
                "Особенности": "Leica камеры, IP68"
            }
        },
        "Redmi Note 12 Pro+": {
            "price": "349$",
            "specs": {
                "Дисплей": "6.67\" AMOLED, 120Hz",
                "Процессор": "Dimensity 1080",
                "Память": "8GB/12GB RAM, 256GB",
                "Камеры": "200MP + 8MP + 2MP",
                "Батарея": "5000 mAh, 120W зарядка",
                "Особенности": "Стекло Gorilla Glass 5"
            }
        },
        "POCO F5 Pro": {
            "price": "499$",
            "specs": {
                "Дисплей": "6.67\" AMOLED, 120Hz",
                "Процессор": "Snapdragon 8+ Gen 1",
                "Память": "12GB RAM, 256GB/512GB",
                "Камеры": "64MP + 8MP + 2MP",
                "Батарея": "5160 mAh, 67W зарядка",
                "Особенности": "Лучшее соотношение цена/качество"
            }
        },
        "Xiaomi 12T": {
            "price": "599$",
            "specs": {
                "Дисплей": "6.67\" AMOLED, 120Hz",
                "Процессор": "Dimensity 8100-Ultra",
                "Память": "8GB RAM, 128GB/256GB",
                "Камеры": "108MP + 8MP + 2MP",
                "Батарея": "5000 mAh, 120W зарядка",
                "Особенности": "Быстрая зарядка"
            }
        },
        "Redmi K60 Ultra": {
            "price": "649$",
            "specs": {
                "Дисплей": "6.67\" AMOLED, 144Hz",
                "Процессор": "Dimensity 9200+",
                "Память": "12GB/16GB RAM, 256GB/512GB/1TB",
                "Камеры": "50MP + 8MP + 2MP",
                "Батарея": "5000 mAh, 120W зарядка",
                "Особенности": "IP68, мощный чипсет"
            }
        },
        "Black Shark 5 Pro": {
            "price": "799$",
            "specs": {
                "Дисплей": "6.67\" AMOLED, 144Hz",
                "Процессор": "Snapdragon 8 Gen 1",
                "Память": "16GB RAM, 512GB",
                "Камеры": "108MP + 13MP + 5MP",
                "Батарея": "4650 mAh, 120W зарядка",
                "Особенности": "Игровой телефон, триггеры"
            }
        }
    },
    "OnePlus": {
        "OnePlus 11": {
            "price": "799$",
            "specs": {
                "Дисплей": "6.7\" AMOLED, 120Hz LTPO",
                "Процессор": "Snapdragon 8 Gen 2",
                "Память": "12GB/16GB RAM, 256GB/512GB",
                "Камеры": "50MP + 48MP + 32MP",
                "Батарея": "5000 mAh, 100W зарядка",
                "Особенности": "Hasselblad камеры, Alert Slider"
            }
        },
        "OnePlus Nord 3": {
            "price": "449$",
            "specs": {
                "Дисплей": "6.74\" AMOLED, 120Hz",
                "Процессор": "Dimensity 9000",
                "Память": "8GB/16GB RAM, 128GB/256GB",
                "Камеры": "50MP + 8MP + 2MP",
                "Батарея": "5000 mAh, 80W зарядка",
                "Особенности": "Флагманский чипсет в среднем сегменте"
            }
        },
        "OnePlus 10T": {
            "price": "649$",
            "specs": {
                "Дисплей": "6.7\" AMOLED, 120Hz",
                "Процессор": "Snapdragon 8+ Gen 1",
                "Память": "8GB/12GB/16GB RAM, 128GB/256GB",
                "Камеры": "50MP + 8MP + 2MP",
                "Батарея": "4800 mAh, 150W зарядка",
                "Особенности": "Сверхбыстрая зарядка"
            }
        },
        "OnePlus 9 Pro": {
            "price": "699$",
            "specs": {
                "Дисплей": "6.7\" AMOLED, 120Hz LTPO",
                "Процессор": "Snapdragon 888",
                "Память": "8GB/12GB RAM, 128GB/256GB",
                "Камеры": "48MP + 50MP + 8MP + 2MP",
                "Батарея": "4500 mAh, 65W зарядка",
                "Особенности": "Hasselblad камеры, IP68"
            }
        },
        "OnePlus 8T": {
            "price": "499$",
            "specs": {
                "Дисплей": "6.55\" AMOLED, 120Hz",
                "Процессор": "Snapdragon 865",
                "Память": "8GB/12GB RAM, 128GB/256GB",
                "Камеры": "48MP + 16MP + 5MP + 2MP",
                "Батарея": "4500 mAh, 65W зарядка",
                "Особенности": "Отличный экран"
            }
        },
        "OnePlus Nord CE 3": {
            "price": "349$",
            "specs": {
                "Дисплей": "6.7\" AMOLED, 120Hz",
                "Процессор": "Snapdragon 782G",
                "Память": "8GB/12GB RAM, 128GB/256GB",
                "Камеры": "50MP + 8MP + 2MP",
                "Батарея": "5000 mAh, 80W зарядка",
                "Особенности": "Тонкий и легкий"
            }
        }
    },
    "Google": {
        "Pixel 8 Pro": {
            "price": "999$",
            "specs": {
                "Дисплей": "6.7\" OLED, 120Hz LTPO",
                "Процессор": "Google Tensor G3",
                "Память": "12GB RAM, 128GB/256GB/512GB",
                "Камеры": "50MP + 48MP + 48MP",
                "Батарея": "5050 mAh, 30W зарядка",
                "Особенности": "Лучшая камера, 7 лет обновлений"
            }
        },
        "Pixel 7a": {
            "price": "499$",
            "specs": {
                "Дисплей": "6.1\" OLED, 90Hz",
                "Процессор": "Google Tensor G2",
                "Память": "8GB RAM, 128GB",
                "Камеры": "64MP + 13MP",
                "Батарея": "4385 mAh, 18W зарядка",
                "Особенности": "Флагманская камера в среднем сегменте"
            }
        },
        "Pixel Fold": {
            "price": "1799$",
            "specs": {
                "Дисплей": "7.6\" складной + 5.8\" внешний",
                "Процессор": "Google Tensor G2",
                "Память": "12GB RAM, 256GB/512GB",
                "Камеры": "48MP + 10.8MP + 10.8MP",
                "Батарея": "4821 mAh, 30W зарядка",
                "Особенности": "Первый складной от Google"
            }
        },
        "Pixel 6 Pro": {
            "price": "599$",
            "specs": {
                "Дисплей": "6.7\" OLED, 120Hz LTPO",
                "Процессор": "Google Tensor G1",
                "Память": "12GB RAM, 128GB/256GB/512GB",
                "Камеры": "50MP + 48MP + 12MP",
                "Батарея": "5003 mAh, 30W зарядка",
                "Особенности": "Уникальный дизайн"
            }
        },
        "Pixel 5": {
            "price": "399$",
            "specs": {
                "Дисплей": "6.0\" OLED, 90Hz",
                "Процессор": "Snapdragon 765G",
                "Память": "8GB RAM, 128GB",
                "Камеры": "12.2MP + 16MP",
                "Батарея": "4080 mAh, 18W зарядка",
                "Особенности": "Компактный, легкий"
            }
        },
        "Pixel 4a": {
            "price": "349$",
            "specs": {
                "Дисплей": "5.81\" OLED",
                "Процессор": "Snapdragon 730G",
                "Память": "6GB RAM, 128GB",
                "Камеры": "12.2MP",
                "Батарея": "3140 mAh, 18W зарядка",
                "Особенности": "Лучший бюджетный Pixel"
            }
        }
    },
    "Realme": {
        "Realme GT 5": {
            "price": "599$",
            "specs": {
                "Дисплей": "6.74\" AMOLED, 144Hz",
                "Процессор": "Snapdragon 8 Gen 2",
                "Память": "16GB RAM, 1TB",
                "Камеры": "50MP + 8MP + 2MP",
                "Батарея": "5240 mAh, 240W зарядка",
                "Особенности": "Самая быстрая зарядка"
            }
        },
        "Realme 11 Pro+": {
            "price": "399$",
            "specs": {
                "Дисплей": "6.7\" AMOLED, 120Hz",
                "Процессор": "Dimensity 7050",
                "Память": "8GB/12GB RAM, 256GB/512GB/1TB",
                "Камеры": "200MP + 8MP + 2MP",
                "Батарея": "5000 mAh, 100W зарядка",
                "Особенности": "200MP камера"
            }
        },
        "Realme C55": {
            "price": "199$",
            "specs": {
                "Дисплей": "6.72\" IPS LCD, 90Hz",
                "Процессор": "Helio G88",
                "Память": "6GB/8GB RAM, 128GB/256GB",
                "Камеры": "64MP + 2MP",
                "Батарея": "5000 mAh, 33W зарядка",
                "Особенности": "Бюджетный с быстрой зарядкой"
            }
        },
        "Realme GT Neo 3": {
            "price": "449$",
            "specs": {
                "Дисплей": "6.7\" AMOLED, 120Hz",
                "Процессор": "Dimensity 8100",
                "Память": "8GB/12GB RAM, 128GB/256GB",
                "Камеры": "50MP + 8MP + 2MP",
                "Батарея": "5000 mAh, 80W зарядка",
                "Особенности": "150W зарядка в версии с 4500 mAh"
            }
        },
        "Realme 10 Pro": {
            "price": "299$",
            "specs": {
                "Дисплей": "6.72\" IPS LCD, 120Hz",
                "Процессор": "Snapdragon 695",
                "Память": "8GB RAM, 128GB/256GB",
                "Камеры": "108MP + 2MP",
                "Батарея": "5000 mAh, 33W зарядка",
                "Особенности": "108MP камера в бюджетнике"
            }
        },
        "Realme Narzo 50 Pro": {
            "price": "249$",
            "specs": {
                "Дисплей": "6.4\" AMOLED, 90Hz",
                "Процессор": "Dimensity 920",
                "Память": "6GB/8GB RAM, 128GB/256GB",
                "Камеры": "48MP + 8MP + 2MP",
                "Батарея": "5000 mAh, 33W зарядка",
                "Особенности": "AMOLED в бюджетнике"
            }
        }
    }
}

async def show_brands_menu(update: Update):
    """Показывает меню с брендами"""
    keyboard = [
        [InlineKeyboardButton("Apple", callback_data='brand_Apple')],
        [InlineKeyboardButton("Samsung", callback_data='brand_Samsung')],
        [InlineKeyboardButton("Xiaomi", callback_data='brand_Xiaomi')],
        [InlineKeyboardButton("OnePlus", callback_data='brand_OnePlus')],
        [InlineKeyboardButton("Google", callback_data='brand_Google')],
        [InlineKeyboardButton("Realme", callback_data='brand_Realme')],
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)

    if update.message:  # Если команда /start
        await update.message.reply_text('📱 Выберите бренд телефона:', reply_markup=reply_markup)
    else:  # Если callback (нажатие кнопки)
        await update.callback_query.edit_message_text(
            text='📱 Выберите бренд телефона:',
            reply_markup=reply_markup
        )

async def show_models_menu(update: Update, brand: str):
    """Показывает меню с моделями выбранного бренда"""
    models = PHONES_DB.get(brand, {})

    keyboard = []
    for model in models:
        keyboard.append([InlineKeyboardButton(model, callback_data=f'model_{brand}_{model}')])

    keyboard.append([InlineKeyboardButton("← Назад к брендам", callback_data='back_to_brands')])

    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.callback_query.edit_message_text(
        text=f"Выберите модель {brand}:",
        reply_markup=reply_markup
    )

async def show_phone_details(update: Update, brand: str, model: str):
    """Показывает характеристики телефона"""
    phone = PHONES_DB[brand][model]
    
    # Формируем текст с характеристиками
    text = f"📱 <b>{brand} {model}</b>\n"
    text += f"💵 <b>Цена:</b> {phone['price']}\n\n"
    text += "📝 <b>Характеристики:</b>\n"
    
    for spec, value in phone['specs'].items():
        text += f"• <b>{spec}:</b> {value}\n"

    keyboard = [
        [InlineKeyboardButton("← Назад к моделям", callback_data=f'brand_{brand}')],
        [InlineKeyboardButton("↩ Назад к брендам", callback_data='back_to_brands')]
    ]

    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.callback_query.edit_message_text(
        text=text,
        reply_markup=reply_markup,
        parse_mode='HTML'
    )

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Обработка команды /start"""
    await show_brands_menu(update)

async def button(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Обработчик нажатий на кнопки"""
    query = update.callback_query
    await query.answer()

    data = query.data

    if data.startswith('brand_'):
        brand = data.split('_')[1]
        await show_models_menu(update, brand)

    elif data == 'back_to_brands':
        await show_brands_menu(update)

    elif data.startswith('model_'):
        _, brand, model = data.split('_')
        await show_phone_details(update, brand, model)

def main() -> None:
    """Запуск бота"""
    application = Application.builder().token(BOT_TOKEN).build()

    application.add_handler(CommandHandler('start', start))
    application.add_handler(CallbackQueryHandler(button))

    logger.info("Бот запущен...")
    application.run_polling()

if __name__ == '__main__':
    main()