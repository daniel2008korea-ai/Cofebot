import discord
from discord.ext import commands
import asyncio
import random
import time

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="$", intents=intents, help_command=None)

cooldowns = {}

# Fun facts about coffee
messages = [
    "🌱 Coffee was discovered in Ethiopia by a goat herder who noticed his goats getting energetic after eating coffee berries.",
    "🌱 The drink spread through Yemen, where the first real coffee brewing began.",
    "🌱 The word “coffee” comes from the Arabic word qahwa.",
    "🌱 Coffee houses were called “Schools of the Wise” in the Ottoman Empire.",
    "🌱 The first coffeehouse in Europe opened in Venice in 1645.",
    "🌱 The first coffee plantations were established in Java and Ceylon (now Sri Lanka).",
    "🌱 The coffee bean was once so valuable that it was used as currency.",
    "... and now it's just a great way to start your day! ☕" ,
    "🌍 Finland drinks the most coffee per person in the world." ,
    "🌍 Coffee is the second most traded commodity after oil." ,
    "🌍 The world consumes over 2.25 billion cups of coffee every day." ,
    "🌍 Brazil is the largest coffee producer globally." ,
    "🌍 In Italy, ordering a cappuccino after noon is considered unusual." , 
    "🌍 Seattle is famous for its coffee culture and was the birthplace of Starbucks." ,
    "... and remember, moderation is key!" ,
    "🤔 Coffee beans are actually seeds from a fruit called a coffee cherry." ,
    "🤔 There are two main types of coffee beans: Arabica and Robusta." ,
    "🤔 Arabica beans taste smoother, while Robusta has more caffeine and bitterness." ,
    "🤔 The average cup of coffee contains about 95 mg of caffeine." ,
    "🤔 The effects of caffeine can last for several hours, depending on the individual." ,
    "... don't worry, we won't judge your choice! ☕" ,
    "⚡ Coffee can help improve cognitive function and may reduce the risk of certain diseases." ,
    "⚡ Drinking coffee in moderation has been linked to a longer lifespan." ,
    "⚡ Coffee can boost your metabolism and help burn fat." ,
    "⚡ Coffee can improve focus because caffeine blocks sleep signals in your brain." ,
    "⚡ It takes about 20 to 30 minutes for caffeine to kick in." ,
    "⚡ Too much coffee can make you jittery or anxious." ,
    "⚡ Coffee contains antioxidants that can benefit health." ,
    "⚡ Some studies suggest coffee may reduce the risk of type 2 diabetes." ,
    "⚡ Coffee can improve physical performance by increasing adrenaline levels." ,
    "... don't drink too much, or you might end up like this guy! 😂" ,
    "😂 Coffee has inspired countless jokes, memes, and even a few songs!" ,
    "😂 The phrase “coffee break” was popularized in the 1950s as a way to encourage workers to take a short rest." ,
    "😂 Coffee is often personified in jokes as a savior of mornings and a source of energy." ,
    "😂 There are countless coffee-related memes about how people can't function without their morning cup." ,
    "😂 The “coffee before talkie” meme humorously captures how some people need coffee before they can interact with others." ,
    "😲 The world's most expensive coffee is Kopi Luwak, made using beans eaten and excreted by civets." ,
    "😲 Coffee was once banned in Mecca in the 16th century because it was believed to stimulate radical thinking." ,
    "😲 The first webcam was invented at the University of Cambridge to monitor a coffee pot!" ,
    "😲 In 2018, a coffee shop in Japan created a latte art of the Mona Lisa that took 3 hours to make!" ,
    "😲 Instant coffee was invented in 1901." ,
    "😲 The world record for the largest cup of coffee is 22,739 liters, made in Colombia in 2019!" ,
    "😲 Decaf coffee still contains a small amount of caffeine." ,
    "😲 Coffee can be used as a natural deodorizer." ,
    "😲 Coffee grounds can be used as fertilizer for plants." ,
    "😲 You can overdose on caffeine—but it would take a LOT of coffee to do so." ,
    "😲 Instant coffee was invented in 1901." ,
    "💀 KEI IS A BUM"
    "I hope you enjoyed your coffee and learned something new! ☕" ,
    "I love all my friends ❤️" ,
    "Remember to stay hydrated too! 💧" ,
    "Why are you still reading this? 😭" ,
    "This bot was created because of Kei, who is a bum. Don't ask why, just accept it. 😂" ,
    "If you have any suggestions for more fun facts, let me know! ☕" ,
    "This bot was created on 2026-04-05" ,
    "THIS SECTION TOOK ME HOURS TO WRITE 😭"
]

