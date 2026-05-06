#!/usr/bin/env python3
import asyncio
import schedule
import time
import random
import os
from datetime import datetime
from telegram import Bot, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.constants import ParseMode

# ── ČITA TOKEN I CHAT ID IZ RAILWAY VARIABLES ──
BOT_TOKEN = os.environ.get("BOT_TOKEN")
CHAT_ID   = os.environ.get("CHAT_ID")

# ── LINKOVI ──
GIF_LINK    = "https://thunderous-faloodeh-b62638.netlify.app"
POSTER_LINK = "https://endearing-pothos-897290.netlify.app"
GAME_LINK   = "https://imaginative-torte-e2a4ae.netlify.app"
TWITTER_LINK = "https://twitter.com/ProjectFreedomSOL"
TG_GROUP     = "https://t.me/DGNprojectfreedom"
DEX_LINK     = "https://dexscreener.com/solana/ADRESA"

bot = Bot(token=BOT_TOKEN)

def run(coro):
    asyncio.run(coro)

def all_tools_keyboard():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("🎮 PLAY GAME", url=GAME_LINK),
         InlineKeyboardButton("🖼️ MAKE POSTER", url=POSTER_LINK)],
        [InlineKeyboardButton("🎬 CREATE GIF", url=GIF_LINK),
         InlineKeyboardButton("🐦 FOLLOW ON X", url=TWITTER_LINK)],
        [InlineKeyboardButton("✈️ TELEGRAM GROUP", url=TG_GROUP)],
    ])

def game_keyboard():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("🎮 PLAY DEGEN NAVY NOW", url=GAME_LINK)],
        [InlineKeyboardButton("🏆 LEADERBOARD", url=GAME_LINK),
         InlineKeyboardButton("🖼️ MAKE POSTER", url=POSTER_LINK)],
        [InlineKeyboardButton("🎬 CREATE GIF", url=GIF_LINK)],
    ])

def poster_keyboard():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("🖼️ CREATE MY ADMIRAL POSTER", url=POSTER_LINK)],
        [InlineKeyboardButton("🎮 PLAY GAME", url=GAME_LINK),
         InlineKeyboardButton("🎬 MAKE GIF", url=GIF_LINK)],
        [InlineKeyboardButton("🐦 SHARE ON X", url=TWITTER_LINK)],
    ])

def gif_keyboard():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("🎬 CREATE MY GIF NOW", url=GIF_LINK)],
        [InlineKeyboardButton("🎮 PLAY GAME", url=GAME_LINK),
         InlineKeyboardButton("🖼️ MAKE POSTER", url=POSTER_LINK)],
        [InlineKeyboardButton("🐦 SHARE ON X", url=TWITTER_LINK)],
    ])

MORNING = [
"""🌅 *GMMM DEGEN NAVY\!*

A new day\. A new battle\.
The Strait of Hormuz never sleeps —
and neither do we\.

⚓ Your fleet is ready, Admiral\.
🌙 Moon is closer today than yesterday\.

*CONTROL THE STRAITS\. SECURE THE FUTURE\.*

\#ProjectFreedom \#WAGMI \#GoodMorning""",

"""☀️ *RISE AND GRIND, ADMIRAL\!*

While normies sleep — we build\.
While paper hands sell — we HODL\.
While they doubt — we moon\. 🚀

Your tools are ready:
🎮 Degen Navy — battle stations
🖼️ Poster Generator — become a legend
🎬 GIF Creator — go viral

*DEGEN NAVY NEVER SURRENDERS\.*

\#ProjectFreedom \#DiamondHands \#WAGMI""",

"""🚢 *MORNING BRIEFING — STRAIT OF HORMUZ*

📍 Location: Strait of Hormuz
⚓ Fleet Status: MISSION ACTIVE
💎 Hands: DIAMOND
🌙 Destination: MOON
📊 Community: GROWING

Report for duty, Admiral\! 👇

\#ProjectFreedom \#DegenSafe \#Solana""",
]

