import os
from flask import Flask, request
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler

TOKEN = os.environ["BOT_TOKEN"]

app = Flask(__name__)

telegram_app = Application.builder().token(TOKEN).updater(None).build()


async def start(update, context):
    keyboard = [
        [
            InlineKeyboardButton("👤 Tài khoản", callback_data="account"),
            InlineKeyboardButton("🛒 Cửa hàng", callback_data="shop")
        ],
        [
            InlineKeyboardButton("💳 Nạp tiền", callback_data="deposit"),
            InlineKeyboardButton("📊 Lịch sử mua", callback_data="history")
        ],
        [
            InlineKeyboardButton("🎫 Mua Cert", callback_data="cert"),
            InlineKeyboardButton("📥 Tải File", callback_data="files")
        ],
        [
            InlineKeyboardButton("💬 Hỗ trợ / Liên hệ", callback_data="support")
        ]
    ]

    await update.message.reply_text(
        "🌸 CHÀO MỪNG BẠN ĐẾN VỚI BOT\n\n"
        "👑 Admin: @Nuyhday\n"
        "💳 Tổng nạp: 0đ\n"
        "💰 Số dư: 0đ",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )


async def button(update, context):
    query = update.callback_query
    await query.answer()

    texts = {
        "account": "👤 TÀI KHOẢN\n\n💰 Số dư: 0đ\n💳 Tổng nạp: 0đ",
        "shop": "🛒 CỬA HÀNG\n\nChưa có sản phẩm.",
        "deposit": "💳 NẠP TIỀN\n\nChưa cấu hình phương thức nạp.",
        "history": "📊 LỊCH SỬ MUA\n\nBạn chưa có giao dịch.",
        "cert": "🎫 MUA CERT\n\nChưa có sản phẩm.",
        "files": "📥 TẢI FILE\n\nChưa có file.",
        "support": "💬 HỖ TRỢ\n\nLiên hệ admin: @Nuyhday"
    }

    await query.edit_message_text(texts.get(query.data, "Không tìm thấy."))


telegram_app.add_handler(CommandHandler("start", start))
telegram_app.add_handler(CallbackQueryHandler(button))


@app.route("/webhook", methods=["POST"])
async def webhook():
    update = Update.de_json(request.get_json(), telegram_app.bot)
    await telegram_app.process_update(update)
    return "OK"


@app.route("/", methods=["GET"])
def home():
    return "Bot is running"


if __name__ == "__main__":
    import asyncio

    async def main():
        await telegram_app.initialize()
        await telegram_app.start()

        from hypercorn.asyncio import serve
        from hypercorn.config import Config

        config = Config()
        config.bind = ["0.0.0.0:10000"]

        await serve(app, config)

    asyncio.run(main())
