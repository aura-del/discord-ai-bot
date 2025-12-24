import discord
import os
from openai import OpenAI
from datetime import datetime

# OpenAI client (NEW API)
ai = OpenAI(api_key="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")
intents = discord.Intents.default()
intents.message_content = True
bot = discord.Client(intents=intents)


@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")

@bot.event
async def on_message(message):
    if message.author == bot.user:
        return

    try:
        response = ai.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "user", "content": message.content}
            ]
        )

        reply = response.choices[0].message.content
        await message.channel.send(reply)

    except Exception as e:
        print("OPENAI ERROR:", e)
        await message.channel.send("Oops, something went wrong!")

bot.run("MTQ1MzEyNTY4OTQzMDY0MjczMA.GI7TaR.ON4fTJk0AugDZS_R7gXae9ASljT3xhFMeVezu4")