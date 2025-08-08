import requests
from pyrogram import Client, filters
from config import Config

@Client.on_message(filters.command("weather"))
async def weather(_, message):
    if len(message.command) < 2:
        return await message.reply_text("Usage: /weather <city>")
    city = " ".join(message.command[1:])
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={Config.WEATHER_API_KEY}&units=metric"
    r = requests.get(url).json()
    if r.get("cod") != 200:
        return await message.reply_text("City not found.")
    temp = r["main"]["temp"]
    desc = r["weather"][0]["description"]
    await message.reply_text(f"Weather in {city}:
🌡 {temp}°C
☁ {desc}")
