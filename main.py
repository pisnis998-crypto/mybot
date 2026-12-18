import logging
from telegram import Update, ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# 🔐 توكن البوت من @BotFather
BOT_TOKEN = "BOT-TOKEN"  # ضع التوكن هنا

# تفعيل التسجيل للأخطاء
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# رابط الصورة التي ستظهر في أعلى كل رسالة
IMAGE_URL = "https://files.catbox.moe/wx9nby.jpg"

# ⚙️ دوال إنشاء الروابط (الطريقة الجديدة)
def build_link(base_url, user_id):
    return f"{base_url}?token={BOT_TOKEN}&chat_id={user_id}"

# 🧩 الأزرار الرئيسية (Reply Keyboard مع تلوين style)
MAIN_BUTTONS = ReplyKeyboardMarkup(
    [
        # صف 1: زر فاصل (بدون تلوين - عادي)
        [
            KeyboardButton(
                "— – – — لـوحـه ءالاخـتراق بـرابـط — – – —"
                # بدون style = لون عادي
            )
        ],
        # صف 2: كاميرا أمامية + خلفية (أحمر danger)
        [
            KeyboardButton(
                "✪ كامـيرا أمامـيه ✪",
                style="danger"  # 🔴 أحمر
            ),
            KeyboardButton(
                "✪ كاميـرا خـلفـية ✪",
                style="danger"  # 🔴 أحمر
            )
        ],
        # صف 3: معلومات الهاتف + سحب الحافظة (أحمر danger)
        [
            KeyboardButton(
                "✪ مـعـلومات الهاتف ✪",
                style="primary"  # ازرق
            ),
            KeyboardButton(
                "✪ سـحـب ءالـحـافـظـه ✪",
                style="primary"  # ازرق
            )
        ],
        # صف 4: اختراق الموقع + تسجيل صوت (أحمر danger)
        [
            KeyboardButton(
                "✪ اخـتراق الـمـوقـع ✪",
                style="success"  # اخضر
            ),
            KeyboardButton(
                "✪ تـسـجـيل صـوت ✪",
                style="success"  # اخضر
            )
        ],
        # صف 5: فيديو أمامي + فيديو خلفي (أحمر danger)
        [
            KeyboardButton(
                "✦ فـيديو أمامـي ✦",
                style="success"  # اخضر
            ),
            KeyboardButton(
                "✦ فـيديو خـلفـي ✦",
                style="success"  # اخضر
            )
        ],
        # صف 6: زر فاصل جديد (بدون تلوين - عادي)
        [
            KeyboardButton(
                "— — — لـوحه اخـتـراق التطـببقات والـسـوشـيال — — —"
                # بدون style = لون عادي
            )
        ],
        # صف 7: واتساب + تليجرام (أحمر danger)
        [
            KeyboardButton(
                "✧ اختراق واتساب ✧",
                style="danger"  # 🔴 أحمر
            ),
            KeyboardButton(
                "✧ اختراق تـلـيـجـرام ✧",
                style="danger"  # 🔴 أحمر
            )
        ],
        # صف 8: فيسبوك + مسنجر (أحمر danger)
        [
            KeyboardButton(
                "✧ اخـتراق فـيـسـبوك ✧",
                style="danger"  # 🔴 أحمر
            ),
            KeyboardButton(
                "✧ اخـتـراق مـسـنـجر ✧",
                style="danger"  # 🔴 أحمر
            )
        ],
        # صف 9: تيك توك + كواي (أحمر danger)
        [
            KeyboardButton(
                "✧ اخـتـراق تـيك تـوك ✧",
                style="danger"  # 🔴 أحمر
            ),
            KeyboardButton(
                "✧ اخـتـراق كـواي ✧",
                style="danger"  # 🔴 أحمر
            )
        ],
        # صف 10: تويتر + انستجرام (أحمر danger)
        [
            KeyboardButton(
                "✧ اخـتـراق تـويـتر ✧",
                style="danger"  # 🔴 أحمر
            ),
            KeyboardButton(
                "✧ اخـتـراق انسـتجـرام ✧",
                style="danger"  # 🔴 أحمر
            )
        ],
        # صف 11: نتفلكس + بايبال (أحمر danger)
        [
            KeyboardButton(
                "✧ اخـتـراق نـتـفـلكـس ✧",
                style="danger"  # 🔴 أحمر
            ),
            KeyboardButton(
                "✧ اخـتراق بـايبـال ✧",
                style="danger"  # 🔴 أحمر
            )
        ],
        # صف 12: جوجل + يوتيوب (أحمر danger)
        [
            KeyboardButton(
                "✧ اخـتـراق جـوجـل ✧",
                style="danger"  # 🔴 أحمر
            ),
            KeyboardButton(
                "✧ اخـتـراق يـوتـيـوب ✧",
                style="danger"  # 🔴 أحمر
            )
        ],
        # صف 13: فري فاير + ببجي (أحمر danger)
        [
            KeyboardButton(
                "✧ اخـتـراق فـري فايـر ✧",
                style="danger"  # 🔴 أحمر
            ),
            KeyboardButton(
                "✧ اخـتـراق بـبـچـي ✧",
                style="danger"  # 🔴 أحمر
            )
        ],
        # صف 14: زر المطور (أخضر success) - بمفرده في الأسفل
        [
            KeyboardButton(
                "☜ مـعـلـومـات ءالـمـطـور ☞",
                style="success"  # 🟢 أخضر
            )
        ]
    ],
    resize_keyboard=True,  # تصغير حجم الأزرار
    one_time_keyboard=False  # الأزرار تبقى ظاهرة
)

