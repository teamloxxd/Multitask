from pyrogram import Client
from config import Config
import os

plugins = dict(root="plugins")

app = Client(
    "multitask-bot",
    api_id=Config.API_ID,
    api_hash=Config.API_HASH,
    bot_token=Config.BOT_TOKEN,
    plugins=plugins
)

if __name__ == "__main__":
    print("Bot starting...")
    app.run()
