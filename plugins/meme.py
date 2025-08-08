import os, random
from pyrogram import Client, filters

@Client.on_message(filters.command("meme"))
async def meme(_, message):
    folder = "memes"
    if not os.path.exists(folder) or not os.listdir(folder):
        return await message.reply_text("No memes found.")
    img = random.choice(os.listdir(folder))
    await message.reply_photo(photo=os.path.join(folder, img))
