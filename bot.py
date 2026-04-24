import telebot

TOKEN = "8785121167:AAEC78PvNXtWY7SmHmis1Qvq__5aLXkf7tU"
bot = telebot.TeleBot(TOKEN)

# ===== СТАРТ =====
@bot.message_handler(commands=['start'])
def start(message):
    markup = telebot.types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn1 = telebot.types.KeyboardButton("🌸 Букеты")
    btn2 = telebot.types.KeyboardButton("📦 Заказать")
    btn3 = telebot.types.KeyboardButton("📍 Контакты")

    markup.add(btn1, btn2, btn3)

    bot.send_message(
        message.chat.id,
        "Добро пожаловать в Цвентябрь 🌿\nЦветы с настроением и заботой\n\nВыберите действие:",
        reply_markup=markup
    )

# ===== БУКЕТЫ =====
@bot.message_handler(func=lambda message: message.text == "🌸 Букеты")
def bouquets(message):
    markup = telebot.types.InlineKeyboardMarkup()

    btn1 = telebot.types.InlineKeyboardButton("🌼 Букет мини", callback_data="buket1")
    btn2 = telebot.types.InlineKeyboardButton("🌹 Мини букет", callback_data="buket2")
    btn3 = telebot.types.InlineKeyboardButton("🌷 Букет с пионами", callback_data="buket3")

    markup.add(btn1)
    markup.add(btn2)
    markup.add(btn3)

    bot.send_message(
        message.chat.id,
        "Наши букеты Цвентябрь 💐\nВыберите:",
        reply_markup=markup
    )

# ===== CALLBACK =====
@bot.callback_query_handler(func=lambda call: True)
def callback(call):

    # БУКЕТ 1
    if call.data == "buket1":
        bot.send_photo(
            call.message.chat.id,
            open("buket1.jpg", "rb"),
            caption=
            "🌼 Букет мини\n\n"
            "Яркий, фактурный букет в тёплой гамме с весенним настроением.\n"
            "Сочетание ранункулюсов, тюльпанов и нарциссов создаёт живую композицию 🌿\n\n"
            "💰 Цена: 2990₽"
        )

    # БУКЕТ 2
    elif call.data == "buket2":
        bot.send_photo(
            call.message.chat.id,
            open("buket2.jpg", "rb"),
            caption=
            "🌹 Мини букет\n\n"
            "Минималистичный букет с анемонами в насыщенном красном оттенке.\n"
            "Воздушная композиция с ярким акцентом ❤️\n\n"
            "Состав:\n"
            "• Эвкалипт - 1 шт.\n"
            "• Прунус - 2 шт.\n"
            "• Анемоны - 5 шт.\n\n"
            "💰 Цена: 2990₽"
        )

    # БУКЕТ 3
    elif call.data == "buket3":
        bot.send_photo(
            call.message.chat.id,
            open("buket3.jpg", "rb"),
            caption=
            "🌷 Букет с пионами\n\n"
            "Нежный и выразительный букет с акцентом на цвет и форму 🌿\n\n"
            "Состав:\n"
            "• Дельфиниум - 2 шт.\n"
            "• Пион - 3 шт.\n"
            "• Роза - 3 шт.\n"
            "• Смородина - 1 ветка\n\n"
            "💰 Цена: 3990₽"
        )

# ===== ЗАКАЗ =====
@bot.message_handler(func=lambda message: message.text == "📦 Заказать")
def order(message):
    bot.send_message(
        message.chat.id,
        "Напиши, какой букет хочешь и адрес доставки 📍"
    )

# ===== КОНТАКТЫ =====
@bot.message_handler(func=lambda message: message.text == "📍 Контакты")
def contacts(message):
    bot.send_message(
        message.chat.id,
        "Цвентябрь 🌿\nКазань\nДоставка по городу 🚚"
    )

bot.polling()