# Description List:
descriptions = [
    "Hang tight while we make your coffee. ☕",
    "Brewing the perfect cup for you. ☕",
    "Good things take time, just like this coffee. ☕",
    "Your coffee is on its way! ☕",
    "Your coffee is being prepared, just a moment. ☕",
    "We're getting your coffee ready now. ☕",
    "Sit back and relax while we brew your coffee. ☕",
    "Give us a moment to get your coffee ready. ☕",
    "Hold on while we whip up your coffee. ☕"
]    
# ⏱ Format time
def format_time(seconds):
    return f"{seconds//60}:{seconds%60:02d}"

# 📊 Progress bar
def progress_bar(current, total):
    filled = int((current / total) * 10)
    return "☕" * filled + "▫️" * (10 - filled)

@bot.command(aliases=["cofe", "☕", "cafe"])
async def coffee(ctx):
    user_id = ctx.author.id
    current_time = time.time()

    # 🕒 Cooldown = 1 minute (60s)
    if user_id in cooldowns:
        if current_time - cooldowns[user_id] < 60:
            remaining = int(60 - (current_time - cooldowns[user_id]))
            await ctx.send(f"⏳ Wait {remaining//60}:{remaining%60:02d} before another coffee!")
            return

    total_time = 60
    remaining = total_time

    # 🎬 Start embed
    embed = discord.Embed(
        title="☕ Brewing your coffee...",
        description=random.choice(descriptions),
        color=discord.Color.orange()
    )
    embed.set_image(url="https://media.discordapp.net/attachments/1490260503820374066/1490274052554756226/coffeebot_cofemake.gif?ex=69d3755e&is=69d223de&hm=b513a3c8bc368ab8bc0434766b7df1af5de4018b4a5fe9313936fc9f7457e966&=")
    embed.set_footer(text=random.choice(messages))

    message = await ctx.send(embed=embed)

    # ⏳ Animated countdown
    while remaining > 0:
        bar = "\n" + progress_bar(total_time - remaining, total_time)

        embed.description = f"""
Your coffee will be ready soon.

⏳ Time left: **{format_time(remaining)}**
{bar}
"""

        # 🎨 Color shift
        if remaining > 40:
            embed.color = discord.Color.red()
        elif remaining > 20:
            embed.color = discord.Color.orange()
        else:
            embed.color = discord.Color.green()

        embed.set_footer(text=random.choice(messages))

        await message.edit(embed=embed)

        await asyncio.sleep(3)
        remaining -= 3

    # 🎉 Final result
    embed = discord.Embed(
        title="☕ Your coffee is ready!",
        description=f"{ctx.author.mention}, enjoy your drink!",
        color=discord.Color.green()
    )
    embed.set_image(url="https://media.discordapp.net/attachments/1490260503820374066/1490274790819237988/coffeebot-cofedone.gif?ex=69d3760e&is=69d2248e&hm=39076215c1ab7250da392ab294fda182d7f83cb0023aa330891c1603a28e4f03&=")
    embed.set_footer(text="Freshly made ☕, just for you!")

    await message.edit(embed=embed)

    # 🕒 Set cooldown
    cooldowns[user_id] = time.time()

#----
# help command
@bot.command()
async def help(ctx):
    # Get the prefix (handle both string and function cases)
    prefix = bot.command_prefix
    if callable(prefix):  # in case you use custom prefix function
        prefix = prefix(bot, ctx.message)

    embed = discord.Embed(
        title="CofeBot Information",
        description="Here's everything you need to know:",
        color=discord.Color.blurple()
    )

    # 🖼️ Thumbnail
    embed.set_thumbnail(url="https://media.discordapp.net/attachments/1490260503820374066/1490311435530666024/cofebot_thumbnail.gif?ex=69d3982e&is=69d246ae&hm=30b84420ed7b0607c40acf923503f24de5080b1fda391798f15cabf02fd503a4&=")

    # 📌 Info
    embed.add_field(
        name="📌 Info",
        value=(
            "Creator: @cupbug_30523\n"
            "Creation Date: 2026-04-05\n"
            f"Prefix: `{prefix}`"
        ),
        inline=False
    )

    # ⚙️ Commands
    embed.add_field(
        name="⚙️ Commands",
        value=(
            f"`{prefix}coffee/cofe` → Brew a coffee ☕\n"
            f"`{prefix}help` → Show this menu 📖"
        ),
        inline=False
    )

    embed.set_footer(text="Enjoy your coffee ☕")

    await ctx.send(embed=embed)
#----

import os
bot.run(os.getenv("DISCORD_TOKEN"))