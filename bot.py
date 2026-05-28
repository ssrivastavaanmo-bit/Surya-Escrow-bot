from pyrogram import Client, filters
from pyrogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from datetime import datetime
import random
import string

api_id = 38977169
api_hash = "39780ae25693b15b64648591faba91b3"
bot_token = "8475510288:AAHpbXpb7aTSB4veZcrQFCjvQaJ-y3cD6g0"

app = Client(
    "escrowbot",
    api_id=api_id,
    api_hash=api_hash,
    bot_token=bot_token
)

trade_count = 0

def trade_id():
    return ''.join(random.choices(string.ascii_uppercase + string.digits, k=8))

# PAYMENT RECEIVED
@app.on_message(filters.command("add"))
async def add_payment(client, message):

    if not message.reply_to_message:
        return await message.reply("❌ Reply to form.")

    try:
        amount = message.text.split(maxsplit=1)[1]
    except:
        return await message.reply("❌ Usage: /add amount")

    tid = trade_id()

    form_link = f"https://t.me/c/{str(message.chat.id)[4:]}/{message.reply_to_message.id}"

    text = f"""
💸 PAYMENT RECEIVED ✅

━━━━━━━━━━━━━━
🆔 Trade ID : #{tid}
💰 Amount : ₹{amount}
🛡 Escrower : @{message.from_user.username}
⏰ Time : {datetime.now().strftime('%d %b %Y, %I:%M %p')}
━━━━━━━━━━━━━━
"""

    buttons = InlineKeyboardMarkup(
        [
            [
                InlineKeyboardButton(
                    "📄 VIEW FORM",
                    url=form_link
                )
            ]
        ]
    )

    await message.reply(
        text,
        reply_markup=buttons
    )

# DONE COMMAND
@app.on_message(filters.command("done"))
async def done_trade(client, message):

    if not message.reply_to_message:
        return await message.reply("❌ Reply to form.")

    try:
        amount = message.text.split(maxsplit=1)[1]
    except:
        return await message.reply("❌ Usage: /done amount")

    tid = trade_id()

    buttons = InlineKeyboardMarkup(
        [
            [
                InlineKeyboardButton(
                    "✅ RELEASE",
                    callback_data=f"release_{amount}_{tid}"
                ),
                InlineKeyboardButton(
                    "♻️ REFUND",
                    callback_data=f"refund_{amount}_{tid}"
                )
            ]
        ]
    )

    await message.reply(
        "Choose action 👇",
        reply_markup=buttons
    )

# RELEASE BUTTON
@app.on_callback_query(filters.regex("^release"))
async def release_button(client, callback_query):

    global trade_count

    trade_count += 1

    data = callback_query.data.split("_")

    amount = data[1]
    tid = data[2]

    form_link = f"https://t.me/c/{str(callback_query.message.chat.id)[4:]}/{callback_query.message.reply_to_message.id}"

    text = f"""
✅ DEAL RELEASED

━━━━━━━━━━━━━━
🆔 Trade ID : #{tid}
💰 Amount : ₹{amount}
🛡 Escrower : @{callback_query.from_user.username}
⏰ Time : {datetime.now().strftime('%d %b %Y, %I:%M %p')}
━━━━━━━━━━━━━━
"""

    buttons = InlineKeyboardMarkup(
        [
            [
                InlineKeyboardButton(
                    "📄 VIEW FORM",
                    url=form_link
                )
            ]
        ]
    )

    msg = await callback_query.message.reply(
        text,
        reply_markup=buttons
    )

    try:
        await callback_query.message.chat.pin_message(msg.id)
    except:
        pass

# REFUND BUTTON
@app.on_callback_query(filters.regex("^refund"))
async def refund_button(client, callback_query):

    global trade_count

    trade_count += 1

    data = callback_query.data.split("_")

    amount = data[1]
    tid = data[2]

    form_link = f"https://t.me/c/{str(callback_query.message.chat.id)[4:]}/{callback_query.message.reply_to_message.id}"

    text = f"""
♻️ DEAL REFUNDED

━━━━━━━━━━━━━━
🆔 Trade ID : #{tid}
💰 Amount : ₹{amount}
🛡 Escrower : @{callback_query.from_user.username}
⏰ Time : {datetime.now().strftime('%d %b %Y, %I:%M %p')}
━━━━━━━━━━━━━━
"""

    buttons = InlineKeyboardMarkup(
        [
            [
                InlineKeyboardButton(
                    "📄 VIEW FORM",
                    url=form_link
                )
            ]
        ]
    )

    msg = await callback_query.message.reply(
        text,
        reply_markup=buttons
    )

    try:
        await callback_query.message.chat.pin_message(msg.id)
    except:
        pass

print("Bot Started 😭🔥")

app.run()
