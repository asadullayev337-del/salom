import telebot
from telebot.types import ReplyKeyboardMarkup, KeyboardButton


bot = telebot.TeleBot('8326362749:AAES-5_WzEdFPmObtxnHR4v4KLUDPMy5qG0')

def main_menu():
    markup = ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add(KeyboardButton("📥 Qabulga yozilish"), KeyboardButton("📚 Kurslar"))
    markup.add(KeyboardButton("🗣 Til kurslari"), KeyboardButton("🧮 Abituriyentlar uchun"))
    markup.add(KeyboardButton("💻 Tezkor kurslar (1–2 oy)"), KeyboardButton("🏫 Markaz haqida"))
    markup.add(KeyboardButton("🎁 Bonuslar"), KeyboardButton("📞 Aloqa"))
    markup.add(KeyboardButton("📍 Manzil"))
    return markup

@bot.message_handler(commands=['start'])
def start(message):
    name = (message.from_user.first_name or "").strip()
    bot.send_message(
        message.chat.id,
        f"Assalomu alaykum, {name}! Elegant o‘quv markazi botiga xush kelibsiz!",
        reply_markup=main_menu()
    )

@bot.message_handler(func=lambda m: m.text == "📥 Qabulga yozilish")
def qabul_start(message):
    markup = ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add(KeyboardButton("⬅️ Orqaga"))
    msg = bot.send_message(message.chat.id, "Ismingizni yuboring:", reply_markup=markup)
    bot.register_next_step_handler(msg, qabul_get_name)

def qabul_get_name(message):
    if message.text == "⬅️ Orqaga":
        bot.send_message(message.chat.id, "Asosiy menyu", reply_markup=main_menu())
        return
    name = message.text.strip()
    markup = ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add(KeyboardButton("📱 Telefon raqamni ulashish", request_contact=True))
    markup.add(KeyboardButton("⬅️ Orqaga"))
    msg = bot.send_message(message.chat.id, f"Rahmat, {name}! Endi telefon raqamingizni yuboring:", reply_markup=markup)
    bot.register_next_step_handler(msg, qabul_get_phone, name=name)

def qabul_get_phone(message, name):
    if message.text == "⬅️ Orqaga":
        bot.send_message(message.chat.id, "Asosiy menyu", reply_markup=main_menu())
        return
    if not message.contact:
        msg = bot.send_message(message.chat.id, "Iltimos, tugma orqali raqam yuboring.")
        bot.register_next_step_handler(msg, qabul_get_phone, name=name)
        return
    phone = message.contact.phone_number
    markup = ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add(KeyboardButton("Uy hamshirasi"), KeyboardButton("Tikuvchilik"))
    markup.add(KeyboardButton("Kompyuter operatori"), KeyboardButton("Karvitsar"))
    markup.add(KeyboardButton("Sartaroshlik"), KeyboardButton("Massaj"))
    markup.add(KeyboardButton("Pazandachilik"))
    markup.add(KeyboardButton("⬅️ Orqaga"))
    msg = bot.send_message(message.chat.id, "Ajoyib! Endi yo‘nalishni tanlang:", reply_markup=markup)
    bot.register_next_step_handler(msg, qabul_finish, name=name, phone=phone)

def qabul_finish(message, name, phone):
    if message.text == "⬅️ Orqaga":
        bot.send_message(message.chat.id, "Asosiy menyu", reply_markup=main_menu())
        return
    kurs = message.text.strip()
    bot.send_message(
        message.chat.id,
        f"📩 Arizangiz qabul qilindi!\n\n"
        f"👤 Ism: {name}\n"
        f"📱 Tel: {phone}\n"
        f"📘 Kurs: {kurs}\n\n"
        f"Operator tez orada siz bilan bog‘lanadi 😊",
        reply_markup=main_menu()
    )

@bot.message_handler(func=lambda m: m.text == "📚 Kurslar")
def kurslar(message):
    bot.send_message(
        message.chat.id,
        "Elegant o‘quv markazidagi asosiy kurslar:\n\n"
        "• Uy hamshirasi — 600 000 so‘mdan\n"
        "• Tikuvchilik — 600 000 so‘mdan\n"
        "• Kompyuter operatori — 600 000 so‘mdan\n"
        "• Karvitsar — 600 000 so‘mdan\n"
        "• Ayollar sarchashtligi — 600 000 so‘mdan\n"
        "• Professional massaj — 600 000 so‘mdan\n"
        "• Pazandachilik — 600 000 so‘mdan",
        reply_markup=main_menu()
    )
@bot.message_handler(func=lambda m: m.text == "🧮 Abituriyentlar uchun")
def abit(message):
    bot.send_message(
        message.chat.id,
        "Abituriyentlar uchun kurslar:\n\n"
        "📐 Matematika — 400 000 so‘mdan\n"
        "🧪 Kimyo — 400 000 so‘mdan\n"
        "🧬 Biologiya — 400 000 so‘mdan\n"
        "📚 Ona tili va adabiyot — 400 000 so‘mdan",
        reply_markup=main_menu()
    )

@bot.message_handler(func=lambda m: m.text == "🗣 Til kurslari")
def tili(message):
    bot.send_message(
        message.chat.id,
        "Til kurslari:\n\n"
        "🇬🇧 Ingliz tili — 400 000 dan\n"
        "🇰🇷 Koreys tili — 400 000 dan\n"
        "🇹🇷 Turk tili — 400 000 dan\n"
        "🇷🇺 Rus tili — 400 000 dan\n"
        "CEFR — 500 000 dan\n"
        "IELTS — 600 000 dan",
        reply_markup=main_menu()
    )

@bot.message_handler(func=lambda m: m.text == "💻 Tezkor kurslar (1–2 oy)")
def tezkor(message):
    bot.send_message(
        message.chat.id,
        "1–2 oylik tezkor kurslar narxlari 600 000 so‘mdan:\n\n"
        "• Uy hamshirasi\n"
        "• Tikuvchilik\n"
        "• Kompyuter operatori\n"
        "• Karvitsar\n"
        "• Ayollar sarchashtligi\n"
        "• Professional massaj\n"
        "• Pazandachilik",
        reply_markup=main_menu()
    )

@bot.message_handler(func=lambda m: m.text == "🏫 Markaz haqida")
def markaz_haqida(message):
    bot.send_message(
        message.chat.id,
        "Elegant o‘quv markazi — amaliy va nazariy bilimlarni kuchli ustozlar bilan taklif etadi.",
        reply_markup=main_menu()
    )

@bot.message_handler(func=lambda m: m.text == "🎁 Bonuslar")
def bonuslar(message):
    bot.send_message(
        message.chat.id,
        "Bonuslar: birinchi dars bepul, do‘st taklif qilganga chegirma, sertifikat.",
        reply_markup=main_menu()
    )

@bot.message_handler(func=lambda m: m.text == "📞 Aloqa")
def aloqa(message):
    bot.send_message(
        message.chat.id,
        "Aloqa: +998 XX XXX XX XX\nIsh vaqti: 09:00–18:00",
        reply_markup=main_menu()
    )

@bot.message_handler(func=lambda m: m.text == "📍 Manzil")
def manzil(message):
    bot.send_message(
        message.chat.id,
        "Manzil: Elegant o‘quv markazi, shahar markazi.",
        reply_markup=main_menu()
    )

bot.infinity_polling(none_stop=True)