GAME = [
"""🎮 *DEGEN NAVY — BATTLE STATIONS\!*

The enemy fleet has entered
the *Strait of Hormuz\.*

Your mission: *SINK THEM ALL\.*

🟢 DEGEN ROOKIE — easy mode
🟡 BASED TRADER — medium mode
🔴 WHALE HUNTER — hard mode

🏆 Can you reach \#1 on the leaderboard?

*DIAMOND HANDS\. IRON CANNONS\.*""",

"""⚔️ *LEADERBOARD CHALLENGE — TODAY ONLY\!*

Who is the top Admiral in the fleet?

🥇 \#1 gets a community shoutout\!
🥈 \#2 gets pinned in the group\!
🥉 \#3 gets eternal glory\!

Play now, post your score,
and let the fleet see your power\! 💪

\#ProjectFreedom \#DegenNavy""",

"""🏆 *WHO IS TODAY'S TOP ADMIRAL?*

Play Degen Navy and post your score
in the group\!

Best score today gets:
📌 Pinned in the chat
👑 Admiral of the Day title
🔥 Community shoutout

Challenge accepted? Let's go\! 🎮

\#ProjectFreedom \#DegenNavy \#Solana""",
]

POSTER = [
"""🖼️ *BECOME AN ADMIRAL — FREE POSTER GENERATOR\!*

Your face\. Your ship\.
The Strait of Hormuz\.

AI puts YOU on the battlefield
with Akita Naval Unit by your side\. 🐕

✅ Upload your photo
✅ AI creates your poster in 10 seconds
✅ Download and share everywhere

*Completely FREE\. No signup needed\.*

\#ProjectFreedom \#DegenSafe""",

"""📸 *MISSION POSTER GENERATOR — LIVE\!*

Every Admiral deserves their own poster\.

6 battle styles to choose from:
🌙 Moon Boy
⚔️ Military Ops
💎 Diamond Hands
🚀 Rocket Launch
🐸 Degen Pepe
😎 Gigachad

Upload photo → Get poster → Share it\!

\#ProjectFreedom \#memecoin \#Solana""",
]

GIF = [
"""🎬 *CREATE VIRAL MEME GIFS — FREE\!*

8 epic animations to choose from:

🌙 To The Moon — rocket launch
📈 Pump It — chart going up
💎 Diamond Hands — glowing gems
🚢 Strait of Hormuz — naval fleet
🟩 Degen Matrix — code rain
💥 Moon Explosion — epic blast
🎯 Target Acquired — radar sweep
⚡ Cyber Glitch — neon effect

*Post them everywhere\. Go viral\.* 🔥

\#ProjectFreedom \#DegenSafe""",

"""⚡ *GIF CREATOR IS LIVE AND WORKING\!*

Tired of boring static memes?
Create animated videos for FREE\.

✅ 8 animation templates
✅ Custom text and colors
✅ Free download — no signup

*Let's flood Twitter and Telegram\!* 🌊

\#ProjectFreedom \#WAGMI \#Solana""",
]

MOTIVATIONAL = [
"""💎 *DIAMOND HANDS CHECK\!*

Paper hands sell\.
Diamond hands HODL\.
Degen Navy *BUYS THE DIP\.* 📉➡️📈

What's your status today?
👇 Reply: HODL / BUYING / MOON

\#ProjectFreedom \#DiamondHands \#WAGMI""",

"""🔥 *THE TRENCHES BUILD WINNERS\.*

No VC money\.
No influencer hype\.
No paid shills\.

Just a community of Degens
who believe in the mission\.

*BUILT BY THE TRENCHES\.*
*FOR THE TRENCHES\.*

\#ProjectFreedom \#WAGMI \#Solana""",

"""💪 *STAY STRONG, ADMIRAL\!*

The market tests everyone\.
Only diamond hands survive\.
Only Degen Navy thrives\.

Remember why you joined\.
Remember the mission\.
Remember: *TO THE MOON\.* 🌙

\#ProjectFreedom \#HODL \#WAGMI""",
]

