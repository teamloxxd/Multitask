from pyrogram import Client, filters
from pyrogram.types import InlineKeyboardMarkup, InlineKeyboardButton

@Client.on_message(filters.command("start"))
async def start(_, message):
    await message.reply_text(
        "Hello! I am your multitask bot with MongoDB support.",
        reply_markup=InlineKeyboardMarkup(
            [[InlineKeyboardButton("Repo", url="https://github.com")]]
        )
    )
