from aiogram.types import ReplyKeyboardMarkup, KeyboardButton


btn=ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="🏫 oquv markazi haqida")],
    [KeyboardButton(text="📚 kurslar"),KeyboardButton(text="🧟‍mentonlar")],
    [KeyboardButton(text="📞 aloqa uchun raqam",request_contact=True),KeyboardButton(text="📌lokatsiyamiz")]


],resize_keyboard=True)

kurslar=ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="Robototexnika")],
    [KeyboardButton(text="Foundation")],
    [KeyboardButton(text="Frontend")],
    [KeyboardButton(text="Backend")],
    [KeyboardButton(text="Buxgalteriya")],
    [KeyboardButton(text="orqaga🔙")]
],resize_keyboard=True)

admin_kb=ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="📩habar yuborish"),KeyboardButton(text="📩musiqa yuborish")],
    [KeyboardButton(text="📩video yuborish"),KeyboardButton(text="📩rasm yuborish")],
    [KeyboardButton(text="orqaga🔙")]
],resize_keyboard=True)