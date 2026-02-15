import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes

CHANNEL_USERNAME = "@Cypto_Angel
ADMIN_USERNAME = "@crypto_angel_ADMIN"
WHATSAPP_LINK = "https://whatsapp.com/channel/0029VbC1bPNJENy8Nm4fGM3O"
TIKTOK_LINK = "crypto.angel572"
GROUP_LINK = "https://t.me/+f3xRtixcqY5jYjYx"

# Bot token from Railway environment variable
TOKEN = os.environ.get("BOT_TOKEN")

# START /start command
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("🚀 Start Onboarding", callback_data="onboarding")],
        [InlineKeyboardButton("📩 Chat Admin", url=f"https://t.me/{@crypto_angel_ADMIN}")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text(
        "Welcome to Trade With Crypto Angel 💹\n\n"
        "This bot will guide you step-by-step.\n"
        "Serious individuals only.\n\n"
        "Click below to begin.",
        reply_markup=reply_markup
    )

# ONBOARDING
async def onboarding(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    keyboard = [
        [InlineKeyboardButton("📢 Join Telegram Channel", url=f"https://t.me/{@Cypto_Angel[1:]}")],
        [InlineKeyboardButton("✅ I Have Joined", callback_data="check_sub")],
        [InlineKeyboardButton("📩 Chat Admin", url=f"https://t.me/{@crypto_angel_ADMIN}")],
        [InlineKeyboardButton("📱 WhatsApp", url=https://whatsapp.com/channel/0029VbC1bPNJENy8Nm4fGM3O)],
        [InlineKeyboardButton("🎵 TikTok", url=https://www.tiktok.com/@crypto.angel572?_r=1&_t=ZP-93wvlrJtI35)],
        [InlineKeyboardButton("👥 Join Group", url=https://t.me/+f3xRtixcqY5jYjYx)]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await query.edit_message_text(
        "Before proceeding, please join our official platforms.\n\n"
        "Once done, click 'I Have Joined'.",
        reply_markup=reply_markup
    )

# CHECK SUBSCRIPTION
async def check_subscription(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    user_id = query.from_user.id
    member = await context.bot.get_chat_member(@Cypto_Angel, user_id)
    if member.status in ["member", "administrator", "creator"]:
        keyboard = [
            [InlineKeyboardButton("📊 How It Works", callback_data="howitworks")],
            [InlineKeyboardButton("🧾 View Rules", callback_data="rules")],
            [InlineKeyboardButton("📩 Chat Admin", url=f"https://t.me/{@crypto_angel_ADMIN}")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        await query.edit_message_text(
            "Welcome to Trade With Crypto Angel.\n\n"
            "We focus on structured trading, discipline, and consistency.",
            reply_markup=reply_markup
        )
    else:
        await query.answer("Please join the Telegram channel first.", show_alert=True)

# HOW IT WORKS
async def how_it_works(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    await query.edit_message_text(
        "🧠 How It Works:\n\n"
        "• Rule-based structured trading\n"
        "• Risk management focus\n"
        "• Clear entry & exit points\n"
        "• Beginner-friendly guidance\n\n"
        "Consistency and discipline are key 💹"
    )

# RULES
async def rules(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    await query.edit_message_text(
        "🧾 Rules:\n\n"
        "1️⃣ Serious traders only\n"
        "2️⃣ No spam, jokes, or off-topic messages\n"
        "3️⃣ No external promotions or links\n"
        "4️⃣ Follow instructions carefully\n"
        "5️⃣ Questions are welcome\n"
        "6️⃣ Disruptions may lead to removal\n\n"
        "Discipline creates growth. Focus builds results."
    )

# MAIN APPLICATION
app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(onboarding, pattern="onboarding"))
app.add_handler(CallbackQueryHandler(check_subscription, pattern="check_sub"))
app.add_handler(CallbackQueryHandler(how_it_works, pattern="howitworks"))
app.add_handler(CallbackQueryHandler(rules, pattern="rules"))

app.run_polling()# This is a basic workflow to help you get started with Actions

name: CI

# Controls when the workflow will run
on:
  # Triggers the workflow on push or pull request events but only for the "main" branch
  push:
    branches: [ "main" ]
  pull_request:
    branches: [ "main" ]

  # Allows you to run this workflow manually from the Actions tab
  workflow_dispatch:

# A workflow run is made up of one or more jobs that can run sequentially or in parallel
jobs:
  # This workflow contains a single job called "build"
  build:
    # The type of runner that the job will run on
    runs-on: ubuntu-latest

    # Steps represent a sequence of tasks that will be executed as part of the job
    steps:
      # Checks-out your repository under $GITHUB_WORKSPACE, so your job can access it
      - uses: actions/checkout@v4

      # Runs a single command using the runners shell
      - name: Run a one-line script
        run: echo Hello, world!

      # Runs a set of commands using the runners shell
      - name: Run a multi-line script
        run: |
          echo Add other actions to build,
          echo test, and deploy your project.
