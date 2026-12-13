import os
import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup, WebAppInfo
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

# Enable logging
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", level=logging.INFO
)
logger = logging.getLogger(__name__)

# Environment Variables (Set these in Railway)
BOT_TOKEN = os.getenv("BOT_TOKEN")
GAME_PORTAL_URL = os.getenv("GAME_PORTAL_URL", "https://example.com")
SUPPORT_USERNAME = os.getenv("SUPPORT_USERNAME", "https://t.me/telegram")


def main_menu_keyboard() -> InlineKeyboardMarkup:
    keyboard = [
        [
            InlineKeyboardButton(
                "🎮 ចូលលេងហ្គេម (Play Games)",
                web_app=WebAppInfo(url=GAME_PORTAL_URL),
            )
        ],
        [
            InlineKeyboardButton("🕹 ប្រភេទហ្គេម (Categories)", callback_data="games"),
            InlineKeyboardButton("ℹ️ អំពីយើង (Info)", callback_data="info"),
        ],
        [
            InlineKeyboardButton("👨‍💻 ជំនួយការ 24h (Support)", url=SUPPORT_USERNAME)
        ],
    ]
    return InlineKeyboardMarkup(keyboard)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    welcome_text = (
        "🏆 **សូមស្វាគមន៍មកកាន់ SB24** 🏆\n\n"
        "សេវាកម្មកម្សាន្ត 24h ទំនុកចិត្ត និងសុវត្ថិភាព 100% ✅\n\n"
        "សូមជ្រើសរើសម៉ឺនុយខាងក្រោមដើម្បីចាប់ផ្តើមបទពិសោធន៍របស់អ្នក៖"
    )
    if update.message:
        await update.message.reply_text(
            welcome_text, reply_markup=main_menu_keyboard(), parse_mode="Markdown"
        )
    elif update.callback_query:
        await update.callback_query.edit_message_text(
            welcome_text, reply_markup=main_menu_keyboard(), parse_mode="Markdown"
        )


async def games_menu(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    text = (
        "🕹 **បញ្ជីហ្គេមកម្សាន្ត SB24**\n\n"
        "• 🎰 Arcade & Spin Games\n"
        "• 🃏 Card & Strategy Games\n"
        "• ⚽ Sports Simulation\n"
        "• 🐟 Fishing & Mini Games\n\n"
        "ចុចប៊ូតុងខាងក្រោមដើម្បីបើកកម្មវិធីហ្គេម៖"
    )
    keyboard = [
        [
            InlineKeyboardButton(
                "🚀 បើកហ្គេមឥឡូវនេះ (Launch)",
                web_app=WebAppInfo(url=GAME_PORTAL_URL),
            )
        ],
        [InlineKeyboardButton("🔙 ត្រឡប់ក្រោយ (Back)", callback_data="back_main")],
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)

    if update.message:
        await update.message.reply_text(
            text, reply_markup=reply_markup, parse_mode="Markdown"
        )
    elif update.callback_query:
        await update.callback_query.edit_message_text(
            text, reply_markup=reply_markup, parse_mode="Markdown"
        )


async def info_menu(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    text = (
        "ℹ️ **អំពីសេវាកម្ម SB24**\n\n"
        "✅ ដំណើរការស្វ័យប្រវត្តិ រហ័សទាន់ចិត្ត\n"
        "✅ ប្រព័ន្ធការពារសុវត្ថិភាពទិន្នន័យ 100%\n"
        "✅ ក្រុមការងារបម្រើសេវាកម្ម 24 ម៉ោង\n\n"
        "ប្រសិនបើមានចម្ងល់ សូមទាក់ទងមកកាន់ផ្នែកជំនួយការរបស់យើង។"
    )
    keyboard = [
        [InlineKeyboardButton("👨‍💻 ទំនាក់ទំនងជំនួយការ", url=SUPPORT_USERNAME)],
        [InlineKeyboardButton("🔙 ត្រឡប់ក្រោយ (Back)", callback_data="back_main")],
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)

    if update.message:
        await update.message.reply_text(
            text, reply_markup=reply_markup, parse_mode="Markdown"
        )
    elif update.callback_query:
        await update.callback_query.edit_message_text(
            text, reply_markup=reply_markup, parse_mode="Markdown"
        )


async def support_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    keyboard = [[InlineKeyboardButton("💬 ជជែកជាមួយជំនួយការ 24h", url=SUPPORT_USERNAME)]]
    await update.message.reply_text(
        "👨‍💻 ក្រុមការងារ SB24 រង់ចាំបម្រើសេវាកម្ម 24 ម៉ោង។ សូមចុចខាងក្រោម៖",
        reply_markup=InlineKeyboardMarkup(keyboard),
    )


async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.callback_query
    await query.answer()

    if query.data == "games":
        await games_menu(update, context)
    elif query.data == "info":
        await info_menu(update, context)
    elif query.data == "back_main":
        await start(update, context)


def main() -> None:
    if not BOT_TOKEN:
        raise ValueError("BOT_TOKEN environment variable is missing!")

    application = Application.builder().token(BOT_TOKEN).build()

    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("games", games_menu))
    application.add_handler(CommandHandler("info", info_menu))
    application.add_handler(CommandHandler("support", support_command))
    application.add_handler(CallbackQueryHandler(button_handler))

    logger.info("SB24 Bot is running...")
    application.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()
