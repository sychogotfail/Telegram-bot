from aiogram import Bot, Dispatcher, types
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.filters import Command
import asyncio

TOKEN = "8768789238:AAFFhgyXxKISqBperliNkfnDvuXe_aDGXJQ"
ADMIN_IDS = [7965189242, 5462745808]

# 🔥 TERI CUSTOM EMOJI IDs (STRING MEIN)
EMOJI_1 = "5854788319988161753"
EMOJI_2 = "5855074841551445662"
EMOJI_3 = "5855094551156367390"
EMOJI_4 = "5854927837705806003"

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def start(message: types.Message):
    user_id = message.from_user.id

    # 🔥 COLOURED BUTTONS: primary (blue), success (green), danger (red)
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(
                text="👑 Owner", 
                url="https://t.me/sycho",
                icon_custom_emoji_id=EMOJI_1,
                style="primary"
            )
        ],
        [
            InlineKeyboardButton(
                text="💬 Group", 
                url="https://t.me/texting",
                icon_custom_emoji_id=EMOJI_2,
                style="success"
            )
        ],
        [
            InlineKeyboardButton(
                text="📢 Clan", 
                url="https://t.me/Webadmash",
                icon_custom_emoji_id=EMOJI_3,
                style="danger"
            )
        ],
        [
            InlineKeyboardButton(
                text="⭐ Premium", 
                url="https://t.me/premium",
                icon_custom_emoji_id=EMOJI_4,
                style="primary"
            )
        ]
    ])

    if user_id in ADMIN_IDS:
        await message.reply(
            "✅ Bot Working Successfully\n👑 Admin Access Granted!\n\n📦 Custom Emoji Pack: @Avoiduser",
            reply_markup=keyboard
        )
    else:
        await message.reply(
            "🚫 You Are Not My Owner\n\n"
            "📢 Join @texting For The Best Chatting Vibes 🔥\n"
            "👑 @webadmash And The Og @Sycho ~ Always On Top 🚀\n\n"
            "📦 Custom Emoji Pack: @Avoiduser",
            reply_markup=keyboard
        )

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())