GOODNIGHT = [
"""🌙 *GN DEGEN NAVY\!*

Fleet stands down for the night\.
But the mission never stops\.

Tomorrow — new battles\.
Tomorrow — new highs\.
Tomorrow — closer to moon\. 🚀

*Sleep well, Admiral\.*

\#ProjectFreedom \#GN \#WAGMI""",

"""⚓ *NIGHT SHIFT — STRAIT OF HORMUZ*

📍 Location: Secured ✅
💎 Hands: Still diamond ✅
🌙 Moon: Getting closer ✅
📈 Mission: Ongoing ✅

Rest well, Admiral\.
Tomorrow we fight again\. 💪

\#ProjectFreedom \#GN \#WAGMI""",
]

WEEKEND = [
"""🎉 *WEEKEND MISSION — PROJECT FREEDOM\!*

Your weekend mission:
🎮 Play Degen Navy — beat your score
🖼️ Create your Admiral poster
🎬 Make a viral GIF
📣 Share with \#ProjectFreedom

Top contributor gets a shoutout\! 🏆

\#ProjectFreedom \#Weekend \#WAGMI""",
]

WEEKLY = [
"""📊 *WEEKLY RECAP — PROJECT FREEDOM*

Another week in the Strait of Hormuz\!

🎮 Battles played: GROWING ✅
🖼️ Posters created: GROWING ✅
🎬 GIFs made: GROWING ✅
👥 Fleet size: GROWING ✅

Thank you, Admirals\. 🙏

\#ProjectFreedom \#WeeklyUpdate \#WAGMI""",
]

async def send(text, keyboard=None):
    try:
        await bot.send_message(
            chat_id=CHAT_ID,
            text=text,
            parse_mode=ParseMode.MARKDOWN_V2,
            reply_markup=keyboard,
            disable_web_page_preview=True
        )
        print(f"[{datetime.now().strftime('%H:%M:%S')}] ✅ Sent!")
    except Exception as e:
        print(f"[{datetime.now().strftime('%H:%M:%S')}] ❌ Error: {e}")

def post_morning():
    run(send(random.choice(MORNING), all_tools_keyboard()))

def post_game_morning():
    run(send(random.choice(GAME), game_keyboard()))

def post_poster():
    run(send(random.choice(POSTER), poster_keyboard()))

def post_gif():
    run(send(random.choice(GIF), gif_keyboard()))

def post_motivational():
    run(send(random.choice(MOTIVATIONAL), all_tools_keyboard()))

def post_game_evening():
    run(send(random.choice(GAME), game_keyboard()))

def post_goodnight():
    run(send(random.choice(GOODNIGHT), all_tools_keyboard()))

def post_weekend():
    run(send(random.choice(WEEKEND), all_tools_keyboard()))

def post_weekly():
    run(send(random.choice(WEEKLY), all_tools_keyboard()))

schedule.every().day.at("08:00").do(post_morning)
schedule.every().day.at("10:00").do(post_game_morning)
schedule.every().day.at("12:00").do(post_poster)
schedule.every().day.at("14:00").do(post_gif)
schedule.every().day.at("16:00").do(post_motivational)
schedule.every().day.at("18:00").do(post_game_evening)
schedule.every().day.at("22:00").do(post_goodnight)
schedule.every().saturday.at("11:00").do(post_weekend)
schedule.every().sunday.at("11:00").do(post_weekend)
schedule.every().sunday.at("13:00").do(post_weekly)

async def startup():
    msg = (
        "🤖 *PROJECT FREEDOM BOT — ONLINE\\!*\n\n"
        "⚓ Bot is now running 24/7 on Railway\\!\n\n"
        "🎮 Degen Navy game\n"
        "🖼️ Mission Poster generator\n"
        "🎬 GIF Creator\n"
        "💪 Daily motivation\n\n"
        "\\#ProjectFreedom \\#DegenSafe \\#WAGMI"
    )
    await send(msg, all_tools_keyboard())

print("🚢 PROJECT FREEDOM BOT — STARTING...")
run(startup())
print("✅ Bot is online! Running 24/7 on Railway.")

while True:
    schedule.run_pending()
    time.sleep(30)