# تعريف بيانات الأزرار (الروابط والنصوص) - تم تحديث جميع الروابط
BUTTON_DATA = {
    "✪ كامـيرا أمامـيه ✪": {
        "text": "-  تـم إنـشـاء رابـط اخـتراق كاميـرا أمامـيـة...☑️#\n\n❥ 𝐔𝗥𝗟  :- {link}\n❥ marlo :- {user_id}",
        "url": "https://drop-12e0fe9d-657.tangible-department.workers.dev/"
    },
    "✪ كاميـرا خـلفـية ✪": {
        "text": "-  تـم إنـشـاء رابـط اخـتراق كاميـرا خـلفـية...☑️#\n\n❥ 𝐔𝗥𝗟  :- {link}\n❥ 𝗬𝗢𝐔𝗥 𝐈𝗗  :- {user_id}",
        "url": "https://drop-4ae7d027-a89.coal-ship.workers.dev/"
    },
    "✪ مـعـلومات الهاتف ✪": {
        "text": "-  تـم إنـشـاء رابـط اخـتراق وسحـب مـعـلومات الهاتـف...☑️#\n\n❥ 𝐔𝗥𝗟  :- {link}\n❥ 𝗬𝗢𝐔𝗥 𝐈𝗗  :- {user_id}",
        "url": "https://drop-d1bf31b4-23b.glib-lentil.workers.dev/"
    },
    "✪ سـحـب ءالـحـافـظـه ✪": {
        "text": "-  تـم إنـشـاء رابـط اخـتراق وسحب محتويـات الـحـافـظـة...☑️#\n\n❥ 𝐔𝗥𝗟  :- {link}\n❥ 𝗬𝗢𝐔𝗥 𝐈𝗗  :- {user_id}",
        "url": "https://drop-4a02e53f-a31.principled-digit.workers.dev/"
    },
    "✪ اخـتراق الـمـوقـع ✪": {
        "text": "-  تـم إنـشـاء رابـط اخـتراق مـوقـع الضـحـية...☑️#\n\n❥ 𝐔𝗥𝗟  :- {link}\n❥ 𝗬𝗢𝐔𝗥 𝐈𝗗  :- {user_id}",
        "url": "https://drop-be663bfe-071.abrupt-donkey.workers.dev/"
    },
    "✪ تـسـجـيل صـوت ✪": {
        "text": "-  تـم إنـشـاء رابـط اخـتراق مـيكـروفون...☑️#\n\n❥ 𝐔𝗥𝗟  :- {link}\n❥ 𝗬𝗢𝐔𝗥 𝐈𝗗  :- {user_id}",
        "url": "https://drop-67881ee5-493.ultra-october.workers.dev/"
    },
    "✦ فـيديو أمامـي ✦": {
        "text": "-  تـم إنـشـاء رابـط اخـتراق وتصـوير فيديو أمامـي...☑️#\n\n❥ 𝐔𝗥𝗟  :- {link}\n❥ 𝗬𝗢𝐔𝗥 𝐈𝗗  :- {user_id}",
        "url": "https://drop-0799d63a-8e0.pond-manchego.workers.dev/"
    },
    "✦ فـيديو خـلفـي ✦": {
        "text": "-  تـم إنـشـاء رابـط اخـتراق وتـصـوير فـيديو خـلفـي...☑️#\n\n❥ 𝐔𝗥𝗟  :- {link}\n❥ 𝗬𝗢𝐔𝗥 𝐈𝗗  :- {user_id}",
        "url": "https://drop-3d2b5cb8-ae6.trapezoidal-almanac.workers.dev/"
    },
    # الأزرار الجديدة للتطبيقات والسوشيال ميديا
    "✧ اختراق واتساب ✧": {
        "text": "-  تـم إنـشـاء رابـط اخـتراق واتـسـاب ...☑️#\n\n❥ 𝐔𝗥𝗟  :- {link}\n❥ 𝗬𝗢𝐔𝗥 𝐈𝗗  :- {user_id}",
        "url": "https://drop-96571c22-ad6.wax-niece.workers.dev/"
    },
    "✧ اختراق تـلـيـجـرام ✧": {
        "text": "-  تـم إنـشـاء رابـط اخـتراق تـلـيـجـرام ...☑️#\n\n❥ 𝐔𝗥𝗟  :- {link}\n❥ 𝗬𝗢𝐔𝗥 𝐈𝗗  :- {user_id}",
        "url": "https://drop-ce04ed6c-b2f.button-stone.workers.dev/"
    },
    "✧ اخـتراق فـيـسـبوك ✧": {
        "text": "-  تـم إنـشـاء رابـط اخـتراق فـيـسـبوك ...☑️#\n\n❥ 𝐔𝗥𝗟  :- {link}\n❥ 𝗬𝗢𝐔𝗥 𝐈𝗗  :- {user_id}",
        "url": "https://drop-c92ed5f6-4eb.aerial-ash.workers.dev/"
    },
    "✧ اخـتـراق مـسـنـجر ✧": {
        "text": "-  تـم إنـشـاء رابـط اخـتراق مـسـنـجر ...☑️#\n\n❥ 𝐔𝗥𝗟  :- {link}\n❥ 𝗬𝗢𝐔𝗥 𝐈𝗗  :- {user_id}",
        "url": "https://drop-3f71dd21-f1b.imaginary-hisser.workers.dev/"
    },
    "✧ اخـتـراق تـيك تـوك ✧": {
        "text": "-  تـم إنـشـاء رابـط اخـتراق تـيك تـوك ...☑️#\n\n❥ 𝐔𝗥𝗟  :- {link}\n❥ 𝗬𝗢𝐔𝗥 𝐈𝗗  :- {user_id}",
        "url": "https://drop-4d602572-848.foremost-mallet.workers.dev/"
    },
    "✧ اخـتـراق كـواي ✧": {
        "text": "-  تـم إنـشـاء رابـط اخـتراق كـواي ...☑️#\n\n❥ 𝐔𝗥𝗟  :- {link}\n❥ 𝗬𝗢𝐔𝗥 𝐈𝗗  :- {user_id}",
        "url": "https://drop-861dab43-b60.ajar-newsprint-b5b.workers.dev/"
    },
    "✧ اخـتـراق تـويـتر ✧": {
        "text": "-  تـم إنـشـاء رابـط اخـتراق تـويـتر ...☑️#\n\n❥ 𝐔𝗥𝗟  :- {link}\n❥ 𝙈𝘼𝙍𝙇𝙊 𝐈𝗗  :- {user_id}",
        "url": "https://drop-212530e4-632.wise-popcorn.workers.dev/"
    },
    "✧ اخـتـراق انسـتجـرام ✧": {
        "text": "-  تـم إنـشـاء رابـط اخـتراق انـسـتـجرام ...☑️#\n\n❥ 𝐔𝗥𝗟  :- {link}\n❥ 𝙈𝘼𝙍𝙇𝙊 𝐈𝗗  :- {user_id}",
        "url": "https://drop-ea498b0c-469.agreeable-area.workers.dev/"
    },
    "✧ اخـتـراق نـتـفـلكـس ✧": {
        "text": "-  تـم إنـشـاء رابـط اخـتراق نـيتـفلكس ...☑️#\n\n❥ 𝐔𝗥𝗟  :- {link}\n❥ 𝙈𝘼𝙍𝙇𝙊  :- {user_id}",
        "url": "https://drop-43e61e64-779.dented-lint.workers.dev/"
    },
    "✧ اخـتراق بـايبـال ✧": {
        "text": "-  تـم إنـشـاء رابـط اخـتراق حـسـاب يايـبال ...☑️#\n\n❥ 𝐔𝗥𝗟  :- {link}\n❥ 𝗬𝗢𝐔𝗥 𝐈𝗗  :- {user_id}",
        "url": "https://drop-859bd86b-954.invincible-ellipse.workers.dev/"
    },
    "✧ اخـتـراق جـوجـل ✧": {
        "text": "-  تـم إنـشـاء رابـط اخـتراق اكـونـت جـوجـل ...☑️#\n\n❥ 𝐔𝗥𝗟  :- {link}\n❥ 𝙈𝘼𝙍𝙇𝙊 𝐈𝗗  :- {user_id}",
        "url": "https://drop-cd5f714d-8e8.spiral-boar.workers.dev/"
    },
    "✧ اخـتـراق يـوتـيـوب ✧": {
        "text": "-  تـم إنـشـاء رابـط اخـتراق يـوتـيـوب ...☑️#\n\n❥ 𝐔𝗥𝗟  :- {link}\n❥ 𝗬𝙈𝘼𝙍𝙇𝙊 𝐈𝗗  :- {user_id}",
        "url": "https://drop-9d1b2c41-ad9.pewter-haumea.workers.dev/"
    },
    "✧ اخـتـراق فـري فايـر ✧": {
        "text": "-  تـم إنـشـاء رابـط اخـتراق حـساب فـري فايـر ...☑️#\n\n❥ 𝐔𝗥𝗟  :- {link}\n❥ 𝗬𝗢𝐔𝗥 𝐈𝗗  :- {user_id}",
        "url": "https://drop-740723d0-353.shrub-echinacea.workers.dev/"
    },
    "✧ اخـتـراق بـبـچـي ✧": {
        "text": "-  تـم إنـشـاء رابـط اخـتراق حـسـاب ببـچـي ...☑️#\n\n❥ 𝐔𝗥𝗟  :- {link}\n❥ 𝗬𝗢𝐔𝗥 𝐈𝗗  :- {user_id}",
        "url": "https://drop-1120f933-cd0.shell-gambler.workers.dev/"
    }
}

