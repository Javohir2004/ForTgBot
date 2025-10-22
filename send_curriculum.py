# import requests
# from bs4 import BeautifulSoup
# import re
# import pandas as pd
# from datetime import datetime
# from telegram import Bot
# import schedule
# from telegram import Update
# from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
# import pytz
# import json
# import logging
# url = "https://schedule.urdu.uz/schedule/139/4/1829/"
# headers = {'User-Agent': 'Mozilla/5.0'}
# response = requests.get(url, headers=headers)
# response.raise_for_status()
# soup = BeautifulSoup(response.text, "html.parser")
# target_div = soup.find("div", id="nav-tabContent")
# text = target_div.get_text(separator="\n", strip=True)
# target_div = soup.find("div", id="nav-tabContent")
# inner_div = target_div.select_one("div.tab-pane.fade.active.show")
# text = inner_div.get_text(separator="\n", strip=True).replace("#", "")
# text = text.replace("#","")
# #print(text)

# weekdays = ["Dushanba", "Seshanba", "Chorshanba", "Payshanba", "Juma", "Shanba", "Yakshanba"]
# pattern = r"(" + "|".join(weekdays) + r")"
# parts = re.split(pattern, text)

# schedule = {}
# for i in range(1, len(parts), 2):
#     day = parts[i].strip()
#     lessons = parts[i + 1].strip().split("\n")
#     # Clean and filter empty lines
#     lessons = [l.strip() for l in lessons if l.strip()]
#     schedule[day] = lessons


# weekday_number = datetime.now().weekday()
# days_of_week = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
# weekday_name = days_of_week[weekday_number]
# if weekday_name == "Monday":
#     weekday_name = "Dushanba"
# elif weekday_name == "Tuesday":
#     weekday_name = "Seshanba"
# elif weekday_name == "Wednesday":
#     weekday_name = "Chorshanba"
# elif weekday_name == "Thursday":
#     weekday_name = "Payshanba"
# elif weekday_name == "Friday":
#     weekday_name = "Juma"
# elif weekday_name == "Saturday":
#     weekday_name = "Shanba"

# todayscurriculum = ""
# for day, lessons in schedule.items():
#     if day == weekday_name:
#         todayscurriculum = todayscurriculum + f"\n📅 {day}:"
#         lesson_number = 1
#         for lesson in lessons:
#             if lesson.lower() in ["vaqt", "fan nomi", "xona", "fan turi", "o‘qituvchi", "o'qituvchi"]:
#                 continue
#             if re.fullmatch(r"\d+", lesson):
#                 continue
            
#             if re.search(r"\d{1,2}:\d{2}\s*-\s*\d{1,2}:\d{2}", lesson):
#                 todayscurriculum = todayscurriculum + f"\n{lesson_number}. {lesson}"
#                 lesson_number += 1
#             else:
#                 todayscurriculum = todayscurriculum + f"\n   {lesson}"
# #print(f"\033[1m{todayscurriculum}")

# from apscheduler.schedulers.asyncio import AsyncIOScheduler
# AsyncIOScheduler(timezone=pytz.timezone("Asia/Tashkent"))

# logging.basicConfig(
#     format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", level=logging.INFO
# )

# BOT_TOKEN = "8301138098:AAFRAFq4u8XXmLmu-oj9Anj8te1G-K4vp3s"

# message = todayscurriculum

# async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
#     await update.message.reply_text("Helloo!!! Today's curriculum:")
#     await update.message.reply_text(
#         f"{message}"
#     )
# app = ApplicationBuilder().token(BOT_TOKEN).build()
# app.add_handler(CommandHandler("start", start))
# app.run_polling()

import requests
from bs4 import BeautifulSoup
import re
from datetime import datetime
from telegram import Bot, Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
import pytz
from apscheduler.schedulers.asyncio import AsyncIOScheduler
import logging
import asyncio

weekday_number = datetime.now().weekday()
days_of_week = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
weekday_name = days_of_week[weekday_number]
if weekday_name != "Sunday":
    logging.basicConfig(
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", level=logging.INFO
    )

    
    BOT_TOKEN = "8301138098:AAFRAFq4u8XXmLmu-oj9Anj8te1G-K4vp3s"

    
    def get_todays_curriculum():
        url = "https://schedule.urdu.uz/schedule/139/4/1829/"
        headers = {'User-Agent': 'Mozilla/5.0'}
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, "html.parser")
        
        target_div = soup.find("div", id="nav-tabContent")
        inner_div = target_div.select_one("div.tab-pane.fade.active.show")
        text = inner_div.get_text(separator="\n", strip=True).replace("#", "")
        
        weekdays = ["Dushanba", "Seshanba", "Chorshanba", "Payshanba", "Juma", "Shanba", "Yakshanba"]
        pattern = r"(" + "|".join(weekdays) + r")"
        parts = re.split(pattern, text)

        schedule_dict = {}
        for i in range(1, len(parts), 2):
            day = parts[i].strip()
            lessons = parts[i + 1].strip().split("\n")
            lessons = [l.strip() for l in lessons if l.strip()]
            schedule_dict[day] = lessons

        
        weekday_number = datetime.now().weekday()
        days_of_week = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
        weekday_name = days_of_week[weekday_number]
        mapping = {
            "Monday": "Dushanba",
            "Tuesday": "Seshanba",
            "Wednesday": "Chorshanba",
            "Thursday": "Payshanba",
            "Friday": "Juma",
            "Saturday": "Shanba",
            "Sunday": "Yakshanba"
        }
        weekday_name = mapping.get(weekday_name, "")

        todayscurriculum = ""
        for day, lessons in schedule_dict.items():
            if day == weekday_name:
                todayscurriculum += f"\n📅 {day}:"
                lesson_number = 1
                for lesson in lessons:
                    if lesson.lower() in ["vaqt", "fan nomi", "xona", "fan turi", "o‘qituvchi", "o'qituvchi"]:
                        continue
                    if re.fullmatch(r"\d+", lesson):
                        continue
                    if re.search(r"\d{1,2}:\d{2}\s*-\s*\d{1,2}:\d{2}", lesson):
                        todayscurriculum += f"\n{lesson_number}. {lesson}"
                        lesson_number += 1
                    else:
                        todayscurriculum += f"\n   {lesson}"
        return todayscurriculum

    
    def add_user(chat_id: int):
        with open("users.txt", "a") as f:
            f.write(f"{chat_id}\n")

    def get_all_users():
        try:
            with open("users.txt") as f:
                return list(set(int(line.strip()) for line in f if line.strip()))
        except FileNotFoundError:
            return []

    
    async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
        chat_id = update.effective_chat.id
        add_user(chat_id)
        await update.message.reply_text("You've been added to the daily curriculum list!")
        curriculum = get_todays_curriculum()
        await update.message.reply_text(f"{curriculum}")

    async def send_daily():
        bot = Bot(token=BOT_TOKEN)
        curriculum = get_todays_curriculum()
        users = get_all_users()
        for chat_id in users:
            try:
                await bot.send_message(chat_id=chat_id, text=f"📢 Today's Curriculum:\n{curriculum}")
            except Exception as e:
                logging.error(f"Failed to send message to {chat_id}: {e}")

    
    scheduler = AsyncIOScheduler(timezone=pytz.timezone("Asia/Tashkent"))
    
    #scheduler.add_job(send_daily, "cron", hour=12, minute=00)
    scheduler.add_job(send_daily, "interval", minutes=1)
    scheduler.start()

    
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.run_polling()