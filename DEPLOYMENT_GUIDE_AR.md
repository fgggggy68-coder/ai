# 🚀 دليل رفع البوت على سيرفر مجاني
## خطوات مفصلة للمبتدئين

---

## 📦 الملفات المطلوبة (تم إنشاؤها لك):

✅ `trading_bot.py` - الكود الرئيسي للبوت
✅ `requirements.txt` - المكتبات المطلوبة
✅ `env.example` - مثال لمتغيرات البيئة
✅ `Dockerfile` - للتشغيل بالحاويات
✅ `Procfile` - لـ Heroku
✅ `render.yaml` - لـ Render
✅ `gitignore.txt` - لحماية الملفات الحساسة

---

## 🎯 الطريقة 1: رفع على Render.com (موصى به - سهل ومجاني)

### الخطوة 1: تجهيز حساب GitHub

1. **إنشاء حساب GitHub**:
   - اذهب إلى: https://github.com/signup
   - سجل حساب جديد (مجاني)

2. **إنشاء مستودع جديد (Repository)**:
   - اضغط على "New repository" الزر الأخضر
   - اسم المستودع: `ai-trading-bot`
   - ✅ اجعله **Private** (خاص) لحماية الكود
   - ✅ ضع علامة على "Add a README file"
   - اضغط "Create repository"

### الخطوة 2: رفع الملفات على GitHub

#### طريقة A: عبر موقع GitHub (للمبتدئين)

1. افتح المستودع الذي أنشأته
2. اضغط "Add file" → "Upload files"
3. اسحب وأفلت جميع الملفات التالية:
   - `trading_bot.py`
   - `requirements.txt`
   - `Dockerfile`
   - `Procfile`
   - `render.yaml`
   - `gitignore.txt` (أعد تسميته إلى `.gitignore`)
4. اكتب رسالة: "Initial commit"
5. اضغط "Commit changes"

#### طريقة B: عبر Git (للمتقدمين)

```bash
# في مجلد الملفات
git init
git add .
git commit -m "Initial commit"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/ai-trading-bot.git
git push -u origin main
```

### الخطوة 3: إعداد Render.com

1. **إنشاء حساب Render**:
   - اذهب إلى: https://render.com
   - سجل باستخدام حساب GitHub

2. **إنشاء Web Service جديد**:
   - اضغط "New +" → "Web Service"
   - اختر "Build and deploy from a Git repository"
   - اضغط "Next"

3. **ربط GitHub Repository**:
   - إذا لم يظهر المستودع، اضغط "Configure account"
   - امنح Render صلاحية الوصول للمستودع
   - اختر مستودع `ai-trading-bot`
   - اضغط "Connect"

4. **إعدادات Web Service**:
   ```
   Name: ai-trading-bot
   Region: اختر أقرب منطقة لك
   Branch: main
   Runtime: Python 3
   Build Command: pip install -r requirements.txt
   Start Command: python trading_bot.py
   Instance Type: Free
   ```

5. **إضافة متغيرات البيئة (Environment Variables)**:
   - في قسم "Environment"
   - اضغط "Add Environment Variable"
   - أضف المتغيرات التالية:

   ```
   BINANCE_API_KEY = المفتاح من Binance
   BINANCE_SECRET_KEY = المفتاح السري من Binance
   TELEGRAM_TOKEN = توكن البوت من @BotFather
   TELEGRAM_CHAT_ID = Chat ID من @userinfobot
   ```

6. **النشر**:
   - اضغط "Create Web Service"
   - انتظر حتى ينتهي النشر (5-10 دقائق)
   - ✅ البوت الآن يعمل 24/7!

---

## 🎯 الطريقة 2: رفع على Railway.app (بديل ممتاز)

### الخطوة 1: إنشاء حساب
- اذهب إلى: https://railway.app
- سجل دخول بـ GitHub

### الخطوة 2: إنشاء مشروع جديد
1. اضغط "New Project"
2. اختر "Deploy from GitHub repo"
3. اختر مستودع `ai-trading-bot`

### الخطوة 3: إضافة متغيرات البيئة
1. اذهب إلى "Variables"
2. أضف المتغيرات الأربعة (نفس Render)

### الخطوة 4: النشر
- سيتم النشر تلقائياً
- البوت سيعمل 24/7

---

## 🎯 الطريقة 3: رفع على Heroku (يتطلب بطاقة ائتمان)

⚠️ **ملاحظة**: Heroku لم يعد مجانياً 100% لكن يمكن استخدامه بـ $5 شهرياً

### الخطوات:

1. **إنشاء حساب**:
   - https://signup.heroku.com

2. **تثبيت Heroku CLI**:
   ```bash
   # Windows
   # تحميل من: https://devcenter.heroku.com/articles/heroku-cli
   
   # Mac
   brew tap heroku/brew && brew install heroku
   
   # Linux
   curl https://cli-assets.heroku.com/install.sh | sh
   ```

3. **تسجيل الدخول**:
   ```bash
   heroku login
   ```

4. **إنشاء التطبيق**:
   ```bash
   heroku create ai-trading-bot-yourname
   ```

5. **إضافة متغيرات البيئة**:
   ```bash
   heroku config:set BINANCE_API_KEY="your_key"
   heroku config:set BINANCE_SECRET_KEY="your_secret"
   heroku config:set TELEGRAM_TOKEN="your_token"
   heroku config:set TELEGRAM_CHAT_ID="your_chat_id"
   ```

6. **رفع الكود**:
   ```bash
   git push heroku main
   ```

7. **تشغيل Worker**:
   ```bash
   heroku ps:scale worker=1
   ```

---

## 🔑 الحصول على المفاتيح السرية

### 1. Binance API Keys

