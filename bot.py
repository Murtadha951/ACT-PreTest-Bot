# -*- coding: utf-8 -*-
"""
ACT Pre-Test Telegram Bot
Al-Ahsa College of Technology (ACT) - General Studies Department

A diagnostic pre-test bot (NOT graded) with 21 mixed questions:
7 Physics 101 + 7 Technical English 1 + 7 Mathematics 121.

Run: python bot.py
Needs environment variables:
  BOT_TOKEN               - Telegram bot token (from BotFather)
  GOOGLE_CREDENTIALS_JSON  - (optional) service account JSON, one line
  GOOGLE_SHEET_ID          - (optional) target Google Sheet ID
  ADMIN_IDS                - (optional) comma-separated Telegram user IDs allowed to use /results
"""

import os
import logging

from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    MessageHandler,
    ConversationHandler,
    ContextTypes,
    filters,
)

from questions import QUESTIONS, SUBJECT_LABELS_AR
import sheets

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)

# Conversation states
ASK_NAME, ANSWERING = range(2)

WELCOME_TEXT = (
    "الاختبار القبلي – القسم العام\n\n"
    "هذا اختبار قبلي تشخيصي لقياس مستوى المتدربين قبل بداية المقرر.\n"
    "لا توجد عليه درجات أو نجاح/رسوب، والنتيجة تستخدم فقط لمعرفة مستوى التعلّم."
)


# ---------- Helpers ----------

def build_question_keyboard(q_index: int) -> InlineKeyboardMarkup:
    q = QUESTIONS[q_index]
    buttons = []
    for letter in ["A", "B", "C", "D"]:
        text = f"{letter}. {q['choices'][letter]}"
        buttons.append(
            [InlineKeyboardButton(text, callback_data=f"ans:{q_index}:{letter}")]
        )
    return InlineKeyboardMarkup(buttons)


def question_message_text(q_index: int) -> str:
    total = len(QUESTIONS)
    q = QUESTIONS[q_index]
    return f"السؤال {q_index + 1} من {total}\n\n{q['text']}"


async def send_question(target, context, q_index: int):
    """Send question q_index as a new message."""
    await target.reply_text(
        question_message_text(q_index),
        reply_markup=build_question_keyboard(q_index),
    )


# ---------- Handlers ----------

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data.clear()
    keyboard = InlineKeyboardMarkup(
        [[InlineKeyboardButton("ابدأ الاختبار", callback_data="begin")]]
    )
    await update.message.reply_text(WELCOME_TEXT, reply_markup=keyboard)
    return ConversationHandler.END


async def begin_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    await query.edit_message_reply_markup(reply_markup=None)
    await query.message.reply_text("الرجاء إدخال اسمك الكامل:")
    return ASK_NAME


async def receive_name(update: Update, context: ContextTypes.DEFAULT_TYPE):
    name = update.message.text.strip()
    if not name:
        await update.message.reply_text("الرجاء إدخال اسم صحيح:")
        return ASK_NAME

    context.user_data["name"] = name
    context.user_data["answers"] = {}  # q_index -> letter
    context.user_data["current_q"] = 0

    await update.message.reply_text(f"شكرًا لك، {name}. سنبدأ الاختبار الآن.")
    await send_question(update.message, context, 0)
    return ANSWERING


async def answer_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    _, q_index_str, letter = query.data.split(":")
    q_index = int(q_index_str)

    current_q = context.user_data.get("current_q")
    # Ignore taps on old / already-answered questions (prevents double submit)
    if current_q is None or q_index != current_q:
        await query.answer("تم استلام إجابتك مسبقًا لهذا السؤال.", show_alert=False)
        return ANSWERING

    # Record the answer and lock this question's buttons
    context.user_data["answers"][q_index] = letter
    q = QUESTIONS[q_index]
    chosen_text = f"{letter}. {q['choices'][letter]}"
    await query.edit_message_text(
        f"{question_message_text(q_index)}\n\nإجابتك: {chosen_text} ✅"
    )

    next_q = q_index + 1
    if next_q < len(QUESTIONS):
        context.user_data["current_q"] = next_q
        await send_question(query.message, context, next_q)
        return ANSWERING
    else:
        await finish_test(query.message, context)
        return ConversationHandler.END


