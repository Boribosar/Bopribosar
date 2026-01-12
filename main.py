import asyncio,os
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher,F
from aiogram.filters import Command
from aiogram.types import Message
from  buttons import btn,kurslar,admin_kb

load_dotenv()

TOKEN =os.getenv("BOT_TOKEN")
admin_id=8316030601



dp = Dispatcher()

bot=Bot(token=TOKEN)

# Command handler
@dp.message(Command("start"))
async def command_start_handler(message: Message) -> None:
    await message.answer(f"Assalomu aleykum {message.from_user.full_name}",reply_markup=btn)
@dp.message(F.text=="🏫 oquv markazi haqida")
async def info(msg:Message):
    await msg.answer("""Biz haqimizda
IT LIVE ACADEMY - 08.09.2022 yil tashkil etilgan va hozirgacha faoliyat olib kelmoqda. 
IT LIVE ACADEMY kompaniyasining asosiy faoliyat turi ikkiga bo'linadi, -Kelajak kasblariga o'qitish -IT sohasida xizmatlarini yetkazib berish dan iborat. 
Bizning akademiyamiz axborot texnologiyalarining barcha tendensiyalari bilan yaqindan tanishtiradi. 
Shinam o‘quv binosi va zamonaviy texnologiyalarga asoslangan kurslar dasturi bilan yurtimizning eng yirik, xalqaro kompaniyalarida IT karyerangizni boshlaysiz.""")

@dp.message(F.text=="📚 kurslar")
async def info(msg:Message):
    await msg.answer("Bizning kurslarimiz",reply_markup=kurslar)

@dp.message(F.text=="orqaga🔙")
async def back(msg:Message):
    await msg.answer("Asosiy menuga qaytim",reply_markup=btn)

@dp.message(F.text=="🧟‍mentonlar")
async def info(msg:Message):
    await msg.answer("""Bizning darslarimzda Ranaldo futbolni orgatadi Tomas shelby mafiyalikni orgatadi messi tepolmaslikni va varatani 2ta korib 1v1 vaziyatda tepolmaslikni orgatadi """)

@dp.message(F.text=="📌lokatsiyamiz")
async def location(msg:Message):
    await msg.answer("Bizning lokatsiyamiz")
    await msg.answer_location(40.49742126644049, 68.76731682243758)

@dp.message(F.text=="Robototexnika")
async def info(msg:Message):
    await msg.answer("""Robototexnika — bu robotlarni loyihalash, yaratish va dasturlash bilan shug‘ullanuvchi fan sohasi. U mexanika, elektronika va dasturlashni birlashtiradi. Robototexnika sanoat, tibbiyot, ta’lim va kundalik hayotda ishlarni avtomatlashtirish, aniqlik va samaradorlikni oshirish uchun qo‘llaniladi. """)

@dp.message(F.text=="Foundation")
async def info(msg:Message):
    await msg.answer(""" Foundation — bu o‘quvchilarni IT va texnologiya sohasiga tayyorlaydigan boshlang‘ich ta’lim bosqichi. Unda mantiqiy fikrlash, algoritmlar, dasturlash asoslari, matematika va ingliz tili o‘rgatiladi. Foundation bilimlari keyingi dasturlash, robototexnika va muhandislik yo‘nalishlari uchun mustahkam poydevor yaratadi.""")

@dp.message(F.text=="Frontend")
async def info(msg:Message):
    await msg.answer(""" Frontend — bu veb-sayt va ilovalarning foydalanuvchi ko‘radigan qismi bilan ishlovchi yo‘nalish. Unda HTML, CSS va JavaScript asosiy texnologiyalar hisoblanadi. Frontend dasturchi dizayn, animatsiya va interfeys qulayligini yaratib, saytni chiroyli va ishlashga qulay qiladi.""")

@dp.message(F.text=="Backend")
async def info(msg:Message):
    await msg.answer("""Backend — bu veb-sayt yoki ilovaning server tomoni bo‘lib, ma’lumotlar bazasi, foydalanuvchi so‘rovlari va biznes mantiqni boshqaradi. Backend dasturchilar Python, PHP, Java yoki Node.js yordamida ishlaydi. Ular xavfsizlik, tezlik va ma’lumotlarning to‘g‘ri ishlashini ta’minlaydi. """)
@dp.message(F.text=="Buxgalteriya")
async def info(msg:Message):
    await msg.answer(""" Buxgalteriya — bu tashkilotning moliyaviy hisob-kitoblarini yuritish sohasi. Unda daromad va xarajatlar hisobi, soliq hujjatlari, ish haqi va moliyaviy hisobotlar tayyorlanadi. Buxgalteriya korxonaning moliyaviy holatini nazorat qilish va qonuniy ishlashini ta’minlaydi.""")

@dp.message(Command("admin"))
async def admin_menu(msg:Message):
    if msg.from_user.id==admin_id:
        await msg.answer("Admin xush kelibsiz",reply_markup=admin_kb)
    else:
        await msg.answer("Sen admin emasan boshqa uruna korma sen bu funksiyadan foydalana olmaysan...")

@dp.message(lambda messeage: messeage.contact is not None)
async def send_phone_to_admin(msg:Message):
    await msg.answer("Tez orada sizga aloqaga chiqamiz")
    phone=msg.contact.phone_number
    name=msg.from_user.full_name

    await  bot.send_message(admin_id,f"ism:{name}\nRaqami:{phone}")


# Run the bot
async def main() -> None:
    bot = Bot(token=TOKEN)
    print("🤖ishlayabman...")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
