import logging
import os
from telegram import Update, ReplyKeyboardMarkup, ReplyKeyboardRemove
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# إعدادات التسجيل
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

# التوكن (من متغير البيئة أو مكتوب مباشرة)
BOT_TOKEN = os.environ.get("BOT_TOKEN") or "ضع_توكن_البوت_هنا"

# القوائم الثابتة
DEPARTMENTS = ["قسم IT", "قسم الذكاء الاصطناعي", "قسم هندسة معمارية", "قسم هندسة حاسوب", "قسم الأمن السيبراني"]
LEVELS = ["المستوى الأول", "المستوى الثاني", "المستوى الثالث", "المستوى الرابع"]
SEMESTERS = ["الترم الأول", "الترم الثاني"]
CONTENT_TYPES = ["عملي", "نظري"]
MATERIAL_TYPES = ["مالزم", "مراجع", "ملخصات", "كورسات"]

# أمر البدء
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.message.from_user
    context.user_data.clear()
    welcome_text = f"""
🎓 أهلاً بك {user.first_name} في 
Engineering & IT Services - Al-Saeed University

📚 خدمة طلاب كلية الهندسة وتكنولوجيا المعلومات
اختر القسم من القائمة أدناه 👇
"""
    keyboard = [[dept] for dept in DEPARTMENTS]
    reply_markup = ReplyKeyboardMarkup(keyboard, one_time_keyboard=True, resize_keyboard=True)
    await update.message.reply_text(welcome_text, reply_markup=reply_markup)

# معالجة الرسائل (اختيارات المستخدم)
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    user_data = context.user_data

    # اختيار القسم
    if text in DEPARTMENTS:
        user_data['department'] = text
        keyboard = [[lvl] for lvl in LEVELS]
        reply_markup = ReplyKeyboardMarkup(keyboard, one_time_keyboard=True, resize_keyboard=True)
        await update.message.reply_text(
            f"✅ تم اختيار القسم: {text}\n\n📊 اختر المستوى:",
            reply_markup=reply_markup
        )

    # اختيار المستوى
    elif text in LEVELS:
        user_data['level'] = text
        keyboard = [[sem] for sem in SEMESTERS]
        reply_markup = ReplyKeyboardMarkup(keyboard, one_time_keyboard=True, resize_keyboard=True)
        await update.message.reply_text(
            f"✅ القسم: {user_data.get('department')}\n✅ تم اختيار المستوى: {text}\n\n📅 اختر الفصل الدراسي:",
            reply_markup=reply_markup
        )

    # اختيار الفصل الدراسي
    elif text in SEMESTERS:
        user_data['semester'] = text
        keyboard = [[c] for c in CONTENT_TYPES]
        reply_markup = ReplyKeyboardMarkup(keyboard, one_time_keyboard=True, resize_keyboard=True)
        await update.message.reply_text(
            f"✅ القسم: {user_data.get('department')}\n✅ المستوى: {user_data.get('level')}\n✅ تم اختيار الفصل: {text}\n\n📖 اختر نوع المحتوى:",
            reply_markup=reply_markup
        )

    # اختيار نوع المحتوى
    elif text in CONTENT_TYPES:
        user_data['content_type'] = text
        keyboard = [[m] for m in MATERIAL_TYPES]
        reply_markup = ReplyKeyboardMarkup(keyboard, one_time_keyboard=True, resize_keyboard=True)
        await update.message.reply_text(
            f"✅ القسم: {user_data.get('department')}\n✅ المستوى: {user_data.get('level')}\n✅ الفصل: {user_data.get('semester')}\n✅ تم اختيار نوع المحتوى: {text}\n\n📁 اختر نوع المادة:",
            reply_markup=reply_markup
        )

    # اختيار نوع المادة
    elif text in MATERIAL_TYPES:
        user_data['material_type'] = text
        result_text = f"""
🎯 تم اختيار المعايير:

🏫 القسم: {user_data.get('department')}
📊 المستوى: {user_data.get('level')}
📅 الفصل: {user_data.get('semester')}
📖 نوع المحتوى: {user_data.get('content_type')}
📁 نوع المادة: {user_data.get('material_type')}

✅ الآن يمكنك البحث في المواد المتاحة
🔍 سيتم إضافة وظيفة التحميل قريباً

💡 *للبحث مرة أخرى، أرسل /start*
"""
        await update.message.reply_text(result_text, reply_markup=ReplyKeyboardRemove())

    # في حال إدخال غير معروف
    else:
        await update.message.reply_text("❌ خيار غير معروف، أرسل /start للبدء من جديد.", reply_markup=ReplyKeyboardRemove())

# أمر المساعدة
async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    help_text = """
🆘 أوامر البوت:
/start - بدء استخدام البوت 🚀
/help - عرض هذه المساعدة ❓

📞 للتواصل والدعم:
تواصل مع إدارة النظام للاستفسارات التقنية
"""
    await update.message.reply_text(help_text)

# تشغيل التطبيق
def main():
    application = Application.builder().token(BOT_TOKEN).build()
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    print("🤖 البوت يعمل الآن على Render! 24/7")
    print("📲 اذهب إلى: t.me/The_distinguished_ones_bot")
    application.run_polling()

if __name__ == "__main__":
    main()