async def finish_test(message, context: ContextTypes.DEFAULT_TYPE):
    answers = context.user_data.get("answers", {})
    name = context.user_data.get("name", "غير معروف")

    subject_correct = {"Physics": 0, "English": 0, "Math": 0}
    subject_total = {"Physics": 0, "English": 0, "Math": 0}

    for i, q in enumerate(QUESTIONS):
        subject_total[q["subject"]] += 1
        if answers.get(i) == q["correct"]:
            subject_correct[q["subject"]] += 1

    total_correct = sum(subject_correct.values())
    total_questions = len(QUESTIONS)
    overall_pct = (total_correct / total_questions) * 100

    def pct(subject):
        t = subject_total[subject]
        return (subject_correct[subject] / t) * 100 if t else 0

    result_text = (
        "انتهى الاختبار! 🎉\n\n"
        f"النتيجة الإجمالية: {total_correct} / {total_questions} "
        f"({overall_pct:.1f}%)\n\n"
        f"{SUBJECT_LABELS_AR['Physics']}: "
        f"{subject_correct['Physics']} / {subject_total['Physics']} "
        f"({pct('Physics'):.1f}%)\n"
        f"{SUBJECT_LABELS_AR['English']}: "
        f"{subject_correct['English']} / {subject_total['English']} "
        f"({pct('English'):.1f}%)\n"
        f"{SUBJECT_LABELS_AR['Math']}: "
        f"{subject_correct['Math']} / {subject_total['Math']} "
        f"({pct('Math'):.1f}%)\n\n"
        "تذكير: هذا اختبار تشخيصي فقط ولا يُحتسب كدرجة في المقرر."
    )

    await message.reply_text(result_text)

    saved = sheets.save_result(
        name=name,
        physics=subject_correct["Physics"],
        english=subject_correct["English"],
        math=subject_correct["Math"],
        total=total_correct,
        percentage=overall_pct,
    )
    if not saved:
        logger.warning("Result for %s was NOT saved to Google Sheets.", name)


async def cancel(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data.clear()
    await update.message.reply_text("تم إلغاء الاختبار. أرسل /start للبدء من جديد.")
    return ConversationHandler.END


async def results_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Simple admin command: shows a link reminder to the Google Sheet."""
    admin_ids = os.environ.get("ADMIN_IDS", "")
    allowed = [x.strip() for x in admin_ids.split(",") if x.strip()]
    user_id = str(update.effective_user.id)

    if allowed and user_id not in allowed:
        await update.message.reply_text("هذا الأمر مخصص للمشرفين فقط.")
        return

    sheet_id = os.environ.get("GOOGLE_SHEET_ID")
    if sheet_id:
        url = f"https://docs.google.com/spreadsheets/d/{sheet_id}/edit"
        await update.message.reply_text(f"جميع النتائج محفوظة هنا:\n{url}")
    else:
        await update.message.reply_text("لم يتم ربط Google Sheets بعد.")


async def my_id_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Utility command so the college admin can find their own Telegram ID."""
    await update.message.reply_text(f"Your Telegram user ID: {update.effective_user.id}")


def main():
    token = os.environ.get("BOT_TOKEN")
    if not token:
        raise RuntimeError(
            "BOT_TOKEN environment variable is not set. "
            "Set it in Render's Environment tab, never in the code."
        )

    application = Application.builder().token(token).build()

    conv_handler = ConversationHandler(
        entry_points=[
            CommandHandler("start", start),
            CallbackQueryHandler(begin_callback, pattern=r"^begin$"),
        ],
        states={
            ASK_NAME: [MessageHandler(filters.TEXT & ~filters.COMMAND, receive_name)],
            ANSWERING: [CallbackQueryHandler(answer_callback, pattern=r"^ans:")],
        },
        fallbacks=[CommandHandler("cancel", cancel)],
        per_message=False,
    )

    application.add_handler(conv_handler)
    application.add_handler(CommandHandler("results", results_command))
    application.add_handler(CommandHandler("myid", my_id_command))

    logger.info("ACT Pre-Test Bot starting...")
    application.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()
