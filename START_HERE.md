# 🎯 تعليمات التثبيت السريع - 5 دقائق

## 📥 الملفات التي حملتها:

✅ **trading_bot.py** - البوت الرئيسي (37 KB)
✅ **requirements.txt** - المكتبات المطلوبة
✅ **env.example** - نموذج المتغيرات البيئية
✅ **Dockerfile** - للنشر بالحاويات
✅ **Procfile** - لـ Heroku
✅ **render.yaml** - لـ Render.com
✅ **gitignore.txt** - حماية الملفات (أعد تسميته إلى .gitignore)
✅ **README.md** - دليل سريع
✅ **DEPLOYMENT_GUIDE_AR.md** - دليل مفصل بالعربية

---

## 🚀 ابدأ الآن (خطوة بخطوة)

### الخطوة 1: أنشئ حساب GitHub (دقيقة واحدة)
```
1. اذهب إلى: https://github.com/signup
2. سجل حساب جديد (مجاني)
3. فعّل البريد الإلكتروني
```

### الخطوة 2: أنشئ مستودع جديد (30 ثانية)
```
1. اضغط الزر الأخضر "New"
2. اسم المستودع: ai-trading-bot
3. ✅ اختر: Private (مهم!)
4. ✅ ضع علامة: Add a README
5. اضغط "Create repository"
```

### الخطوة 3: ارفع الملفات (دقيقتان)
```
1. في صفحة المستودع، اضغط "Add file" → "Upload files"
2. اسحب جميع الملفات التي حملتها
3. ⚠️ مهم: أعد تسمية gitignore.txt إلى .gitignore
4. في المربع بالأسفل اكتب: "Upload trading bot files"
5. اضغط "Commit changes"
```

### الخطوة 4: سجل على Render.com (دقيقة واحدة)
```
1. اذهب إلى: https://render.com
2. اضغط "Get Started"
3. سجل باستخدام حساب GitHub
4. امنح Render صلاحية الوصول
```

### الخطوة 5: أنشئ Web Service (3 دقائق)
```
1. في Render Dashboard، اضغط "New +" → "Web Service"
2. اختر "Build and deploy from a Git repository"
3. اضغط "Next"
4. اختر مستودع: ai-trading-bot
5. اضغط "Connect"
```

### الخطوة 6: إعدادات النشر
```
املأ الحقول التالية:

Name: ai-trading-bot
Region: Frankfurt (EU) أو Singapore (Asia)
Branch: main
Runtime: Python 3
Build Command: pip install -r requirements.txt
Start Command: python trading_bot.py
Instance Type: Free

اضغط "Advanced" لتخطي هذه الخطوة الآن
```

### الخطوة 7: أضف المتغيرات البيئية (دقيقتان)
```
في قسم "Environment Variables":

1. اضغط "Add Environment Variable"
2. أضف هذه المتغيرات الأربعة:

Key: BINANCE_API_KEY
Value: [المفتاح من Binance]

Key: BINANCE_SECRET_KEY
Value: [المفتاح السري من Binance]

Key: TELEGRAM_TOKEN
Value: [توكن من @BotFather]

Key: TELEGRAM_CHAT_ID
Value: [Chat ID من @userinfobot]
```

### الخطوة 8: انشر! (10 دقائق)
```
1. اضغط "Create Web Service"
2. انتظر حتى ينتهي النشر (5-10 دقائق)
3. ستظهر رسالة "Live" بجانب اسم المشروع
4. ✅ البوت الآن يعمل!
```

---

## 🔑 كيف تحصل على المفاتيح؟

### 1️⃣ Binance API Keys

```
1. سجل دخول على Binance.com
2. اضغط على الأيقونة في الأعلى → API Management
3. اضغط "Create API"
4. ضع اسم: Trading Bot
5. أكمل التحقق الأمني (Google Authenticator)
6. ⚠️ مهم: فعّل فقط "Enable Spot & Margin Trading"
7. احفظ API Key و Secret Key (لن يظهر Secret مرة أخرى!)
```

### 2️⃣ Telegram Bot Token

```
1. افتح Telegram
2. ابحث عن: @BotFather
3. أرسل: /newbot
4. اتبع التعليمات:
   - Name: My AI Trading Bot
   - Username: my_ai_trading_bot (يجب أن ينتهي بـ bot)
5. احفظ الـ Token الطويل الذي يظهر
```

### 3️⃣ Telegram Chat ID

```
1. ابحث عن: @userinfobot
2. أرسل: /start
3. سيرسل لك:
   Id: 123456789 ← هذا هو Chat ID
4. احفظه
```

---

## 🎮 تشغيل البوت

### افتح Telegram وابحث عن البوت:
```
1. ابحث عن username البوت الذي أنشأته
2. اضغط "Start"
3. أرسل: /help
```

### ابدأ بالوضع الآمن:
```
/mode paper
/amount 100
/start
```

### راقب الأداء لمدة أسبوع
```
/status - لمعرفة الحالة
/balance - لمعرفة الرصيد
```

### بعد التأكد من الأداء الجيد:
```
/stop
/mode live
/amount 50
/start
```

---

## 🆘 حل المشاكل

### البوت لا يستجيب؟
```
1. اذهب لـ Render Dashboard
2. اضغط على اسم المشروع
3. اضغط "Logs"
4. اقرأ الأخطاء
```

### خطأ في API Keys؟
```
1. في Render، اذهب لـ "Environment"
2. تحقق من صحة القيم
3. إذا غيرت أي شيء، اضغط "Save Changes"
4. أعد النشر: "Manual Deploy" → "Deploy latest commit"
```

### لا تصل إشعارات؟
```
1. تأكد من صحة TELEGRAM_TOKEN
2. تأكد من صحة TELEGRAM_CHAT_ID
3. تأكد من أنك أرسلت /start للبوت
```

---

## ⚠️ تحذيرات مهمة

1. ✅ ابدأ دائماً بـ `paper` mode
2. ✅ راقب البوت يومياً
3. ✅ ابدأ بمبلغ صغير ($50-100)
4. ❌ لا تشارك API Keys مع أحد
5. ❌ لا تستثمر كل رصيدك

---

## 📊 مراقبة البوت

### في Render:
- Dashboard → اسم المشروع → Logs
- ستشاهد كل ما يحدث مباشرة

### في Telegram:
- `/status` - الحالة
- `/balance` - الرصيد
- ستصلك إشعارات تلقائية عند كل صفقة

---

## ✅ قائمة التحقق

- [ ] حساب Binance جاهز
- [ ] API Keys محفوظة (API Key + Secret)
- [ ] Telegram Bot تم إنشاؤه (Token محفوظ)
- [ ] Chat ID محفوظ
- [ ] GitHub Repository تم إنشاؤه (Private)
- [ ] الملفات تم رفعها على GitHub
- [ ] Render.com حساب تم إنشاؤه
- [ ] Web Service تم إنشاؤه
- [ ] المتغيرات البيئية تم إضافتها
- [ ] البوت تم نشره (Status: Live)
- [ ] الـ Bot في Telegram يستجيب
- [ ] تم اختبار `/help` و `/status`

---

## 🎉 تهانينا!

إذا أكملت جميع الخطوات:
- ✅ البوت يعمل 24/7 على سيرفر مجاني
- ✅ يمكنك التحكم به من هاتفك
- ✅ سيتداول تلقائياً بالذكاء الاصطناعي

**ابدأ بـ paper mode وراقب الأداء!** 🚀

---

📖 **للمزيد من التفاصيل**: اقرأ `DEPLOYMENT_GUIDE_AR.md`