1. سجل دخول على Binance
2. اذهب إلى: **الملف الشخصي** → **API Management**
3. اضغط "Create API"
4. أدخل اسم للـ API: `Trading Bot`
5. أكمل التحقق الأمني (2FA)
6. ⚠️ **مهم جداً**:
   - ✅ فعّل فقط: **Enable Spot & Margin Trading**
   - ❌ لا تفعّل: Futures, Withdrawals
   - ✅ ضع IP Whitelist إذا كان لديك IP ثابت
7. احفظ:
   - **API Key** (المفتاح العام)
   - **Secret Key** (المفتاح السري - لن يظهر مرة أخرى!)

### 2. Telegram Bot Token

1. افتح Telegram
2. ابحث عن: `@BotFather`
3. أرسل: `/newbot`
4. اتبع التعليمات:
   - اسم البوت: `My AI Trading Bot`
   - username: `my_ai_trading_bot` (يجب أن ينتهي بـ bot)
5. احفظ الـ **Token** الذي يظهر

### 3. Telegram Chat ID

1. ابحث عن: `@userinfobot` في Telegram
2. أرسل له: `/start`
3. سيرسل لك معلوماتك
4. احفظ الرقم بجانب **Id** (مثال: 123456789)

---

## 🎮 استخدام البوت

بعد رفع البوت بنجاح:

### 1. ابدأ المحادثة مع البوت
- افتح Telegram
- ابحث عن اسم البوت الذي أنشأته
- اضغط "Start"

### 2. أوامر التحكم

```
📱 الأوامر الأساسية:
/help - عرض المساعدة
/status - حالة البوت
/balance - عرض الرصيد

🎮 التحكم:
/start - تشغيل البوت
/stop - إيقاف البوت

⚙️ الإعدادات:
/mode paper - التبديل للوضع الافتراضي
/mode live - التبديل للوضع الحقيقي
/amount 150 - تحديد مبلغ التداول ($150)
```

### 3. خطوات البداية الآمنة

1. **ابدأ بالوضع الافتراضي**:
   ```
   /mode paper
   /amount 100
   /start
   ```

2. **راقب الأداء لمدة أسبوع**:
   - افحص الإشعارات
   - راجع الصفقات المفتوحة/المغلقة
   - تحقق من نسبة النجاح

3. **بعد التأكد من الأداء الجيد**:
   ```
   /stop
   /mode live
   /amount 50
   /start
   ```

---

## ⚠️ تحذيرات مهمة

1. **ابدأ دائماً بمبلغ صغير** في الوضع الحقيقي
2. **لا تشارك المفاتيح السرية** مع أي شخص
3. **راقب البوت يومياً** خاصة في البداية
4. **تداول العملات الرقمية محفوف بالمخاطر**
5. **لا تستثمر أكثر مما يمكنك تحمل خسارته**

---

## 🔧 حل المشاكل الشائعة

### المشكلة: البوت لا يستجيب

**الحل**:
1. تحقق من أن السيرفر يعمل (Render Dashboard)
2. افحص الـ Logs في Render:
   - اذهب لـ Dashboard
   - اضغط على اسم المشروع
   - اضغط "Logs"
3. تأكد من صحة المتغيرات البيئية

### المشكلة: خطأ في الاتصال بـ Binance

**الحل**:
1. تحقق من صحة API Keys
2. تأكد من تفعيل Spot Trading
3. تحقق من عدم وجود قيود IP

### المشكلة: لا تصل إشعارات Telegram

**الحل**:
1. تأكد من صحة TELEGRAM_TOKEN
2. تأكد من صحة TELEGRAM_CHAT_ID
3. تأكد من أنك أرسلت /start للبوت أولاً

---

## 📊 مراقبة الأداء

### في Render:
- اذهب إلى Dashboard
- اختر المشروع
- اضغط "Logs" لرؤية سجلات التشغيل
- اضغط "Metrics" لرؤية استخدام الموارد

### في Telegram:
- استخدم `/status` لرؤية الحالة
- استخدم `/balance` لرؤية الرصيد
- ستصلك إشعارات تلقائية عند كل صفقة

---

## 💡 نصائح للنجاح

1. **جرب في الوضع الافتراضي لمدة أسبوعين على الأقل**
2. **راجع الأداء بانتظام**
3. **لا تغير الإعدادات بشكل متكرر**
4. **تعلم من الصفقات الخاسرة**
5. **ابدأ بمبلغ صغير في الوضع الحقيقي**
6. **لا تستخدم كامل رصيدك**

---

## 🆘 الدعم

إذا واجهت أي مشكلة:

1. **راجع الـ Logs** في Render/Railway
2. **تحقق من المتغيرات البيئية**
3. **تأكد من تحديث المكتبات**: `pip install -r requirements.txt --upgrade`
4. **أعد تشغيل السيرفر**

---

## 📝 ملاحظات نهائية

- البوت سيعمل 24/7 طالما السيرفر يعمل
- الخطة المجانية في Render كافية للتشغيل
- احفظ نسخة من الكود على جهازك
- راجع السجلات بانتظام

---

## ✅ قائمة التحقق قبل البدء

- [ ] حساب Binance نشط
- [ ] API Keys من Binance محفوظة
- [ ] Telegram Bot تم إنشاؤه
- [ ] Telegram Token محفوظ
- [ ] Chat ID محفوظ
- [ ] حساب GitHub تم إنشاؤه
- [ ] المستودع تم إنشاؤه (Private)
- [ ] الملفات تم رفعها
- [ ] حساب Render تم إنشاؤه
- [ ] المتغيرات البيئية تم إضافتها
- [ ] البوت تم نشره بنجاح

---

🎉 **الآن أنت جاهز لبدء التداول الذكي!**

تذكر: ابدأ بالوضع الافتراضي (paper) أولاً! 🚀
