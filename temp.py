import requests
import telebot

TOKEN = "9222572807:AAEc_6q2vz4SAXSntInhjE2rVJ5H0t6IG9c"

bot = telebot.TeleBot(TOKEN)

message_count = 0
todos = []


def log_message(func):
    def wrapper(message):
        global message_count
        message_count += 1
        print(f"User : {message.from_user.first_name}, sent : {message.text}")
        print(f"User : {message.from_user.id}, Count : {message_count}")
        return func(message)
    return wrapper


def make_card(title,**details):
    text = title + "\n\n"
    for key, value in details.items():
        text += key + ": " + value + "\n"
    return text




@bot.message_handler(commands=['start'])
@log_message
def start(message):
    reply = make_card("Hi! I'm your Python Bot",
                      weather = "/weather City Name",
                      add = "/todo milk, eggs",
                      show = "/list"
                       )
    bot.reply_to(message, reply)


@bot.message_handler(commands=['weather'])
@log_message
def weather(message):
    message.text.split(" ")
    city = message.text.replace("/weather", "").rstrip()
    if city == "":
        bot.reply_to(message, "Please enter a city")
        return
    data = requests.get(f"https://wttr.in/{city}?format=j1").json()
    now = data["current_condition"][0]
    reply = make_card(f"Weather In City : {city}",
                      temperature = now["temp_C"],
                      humidity = now["humidity"],
                      sky = now["weatherDesc"][0]["value"]
                      )
    bot.reply_to(message, reply)


@bot.message_handler(commands=['error'])
@log_message
def error_parser(message):
    print(message)
    print(message.text)
    bot.reply_to(message,"This is not handled")


print("Bot is running... open Telegram and send /start")
bot.infinity_polling()


