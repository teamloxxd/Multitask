import os
from pyrogram import Client, filters
from database.db import save_thumbnail, get_thumbnail, delete_thumbnail

@Client.on_message(filters.command("savethumb"))
async def save_thumb(_, message):
    if not message.reply_to_message or not message.reply_to_message.photo:
        return await message.reply_text("Reply to a photo to save as thumbnail.")
    file_id = message.reply_to_message.photo.file_id
    save_thumbnail(message.from_user.id, file_id)
    await message.reply_text("Thumbnail saved.")

@Client.on_message(filters.command("delthumb"))
async def del_thumb(_, message):
    delete_thumbnail(message.from_user.id)
    await message.reply_text("Thumbnail deleted.")

@Client.on_message(filters.command("showthumb"))
async def show_thumb(_, message):
    thumb_id = get_thumbnail(message.from_user.id)
    if not thumb_id:
        return await message.reply_text("No thumbnail set.")
    await message.reply_photo(thumb_id)

@Client.on_message(filters.command("rename"))
async def rename_file(_, message):
    if len(message.command) < 2:
        return await message.reply_text("Usage: reply /rename newname.ext to a file.")
    if not message.reply_to_message or not message.reply_to_message.document:
        return await message.reply_text("Reply to a file to rename.")
    new_name = " ".join(message.command[1:])
    file = await message.reply_to_message.download()
    new_path = os.path.join(os.getcwd(), new_name)
    os.rename(file, new_path)

    thumb_id = get_thumbnail(message.from_user.id)
    await message.reply_document(new_path, thumb=thumb_id if thumb_id else None)
    os.remove(new_path)
