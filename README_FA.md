# World of Legends — فاز اول

این بسته یک نمونه شروع مستقل برای World of Legends است و فایل‌های «سرمربی شو» را تغییر نمی‌دهد.

## امکانات فاز اول
- ثبت/به‌روزرسانی کاربر با Telegram Mini App `initData` معتبر
- فهرست ۵۰ کشور
- انتخاب کشور با محدودیت یک کشور برای هر بازیکن و یک بازیکن برای هر کشور
- پروفایل و خزانه اولیه
- SQLite برای تست و PostgreSQL برای استقرار
- CORS قابل تنظیم
- رابط اولیه Mini App

## اجرای محلی
1. Python 3.11 یا جدیدتر نصب باشد.
2. در پوشه پروژه:
   `python -m venv venv`
3. فعال‌سازی محیط:
   - Linux/macOS: `source venv/bin/activate`
   - Windows: `venv\\Scripts\\activate`
4. نصب:
   `pip install -r requirements.txt`
5. فایل `.env.example` را به `.env` کپی کن و `BOT_TOKEN` واقعی بات را فقط روی سرور قرار بده.
6. اجرای API:
   `uvicorn backend.main:app --host 127.0.0.1 --port 8000`
7. تست:
   `http://127.0.0.1:8000/health`
   و مستندات:
   `http://127.0.0.1:8000/docs`

## اتصال Mini App
- در `frontend/config.js` مقدار `WORLD_EMPIRE_API` را به آدرس HTTPS عمومی API تغییر بده.
- `ALLOWED_ORIGINS` را در `.env` دقیقاً برابر Origin سایت فرانت‌اند قرار بده (فقط scheme + host؛ بدون مسیر).
- در BotFather، URL امن فرانت‌اند را برای Mini App تنظیم کن.
- API فقط `Telegram.WebApp.initData` خام را از هدر `X-Telegram-Init-Data` می‌پذیرد؛ به `initDataUnsafe` اعتماد نکن.

## متغیرهای محیطی
- `BOT_TOKEN`: توکن محرمانه بات تلگرام؛ هرگز در GitHub یا JavaScript قرار نده.
- `DATABASE_URL`: پیش‌فرض SQLite؛ برای PostgreSQL از `postgresql+psycopg://USER:PASSWORD@HOST:5432/DBNAME` استفاده کن.
- `ALLOWED_ORIGINS`: Originهای فرانت‌اند، جداشده با کاما.
- `INITDATA_MAX_AGE`: عمر مجاز initData بر حسب ثانیه.

## نکات مهم
- این نسخه هنوز اقتصاد زمان‌دار، نقشه تعاملی، WebSocket، دیپلماسی و مسابقات را پیاده‌سازی نمی‌کند.
- برای آنلاین واقعی و انتشار عمومی، از PostgreSQL پایدار، HTTPS، پشتیبان‌گیری و محدودسازی درخواست‌ها استفاده کن.
- اطلاعات کشورها و مرزهای نمایشی در فاز نقشه باید با داده جغرافیایی معتبر و سیاست روشن بازی تکمیل شوند.
- جنگ/رقابت در بازی باید با امتیازها و قواعد انتزاعی بازی مدیریت شود، نه دستورالعمل‌های واقعی نظامی.
- قبل از انتشار عمومی، آزمون امنیتی و تست هم‌زمانی انتخاب کشور انجام شود.