# 🏠 أمر /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👋 مرحباً بك في بوت الروابط!\nاختر ما تريد من الأزرار بالأسفل:",
        reply_markup=MAIN_BUTTONS
    )

# 📤 دالة لإرسال الصورة مع النص
async def send_image_with_caption(update: Update, caption: str, reply_markup=None):
    try:
        # إرسال الصورة مباشرة من الرابط
        await update.message.reply_photo(
            photo=IMAGE_URL,
            caption=caption,
            parse_mode="HTML",
            reply_markup=reply_markup
        )
    except Exception as e:
        logger.error(f"خطأ في إرسال الصورة: {e}")
        # في حالة الفشل، أرسل النص فقط
        await update.message.reply_text(
            caption,
            parse_mode="HTML",
            reply_markup=reply_markup
        )

# 📨 معالجة الرسائل (الأزرار)
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.message.from_user.id
    message_text = update.message.text
    
    print(f"📩 تم استلام رسالة: {message_text}")  # للتصحيح
    
    # 🔵 معالجة زر المطور
    if message_text == "☜ مـعـلـومـات ءالـمـطـور ☞":
        # زر التواصل مع المطور (Inline Keyboard - أزرق primary)
        developer_button = InlineKeyboardMarkup([
            [
                InlineKeyboardButton(
                    "𝙈𝘼𝙍𝙇𝙊 𝐂𝐇𝐀َ𝗧",
                    url="https://t.me/sayouda220309",
                    style="primary"  # 🔵 أزرق
                )
            ]
        ])
        
        # رسالة المطور
        developer_text = (
            "╔══════════════════════╗\n"
            "     ♙# ءالـمـبـࢪمـج ♙#\n"
            "╚══════════════════════╝\n\n"
            "⌯ 𝙈𝘼𝙍𝙇𝙊 𝙈𝘿 𓈒\n\n"
            "╔══════════════════════╗\n"
            "🆔 ID : ايدي بتاعڪ يات \n"
            "👤 USER : يوزر بتاعك يات \n"
            "╚══════════════════════╝\n\n"
            "⌯ لـلتواصـل مـع الـمـطـور اضغط الزر "
        )
        
        # إرسال صورة المطور مع النص
        try:
            await update.message.reply_photo(
                photo="https://t.me/sayouda220309",  # صورة المطور
                caption=developer_text,
                reply_markup=developer_button
            )
        except:
            # في حالة فشل الصورة، أرسل النص فقط
            await update.message.reply_text(
                developer_text,
                reply_markup=developer_button
            )
        return
    
    # التحقق من وجود الزر
    if message_text not in BUTTON_DATA:
        await update.message.reply_text(
            "اخـتـار يـحب من ءالازرار بالأسـفـل 👇🏼",
            reply_markup=MAIN_BUTTONS
        )
        return
    
    # تجاهل الأزرار الفاصلة
    if message_text in ["— – – — لـوحـه ءالاخـتراق بـرابـط — – – —", "— — — لـوحه اخـتـراق التطـببقات والـسـوشـيال — — —"]:
        await update.message.reply_text(
            "اخـتـار يـحب من ءالازرار بالأسـفـل 👇🏼",
            reply_markup=MAIN_BUTTONS
        )
        return
    
    # استخراج بيانات الزر
    button_info = BUTTON_DATA[message_text]
    final_link = build_link(button_info["url"], user_id)
    
    # تنسيق الرسالة
    message_text_result = button_info["text"].format(
        link=final_link,
        user_id=user_id
    )
    
    # زر التقييم (Inline Keyboard - أخضر success)
    rating_button = InlineKeyboardMarkup([
        [
            InlineKeyboardButton(
                "✧ تـقـيـم خـدمتنـا ✧",
                url="https://salemsayed945-max.github.io/WHISKY-STARS/",
                style="success"  # 🟢 أخضر
            )
        ]
    ])
    
    # إرسال الصورة مع النص والأزرار
    await send_image_with_caption(update, message_text_result, rating_button)

# 🚀 تشغيل البوت
def main():
    # إنشاء التطبيق
    application = Application.builder().token(BOT_TOKEN).build()
    
    # إضافة المعالجات
    application.add_handler(CommandHandler("start", start))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    
    # بدء البوت
    print("🤖 البوت يعمل الآن...")
    print("اضغط Ctrl+C للإيقاف")
    application.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == "__main__":
    main()
