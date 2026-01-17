"""
╔══════════════════════════════════════════════════════════════════════════════╗
║           AI-POWERED BINANCE TRADING BOT WITH TELEGRAM CONTROL               ║
║                    نظام تداول ذكي متكامل مع حماية من الحظر                  ║
╚══════════════════════════════════════════════════════════════════════════════╝

المميزات:
- نظامين: تداول افتراضي (Paper Trading) وتداول حقيقي (Live Trading)
- ذكاء اصطناعي باستخدام Random Forest للتنبؤ بالأسعار
- إدارة مخاطر متقدمة (Stop Loss, Take Profit, Trailing Stop)
- واجهة تحكم كاملة عبر Telegram
- حماية من الحظر (Anti-Ban System)
- التعلم المستمر في الوضع الافتراضي وتطبيقه في الوضع الحقيقي
"""

import os
import time
import ccxt
import numpy as np
import pandas as pd
from datetime import datetime, timedelta
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler
import pickle
import json
import asyncio
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes
import logging
from typing import Dict, List, Tuple, Optional

# ═══════════════════════════════════════════════════════════════════════════
# 📊 LOGGING CONFIGURATION - إعداد السجلات
# ═══════════════════════════════════════════════════════════════════════════
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)


# ═══════════════════════════════════════════════════════════════════════════
# 🤖 AI TRADING BOT CLASS - فئة البوت الرئيسية
# ═══════════════════════════════════════════════════════════════════════════
class AITradingBot:
    def __init__(self):
        """تهيئة البوت بجميع الإعدادات الأساسية"""
        
        # 🔐 Security: API Keys from Environment Variables
        self.api_key = os.environ.get('BINANCE_API_KEY', '')
        self.api_secret = os.environ.get('BINANCE_SECRET_KEY', '')
        self.telegram_token = os.environ.get('TELEGRAM_TOKEN', '')
        self.telegram_chat_id = os.environ.get('TELEGRAM_CHAT_ID', '')
        
        # 🌐 Binance Exchange Setup with Anti-Ban Protection
        self.exchange = ccxt.binance({
            'apiKey': self.api_key,
            'secret': self.api_secret,
            'enableRateLimit': True,  # حماية من الحظر
            'rateLimit': 1200,  # تأخير 1.2 ثانية بين الطلبات
            'options': {
                'defaultType': 'spot',
                'adjustForTimeDifference': True
            }
        })
        
        # 🎯 Bot State Management
        self.is_running = False
        self.trading_mode = 'paper'  # 'paper' أو 'live'
        self.position = None
        self.paper_balance = 1000.0  # رصيد افتراضي للتجربة
        self.paper_trades = []
        self.live_trades = []
        
        # 💰 Risk Management Settings
        self.trading_amount = 100.0  # المبلغ للتداول (قابل للتغيير)
        self.stop_loss_percent = 2.0  # وقف الخسارة 2%
        self.take_profit_percent = 5.0  # جني الأرباح 5%
        self.trailing_stop_percent = 1.5  # وقف الخسارة المتحرك
        self.min_ai_confidence = 0.70  # الحد الأدنى لثقة الذكاء الاصطناعي
        
        # 📈 Technical Indicators Settings
        self.rsi_period = 14
        self.ema_short = 12
        self.ema_long = 26
        
        # 🧠 AI Model
        self.model = None
        self.scaler = StandardScaler()
        self.model_trained = False
        
        # 📊 Trading Pair
        self.symbol = 'BTC/USDT'
        self.timeframe = '5m'
        
        # 🛡️ Anti-Ban System
        self.last_request_time = 0
        self.min_request_interval = 1.5  # الحد الأدنى بين الطلبات
        
        # 📱 Telegram
        self.telegram_app = None
        
        logger.info("✅ البوت تم تهيئته بنجاح")

    # ═══════════════════════════════════════════════════════════════════════
    # 🛡️ ANTI-BAN PROTECTION - حماية من الحظر
    # ═══════════════════════════════════════════════════════════════════════
    def smart_sleep(self):
        """تأخير ذكي لتجنب حظر الـ IP"""
        current_time = time.time()
        time_since_last = current_time - self.last_request_time
        
        if time_since_last < self.min_request_interval:
            sleep_time = self.min_request_interval - time_since_last
            time.sleep(sleep_time)
        
        self.last_request_time = time.time()

    # ═══════════════════════════════════════════════════════════════════════
    # 📊 DATA COLLECTION - جمع البيانات
    # ═══════════════════════════════════════════════════════════════════════
    def fetch_ohlcv_data(self, limit=500) -> Optional[pd.DataFrame]:
        """جلب بيانات الشموع من Binance"""
        try:
            self.smart_sleep()
            ohlcv = self.exchange.fetch_ohlcv(
                self.symbol, 
                self.timeframe, 
                limit=limit
            )
            
            df = pd.DataFrame(
                ohlcv, 
                columns=['timestamp', 'open', 'high', 'low', 'close', 'volume']
            )
            df['timestamp'] = pd.to_datetime(df['timestamp'], unit='ms')
            
            logger.info(f"✅ تم جلب {len(df)} شمعة من {self.symbol}")
            return df
            
        except Exception as e:
            logger.error(f"❌ خطأ في جلب البيانات: {e}")
            return None

    # ═══════════════════════════════════════════════════════════════════════
    # 📈 TECHNICAL INDICATORS - المؤشرات الفنية
    # ═══════════════════════════════════════════════════════════════════════
    def calculate_rsi(self, prices: pd.Series, period=14) -> pd.Series:
        """حساب مؤشر RSI"""
        delta = prices.diff()
        gain = (delta.where(delta > 0, 0)).rolling(window=period).mean()
        loss = (-delta.where(delta < 0, 0)).rolling(window=period).mean()
        rs = gain / loss
        rsi = 100 - (100 / (1 + rs))
        return rsi

    def calculate_ema(self, prices: pd.Series, period: int) -> pd.Series:
        """حساب المتوسط المتحرك الأسي EMA"""
        return prices.ewm(span=period, adjust=False).mean()

    def add_technical_indicators(self, df: pd.DataFrame) -> pd.DataFrame:
        """إضافة جميع المؤشرات الفنية"""
        df['rsi'] = self.calculate_rsi(df['close'], self.rsi_period)
        df['ema_short'] = self.calculate_ema(df['close'], self.ema_short)
        df['ema_long'] = self.calculate_ema(df['close'], self.ema_long)
        df['volume_ma'] = df['volume'].rolling(window=20).mean()
        
        # Price momentum
        df['price_change'] = df['close'].pct_change()
        df['price_momentum'] = df['close'].pct_change(periods=5)
        
        return df.dropna()

    # ═══════════════════════════════════════════════════════════════════════
    # 🧠 AI MODEL - نموذج الذكاء الاصطناعي
    # ═══════════════════════════════════════════════════════════════════════
    def prepare_features(self, df: pd.DataFrame) -> Tuple[np.ndarray, np.ndarray]:
        """تحضير البيانات للنموذج"""
        df = self.add_technical_indicators(df)
        
        # إنشاء الهدف: 1 = سعر سيرتفع، 0 = سعر سينخفض
        df['target'] = (df['close'].shift(-1) > df['close']).astype(int)
        
        # اختيار المميزات
        features = [
            'rsi', 'ema_short', 'ema_long', 
            'volume_ma', 'price_change', 'price_momentum'
        ]
        
        X = df[features].values[:-1]  # إزالة آخر صف (ليس له هدف)
        y = df['target'].values[:-1]
        
        return X, y

    def train_ai_model(self):
        """تدريب نموذج الذكاء الاصطناعي"""
        try:
            logger.info("🧠 بدء تدريب نموذج الذكاء الاصطناعي...")
            
            # جلب البيانات
            df = self.fetch_ohlcv_data(limit=500)
            if df is None or len(df) < 100:
                logger.error("❌ بيانات غير كافية للتدريب")
                return False
            
            # تحضير البيانات
            X, y = self.prepare_features(df)
            
            # تطبيع البيانات
            X_scaled = self.scaler.fit_transform(X)
            
            # تدريب النموذج
            self.model = RandomForestClassifier(
                n_estimators=100,
                max_depth=10,
                random_state=42,
                n_jobs=-1
            )
            self.model.fit(X_scaled, y)
            
            # حساب الدقة
            score = self.model.score(X_scaled, y)
            logger.info(f"✅ تم تدريب النموذج بنجاح! الدقة: {score:.2%}")
            
            self.model_trained = True
            return True
            
        except Exception as e:
            logger.error(f"❌ خطأ في تدريب النموذج: {e}")
            return False

    def get_ai_prediction(self) -> Tuple[int, float]:
        """الحصول على تنبؤ من النموذج مع نسبة الثقة"""
        try:
            # جلب البيانات الحالية
            df = self.fetch_ohlcv_data(limit=100)
            if df is None:
                return 0, 0.0
            
            # تحضير المميزات
            df = self.add_technical_indicators(df)
            features = [
                'rsi', 'ema_short', 'ema_long', 
                'volume_ma', 'price_change', 'price_momentum'
            ]
            
            X = df[features].iloc[-1:].values
            X_scaled = self.scaler.transform(X)
            
            # التنبؤ مع نسبة الثقة
            prediction = self.model.predict(X_scaled)[0]
            probability = self.model.predict_proba(X_scaled)[0]
            confidence = probability[prediction]
            
            return prediction, confidence
            
        except Exception as e:
            logger.error(f"❌ خطأ في التنبؤ: {e}")
            return 0, 0.0

    # ═══════════════════════════════════════════════════════════════════════
    # 📊 TRADING SIGNALS - إشارات التداول
    # ═══════════════════════════════════════════════════════════════════════
    def check_technical_signals(self, df: pd.DataFrame) -> Dict:
        """فحص المؤشرات الفنية لإشارات البيع والشراء"""
        df = self.add_technical_indicators(df)
        latest = df.iloc[-1]
        
        signals = {
            'rsi_oversold': latest['rsi'] < 30,
            'rsi_overbought': latest['rsi'] > 70,
            'ema_bullish': latest['ema_short'] > latest['ema_long'],
            'ema_bearish': latest['ema_short'] < latest['ema_long'],
            'volume_high': latest['volume'] > latest['volume_ma'] * 1.2,
        }
        
        # إشارة شراء قوية
        buy_signal = (
            signals['rsi_oversold'] and 
            signals['ema_bullish'] and 
            signals['volume_high']
        )
        
        # إشارة بيع قوية
        sell_signal = (
            signals['rsi_overbought'] and 
            signals['ema_bearish']
        )
        
        return {
            'buy': buy_signal,
            'sell': sell_signal,
            'signals': signals,
            'rsi': latest['rsi'],
            'price': latest['close']
        }

    def should_open_position(self) -> Tuple[bool, str, float]:
        """تحديد ما إذا كان يجب فتح صفقة"""
        try:
            # الحصول على البيانات
            df = self.fetch_ohlcv_data(limit=100)
            if df is None:
                return False, "no_data", 0.0
            
            # فحص المؤشرات الفنية
            tech_signals = self.check_technical_signals(df)
            
            # الحصول على تنبؤ الذكاء الاصطناعي
            if not self.model_trained:
                self.train_ai_model()
            
            ai_prediction, ai_confidence = self.get_ai_prediction()
            
            # إشارة الشراء: ثقة AI > 70% + إشارات فنية إيجابية
            if ai_prediction == 1 and ai_confidence >= self.min_ai_confidence:
                if tech_signals['buy']:
                    reason = f"AI: {ai_confidence:.1%} | RSI: {tech_signals['rsi']:.1f} | EMA Bullish"
                    return True, reason, tech_signals['price']
            
            return False, "no_signal", 0.0
            
        except Exception as e:
            logger.error(f"❌ خطأ في فحص الإشارات: {e}")
            return False, "error", 0.0

    # ═══════════════════════════════════════════════════════════════════════
    # 💰 BALANCE & RISK MANAGEMENT - إدارة الرصيد والمخاطر
    # ═══════════════════════════════════════════════════════════════════════
    def get_balance(self) -> Dict:
        """الحصول على الرصيد الحالي"""
        try:
            if self.trading_mode == 'paper':
                return {
                    'mode': 'paper',
                    'total': self.paper_balance,
                    'available': self.paper_balance,
                    'in_position': bool(self.position)
                }
            else:
                self.smart_sleep()
                balance = self.exchange.fetch_balance()
                usdt_balance = balance['USDT']['free']
                return {
                    'mode': 'live',
                    'total': usdt_balance,
                    'available': usdt_balance,
                    'in_position': bool(self.position)
                }
        except Exception as e:
            logger.error(f"❌ خطأ في جلب الرصيد: {e}")
            return {'error': str(e)}

    def check_min_notional(self, amount: float, price: float) -> bool:
        """التحقق من الحد الأدنى للصفقة"""
        try:
            self.smart_sleep()
            markets = self.exchange.load_markets()
            market = markets.get(self.symbol)
            
            if market and 'limits' in market:
                min_cost = market['limits']['cost']['min']
                trade_cost = amount * price
                
                if trade_cost < min_cost:
                    logger.warning(f"⚠️ قيمة الصفقة ({trade_cost:.2f}) أقل من الحد الأدنى ({min_cost:.2f})")
                    return False
            
            return True
            
        except Exception as e:
            logger.error(f"❌ خطأ في فحص الحد الأدنى: {e}")
            return True  # نسمح بالمتابعة في حالة الخطأ

    # ═══════════════════════════════════════════════════════════════════════
    # 📈 TRADING EXECUTION - تنفيذ الصفقات
    # ═══════════════════════════════════════════════════════════════════════
    def open_position(self, reason: str, price: float):
        """فتح صفقة شراء"""
        try:
            amount = self.trading_amount / price
            
            # التحقق من الحد الأدنى
            if not self.check_min_notional(amount, price):
                amount = (20 / price)  # زيادة المبلغ للحد الأدنى
            
            if self.trading_mode == 'paper':
                # تداول افتراضي
                self.position = {
                    'type': 'buy',
                    'price': price,
                    'amount': amount,
                    'timestamp': datetime.now(),
                    'reason': reason,
                    'mode': 'paper',
                    'stop_loss': price * (1 - self.stop_loss_percent / 100),
                    'take_profit': price * (1 + self.take_profit_percent / 100),
                    'highest_price': price
                }
                
                self.paper_balance -= (amount * price)
                logger.info(f"📊 [PAPER] فتح صفقة شراء: {amount:.6f} BTC @ ${price:.2f}")
                
            else:
                # تداول حقيقي
                self.smart_sleep()
                order = self.exchange.create_market_buy_order(self.symbol, amount)
                
                self.position = {
                    'type': 'buy',
                    'price': price,
                    'amount': amount,
                    'timestamp': datetime.now(),
                    'reason': reason,
                    'mode': 'live',
                    'order_id': order['id'],
                    'stop_loss': price * (1 - self.stop_loss_percent / 100),
                    'take_profit': price * (1 + self.take_profit_percent / 100),
                    'highest_price': price
                }
                
                logger.info(f"💰 [LIVE] فتح صفقة شراء: {amount:.6f} BTC @ ${price:.2f}")
            
            # إرسال إشعار
            asyncio.create_task(self.send_telegram_message(
                f"🟢 فتح صفقة شراء ({self.trading_mode.upper()})\n"
                f"━━━━━━━━━━━━━━━\n"
                f"💵 السعر: ${price:.2f}\n"
                f"📊 الكمية: {amount:.6f} BTC\n"
                f"💰 القيمة: ${amount * price:.2f}\n"
                f"🎯 السبب: {reason}\n"
                f"🛑 Stop Loss: ${self.position['stop_loss']:.2f}\n"
                f"✅ Take Profit: ${self.position['take_profit']:.2f}"
            ))
            
        except Exception as e:
            logger.error(f"❌ خطأ في فتح الصفقة: {e}")
            asyncio.create_task(self.send_telegram_message(f"❌ فشل فتح الصفقة: {e}"))

    def close_position(self, reason: str, current_price: float):
        """إغلاق الصفقة الحالية"""
        try:
            if not self.position:
                return
            
            entry_price = self.position['price']
            amount = self.position['amount']
            profit_percent = ((current_price - entry_price) / entry_price) * 100
            profit_usd = (current_price - entry_price) * amount
            
            if self.trading_mode == 'paper':
                # إغلاق افتراضي
                self.paper_balance += (amount * current_price)
                
                trade_record = {
                    'entry_price': entry_price,
                    'exit_price': current_price,
                    'amount': amount,
                    'profit_percent': profit_percent,
                    'profit_usd': profit_usd,
                    'reason': reason,
                    'timestamp': datetime.now()
                }
                self.paper_trades.append(trade_record)
                
                logger.info(f"📊 [PAPER] إغلاق صفقة: ربح/خسارة {profit_percent:.2f}%")
                
            else:
                # إغلاق حقيقي
                self.smart_sleep()
                order = self.exchange.create_market_sell_order(self.symbol, amount)
                
                trade_record = {
                    'entry_price': entry_price,
                    'exit_price': current_price,
                    'amount': amount,
                    'profit_percent': profit_percent,
                    'profit_usd': profit_usd,
                    'reason': reason,
                    'timestamp': datetime.now(),
                    'order_id': order['id']
                }
                self.live_trades.append(trade_record)
                
                logger.info(f"💰 [LIVE] إغلاق صفقة: ربح/خسارة {profit_percent:.2f}%")
            
            # إرسال إشعار
            emoji = "🟢" if profit_percent > 0 else "🔴"
            asyncio.create_task(self.send_telegram_message(
                f"{emoji} إغلاق صفقة ({self.trading_mode.upper()})\n"
                f"━━━━━━━━━━━━━━━\n"
                f"📈 سعر الدخول: ${entry_price:.2f}\n"
                f"📉 سعر الخروج: ${current_price:.2f}\n"
                f"{'💰 ربح' if profit_percent > 0 else '💸 خسارة'}: {abs(profit_percent):.2f}%\n"
                f"💵 القيمة: ${abs(profit_usd):.2f}\n"
                f"📝 السبب: {reason}"
            ))
            
            # إعادة تدريب النموذج بعد كل صفقة
            if self.trading_mode == 'paper':
                self.train_ai_model()
            
            self.position = None
            
        except Exception as e:
            logger.error(f"❌ خطأ في إغلاق الصفقة: {e}")
            asyncio.create_task(self.send_telegram_message(f"❌ فشل إغلاق الصفقة: {e}"))

    def check_stop_loss_take_profit(self, current_price: float):
        """فحص Stop Loss و Take Profit و Trailing Stop"""
        if not self.position:
            return
        
        # Update highest price for trailing stop
        if current_price > self.position['highest_price']:
            self.position['highest_price'] = current_price
            # تحديث trailing stop
            new_trailing_stop = current_price * (1 - self.trailing_stop_percent / 100)
            if new_trailing_stop > self.position['stop_loss']:
                self.position['stop_loss'] = new_trailing_stop
                logger.info(f"📈 تحديث Trailing Stop: ${new_trailing_stop:.2f}")
        
        # Stop Loss
        if current_price <= self.position['stop_loss']:
            self.close_position(f"Stop Loss عند ${current_price:.2f}", current_price)
            return
        
        # Take Profit
        if current_price >= self.position['take_profit']:
            self.close_position(f"Take Profit عند ${current_price:.2f}", current_price)
            return

    # ═══════════════════════════════════════════════════════════════════════
    # 🔄 MAIN TRADING LOOP - الحلقة الرئيسية
    # ═══════════════════════════════════════════════════════════════════════
    async def trading_loop(self):
        """الحلقة الرئيسية للتداول"""
        logger.info(f"🚀 بدء التداول في وضع {self.trading_mode.upper()}")
        await self.send_telegram_message(
            f"🤖 البوت بدأ العمل!\n"
            f"━━━━━━━━━━━━━━━\n"
            f"📊 الوضع: {self.trading_mode.upper()}\n"
            f"💰 الرصيد: ${self.get_balance()['available']:.2f}\n"
            f"🎯 زوج التداول: {self.symbol}\n"
            f"⏰ الإطار الزمني: {self.timeframe}"
        )
        
        while self.is_running:
            try:
                # الحصول على السعر الحالي
                self.smart_sleep()
                ticker = self.exchange.fetch_ticker(self.symbol)
                current_price = ticker['last']
                
                if self.position:
                    # فحص Stop Loss و Take Profit
                    self.check_stop_loss_take_profit(current_price)
                else:
                    # البحث عن فرصة جديدة
                    should_buy, reason, price = self.should_open_position()
                    
                    if should_buy:
                        self.open_position(reason, price)
                
                # انتظار قبل الفحص التالي
                await asyncio.sleep(60)  # فحص كل دقيقة
                
            except Exception as e:
                logger.error(f"❌ خطأ في الحلقة الرئيسية: {e}")
                await asyncio.sleep(30)
        
        logger.info("⏸️ توقف التداول")

    # ═══════════════════════════════════════════════════════════════════════
    # 📱 TELEGRAM BOT COMMANDS - أوامر التليجرام
    # ═══════════════════════════════════════════════════════════════════════
    async def send_telegram_message(self, message: str):
        """إرسال رسالة عبر تليجرام"""
        try:
            if self.telegram_app and self.telegram_chat_id:
                await self.telegram_app.bot.send_message(
                    chat_id=self.telegram_chat_id,
                    text=message,
                    parse_mode='HTML'
                )
        except Exception as e:
            logger.error(f"❌ خطأ في إرسال رسالة تليجرام: {e}")

    async def cmd_start(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """أمر /start - تشغيل البوت"""
        if not self.is_running:
            self.is_running = True
            asyncio.create_task(self.trading_loop())
            await update.message.reply_text("✅ تم تشغيل البوت!")
        else:
            await update.message.reply_text("⚠️ البوت يعمل بالفعل!")

    async def cmd_stop(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """أمر /stop - إيقاف البوت"""
        self.is_running = False
        if self.position:
            df = self.fetch_ohlcv_data(limit=10)
            current_price = df.iloc[-1]['close']
            self.close_position("إيقاف البوت يدوياً", current_price)
        await update.message.reply_text("⏹️ تم إيقاف البوت!")

    async def cmd_balance(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """أمر /balance - عرض الرصيد"""
        balance_info = self.get_balance()
        
        msg = f"💰 <b>معلومات الرصيد</b>\n"
        msg += f"━━━━━━━━━━━━━━━\n"
        msg += f"📊 الوضع: <b>{balance_info['mode'].upper()}</b>\n"
        msg += f"💵 الرصيد المتاح: <b>${balance_info['available']:.2f}</b>\n"
        msg += f"📈 في صفقة: <b>{'نعم ✅' if balance_info['in_position'] else 'لا ❌'}</b>\n"
        
        if self.trading_mode == 'paper' and self.paper_trades:
            total_profit = sum(t['profit_usd'] for t in self.paper_trades)
            win_rate = sum(1 for t in self.paper_trades if t['profit_percent'] > 0) / len(self.paper_trades) * 100
            msg += f"\n📊 <b>إحصائيات التداول الافتراضي:</b>\n"
            msg += f"💹 إجمالي الربح/الخسارة: ${total_profit:.2f}\n"
            msg += f"📈 نسبة النجاح: {win_rate:.1f}%\n"
            msg += f"🔢 عدد الصفقات: {len(self.paper_trades)}"
        
        await update.message.reply_text(msg, parse_mode='HTML')

    async def cmd_mode(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """أمر /mode - تغيير الوضع"""
        if len(context.args) == 0:
            await update.message.reply_text(
                f"الوضع الحالي: <b>{self.trading_mode.upper()}</b>\n\n"
                f"للتغيير:\n"
                f"/mode paper - وضع التجربة\n"
                f"/mode live - وضع التداول الحقيقي",
                parse_mode='HTML'
            )
            return
        
        new_mode = context.args[0].lower()
        if new_mode not in ['paper', 'live']:
            await update.message.reply_text("❌ وضع غير صحيح! استخدم: paper أو live")
            return
        
        if self.is_running:
            await update.message.reply_text("⚠️ أوقف البوت أولاً بأمر /stop")
            return
        
        self.trading_mode = new_mode
        await update.message.reply_text(f"✅ تم التغيير إلى وضع: <b>{new_mode.upper()}</b>", parse_mode='HTML')

    async def cmd_amount(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """أمر /amount - تغيير مبلغ التداول"""
        if len(context.args) == 0:
            await update.message.reply_text(
                f"💰 المبلغ الحالي: <b>${self.trading_amount:.2f}</b>\n\n"
                f"للتغيير: /amount 150",
                parse_mode='HTML'
            )
            return
        
        try:
            new_amount = float(context.args[0])
            if new_amount < 10:
                await update.message.reply_text("❌ الحد الأدنى هو $10")
                return
            
            self.trading_amount = new_amount
            await update.message.reply_text(f"✅ تم تحديد المبلغ: <b>${new_amount:.2f}</b>", parse_mode='HTML')
        except ValueError:
            await update.message.reply_text("❌ قيمة غير صحيحة!")

    async def cmd_status(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """أمر /status - حالة البوت"""
        msg = f"🤖 <b>حالة البوت</b>\n"
        msg += f"━━━━━━━━━━━━━━━\n"
        msg += f"⚡ الحالة: <b>{'يعمل ✅' if self.is_running else 'متوقف ⏸️'}</b>\n"
        msg += f"📊 الوضع: <b>{self.trading_mode.upper()}</b>\n"
        msg += f"💰 مبلغ التداول: <b>${self.trading_amount:.2f}</b>\n"
        msg += f"🎯 زوج التداول: <b>{self.symbol}</b>\n"
        msg += f"🧠 AI مدرب: <b>{'نعم ✅' if self.model_trained else 'لا ❌'}</b>\n"
        
        if self.position:
            msg += f"\n📈 <b>صفقة مفتوحة:</b>\n"
            msg += f"💵 سعر الدخول: ${self.position['price']:.2f}\n"
            msg += f"🛑 Stop Loss: ${self.position['stop_loss']:.2f}\n"
            msg += f"✅ Take Profit: ${self.position['take_profit']:.2f}\n"
        
        await update.message.reply_text(msg, parse_mode='HTML')

    async def cmd_help(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """أمر /help - المساعدة"""
        help_text = """
🤖 <b>أوامر البوت</b>
━━━━━━━━━━━━━━━

<b>التحكم الأساسي:</b>
/start - تشغيل البوت
/stop - إيقاف البوت
/status - عرض الحالة

<b>إدارة الحساب:</b>
/balance - عرض الرصيد
/mode [paper/live] - تغيير الوضع
/amount [قيمة] - تحديد مبلغ التداول

<b>معلومات:</b>
/help - عرض المساعدة

━━━━━━━━━━━━━━━
💡 ملاحظة: ابدأ بوضع paper للتجربة!
        """
        await update.message.reply_text(help_text, parse_mode='HTML')

    async def run_telegram_bot(self):
        """تشغيل بوت تليجرام"""
        try:
            self.telegram_app = Application.builder().token(self.telegram_token).build()
            
            # تسجيل الأوامر
            self.telegram_app.add_handler(CommandHandler("start", self.cmd_start))
            self.telegram_app.add_handler(CommandHandler("stop", self.cmd_stop))
            self.telegram_app.add_handler(CommandHandler("balance", self.cmd_balance))
            self.telegram_app.add_handler(CommandHandler("mode", self.cmd_mode))
            self.telegram_app.add_handler(CommandHandler("amount", self.cmd_amount))
            self.telegram_app.add_handler(CommandHandler("status", self.cmd_status))
            self.telegram_app.add_handler(CommandHandler("help", self.cmd_help))
            
            logger.info("✅ بوت تليجرام جاهز")
            await self.telegram_app.run_polling()
            
        except Exception as e:
            logger.error(f"❌ خطأ في بوت تليجرام: {e}")


# ═══════════════════════════════════════════════════════════════════════════
# 🚀 MAIN ENTRY POINT - نقطة البداية
# ═══════════════════════════════════════════════════════════════════════════
async def main():
    """الدالة الرئيسية"""
    bot = AITradingBot()
    
    # تدريب النموذج عند البداية
    logger.info("🔄 تدريب النموذج الأولي...")
    bot.train_ai_model()
    
    # تشغيل بوت تليجرام
    await bot.run_telegram_bot()


if __name__ == "__main__":
    print("""
╔══════════════════════════════════════════════════════════════════════════════╗
║                 🤖 AI TRADING BOT - BINANCE & TELEGRAM                       ║
║                       بوت التداول الذكي - تم التشغيل                       ║
╚══════════════════════════════════════════════════════════════════════════════╝
    """)
    
    asyncio.run(main())
