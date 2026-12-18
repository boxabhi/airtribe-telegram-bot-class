import requests
import telebot

# Paste your bot token here (keep the same line you had before)
TOKEN = "YOUR_BOT_TOKEN"

bot = telebot.TeleBot(TOKEN)

# Counter of how many the bot has received
message_count = 0
# Reserved for the /todo and /list features
todos = []


def log_message(func):
    """Decorator that logs each incoming message before calling the handler."""
    def wrapper(message):
        global message_count
        message_count += 1
        print(f"User : {message.from_user.first_name}, sent : {message.text}")
        print(f"User : {message.from_user.id}, Count : {message_count}")
        return func(message)
    return wrapper


def make_card(title, **details):
    """Build a plain-text card: a title, then one 'key: value' line per detail."""
    text = title + "\n\n"
    for key, value in details.items():
        text += key + ": " + value + "\n"
    return text


@bot.message_handler(commands=["start"])
@log_message
def start(message):
    """Send the welcome card listing the available commands."""
    reply = make_card(
        "Hi! I'm your Python Bot",
        weather="/weather City Name",
        add="/todo milk, eggs",
        show="/list",
    )
    bot.reply_to(message, reply)


@bot.message_handler(commands=["weather"])
@log_message
def weather(message):
    """Reply with the current temperature, humidity and sky condition for a city."""
    # Remove the "/weather" command and surrounding spaces to get the city name
    city = message.text.replace("/weather", "").strip()
    if city == "":
        bot.reply_to(message, "Please enter a city")
        return

    # Fetch the weather as JSON from wttr.in (timeout stops the bot hanging on a slow request)
    data = requests.get(f"https://wttr.in/{city}?format=j1", timeout=10).json()
    now = data["current_condition"][0]
    reply = make_card(
        f"Weather In City : {city}",
        temperature=now["temp_C"],
        humidity=now["humidity"],
        sky=now["weatherDesc"][0]["value"],
    )
    bot.reply_to(message, reply)


@bot.message_handler(commands=["error"])
@log_message
def error_parser(message):
    """Debug handler: print the raw message and reply with a placeholder."""
    print(message)
    print(message.text)
    bot.reply_to(message, "This is not handled")


print("Bot is running... open Telegram and send /start")
bot.infinity_polling()