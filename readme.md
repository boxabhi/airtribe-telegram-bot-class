# How to Get a Telegram Bot Token
 
A Telegram bot token is a secret key that lets your Python code log in as your bot. You get it from **BotFather**, Telegram's official bot for creating and managing bots.
 
## Step 1: Open BotFather
 
1. Open Telegram (mobile or desktop).
2. In the search bar, type `@BotFather`.
3. Open the chat with the verified BotFather account (it has a blue tick).
4. Press **Start** or send `/start`.
 
## Step 2: Create a new bot
 
1. Send `/newbot`.
2. BotFather asks for a **name**. This is the display name people see, for example `My Study Bot`. It can contain spaces.
3. BotFather asks for a **username**. This must:
   - be unique on Telegram,
   - use only letters, numbers and underscores,
   - end with `bot`, for example `my_study_helper_bot`.
4. If the username is accepted, BotFather replies with a message that contains your token.
 
The token looks like this:
 
```
123456789:AAHdqTcvCH1vGWJxfSeofSAs0K5PALDsaw
```
 
It has two parts separated by a colon: a numeric bot ID, then a secret string.
 
## Step 3: Save the token safely
 
- **Treat it like a password.** Anyone with the token can control your bot.
- **Do not paste it into public places** such as GitHub, screenshots, or chats. If you do, revoke it right away (Step 5).
- **Keep it out of your code.** Options:
  - Put it in an environment variable and read it with `os.environ`:
    ```bash
    export TELEGRAM_BOT_TOKEN="your_token_here"    # Linux / macOS
    set TELEGRAM_BOT_TOKEN=your_token_here         # Windows (cmd)
    ```
    ```python
    import os
    TOKEN = os.environ["TELEGRAM_BOT_TOKEN"]
    ```
  - Or store it in a `.env` file and add `.env` to `.gitignore` so it is never uploaded.
 
## Step 4: Test that the token works
 
1. Install the library: `pip install pyTelegramBotAPI requests`
2. Run a minimal script:
   ```python
   import telebot
   bot = telebot.TeleBot(TOKEN)
 
   @bot.message_handler(commands=["start"])
   def start(message):
       bot.reply_to(message, "It works!")
 
   bot.infinity_polling()
   ```
3. Open your bot in Telegram (search its username) and send `/start`. If it replies, the token is correct.
 
## Step 5: Useful BotFather commands
 
| Command | What it does |
|---|---|
| `/mybots` | Lists your bots and lets you manage them |
| `/token` | Shows the current token of a bot |
| `/revoke` | Generates a new token and disables the old one |
| `/setdescription` | Sets the text shown before a user presses Start |
| `/setcommands` | Sets the command menu (for example `/weather - get weather`) |
| `/deletebot` | Permanently deletes a bot |
 
**If your token is leaked:** send `/revoke` to BotFather, choose your bot, and update the new token in your project.
 
## Common problems
 
| Problem | Likely cause and fix |
|---|---|
| `Unauthorized` error | The token is wrong or was revoked. Copy it again with `/token`. |
| Bot does not reply | The script is not running, or there is a typo in the command name. |
| Username rejected | It is taken, or it does not end with `bot`. Try another name. |
| Two scripts fight over updates | Only one running script can poll the same bot. Stop the other one. |
 
---
 
# Features Students Can Build with a Telegram Bot
 
Each idea below teaches a different part of programming. Start with the easiest and add features over time.
 
## Beginner (commands, text, and simple storage)
 
- **To-do list bot**: `/add`, `/list`, `/done`. Teaches lists, dictionaries and string handling.
- **Notes saver**: save a note with `/note` and show all notes with `/notes`.
- **Quote or joke bot**: send a random quote or joke on `/quote`. Teaches the `random` module.
- **Simple calculator**: `/calc 12 * 7` returns the answer. Teaches parsing input and error handling.
- **Birthday reminder**: store names and dates and send a message on the right day.
 
## Intermediate (APIs, files, and scheduling)
 
- **Weather bot**: the project you already have, using the wttr.in API.
- **Currency converter**: convert money using a free exchange-rate API.
- **Expense tracker**: log spending with `/spend 250 food`, save it to a CSV file, and show a monthly total.
- **Study timer (Pomodoro)**: send a message after 25 minutes of focus and after 5 minutes of break. Teaches threads or scheduling.
- **Daily news headlines**: fetch headlines from a news API and send them every morning.
- **Habit tracker**: users check in each day and the bot shows streaks.
- **Flashcard quiz**: ask a question, check the answer, and keep a score in a database.
- **Movie or book search**: use a public API such as OMDb or Open Library.
- **URL shortener or link checker**: check whether links are working and report the status.
 
## Advanced (databases, buttons, AI, and deployment)
 
- **Inline keyboard menus**: buttons such as "Yes / No" or a multi-step form. Teaches callback queries.
- **Polls and voting bot**: create a poll in a group and show results.
- **Group moderator**: delete messages with banned words and welcome new members.
- **Translator bot**: translate messages with a translation API.
- **AI study assistant**: connect to an AI API so students can ask questions or get summaries.
- **Stock or crypto price tracker**: send alerts when a price crosses a limit.
- **Job or internship alert bot**: scrape or read a public job feed and notify subscribers.
- **Multi-user bot with a database**: store each user's data in SQLite or PostgreSQL, and use webhooks instead of polling.
- **Deploy to the cloud**: run the bot 24/7 on a free-tier server such as Render, Railway, or a Raspberry Pi.
 
## Skills students practise
 
- Working with APIs and JSON
- Reading and writing files (CSV, JSON)
- Databases (SQLite, then PostgreSQL)
- Decorators, functions, and clean code structure
- Error handling and logging
- Environment variables and secrets management
- Deployment and running services in the background
 
## Tips for a good project
 
1. Start with one command that works end to end.
2. Add one feature at a time and test after each change.
3. Write a README with setup steps and a list of commands.
4. Never commit your token. Check `.gitignore` before your first push.
 