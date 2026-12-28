# اجرای نسخه پژوهشی روی CPU ویندوز
در پوشه اصلی مخزن، روی شاخه main، از محیط مجازی قبلی استفاده کنید. نیازی به نصب مجدد وابستگی‌ها، دریافت ECHO-Synth یا اجرای GitHub Actions نیست اگر محیط قبلی PyG سالم باشد.

## کنترل سریع
```bat
git pull
.venv\Scripts\python.exe -m unittest graph_properties.test_foundation
.venv\Scripts\python.exe -m graph_properties.dataset_io property_results\graphs.csv --seed 42
```
اعتبارسنجی ۱۰ هزار ردیف و آزمون‌های جدید در محیط دستیار موفق بوده است. این بررسی داده را تغییر نمی‌دهد.

## آزمایش کوچک GNN برای پیش‌بینی خواص
```bat
.venv\Scripts\python.exe -m graph_properties.gnn_demo --input property_results\graphs.csv --out results_gnn_demo_600 --limit 600 --epochs 15
```
ورودی همچنین می‌تواند ZIP دارای graphs.csv باشد. پوشه خروجی باید جدید باشد. مدل GCN اصلی از مثال MIT پروژه ECHO وارد می‌شود؛ داده و فرایند آموزش از پروژه حاضر. دو هدف: قطر و شعاع طیفی ماتریس مجاورت. ۶۰۰ نمونه اول، seed 42، تقسیم گروه‌بندی‌شده WL به 384/96/120 در محیط دستیار، بسته به نسخه NetworkX ممکن است تغییر کند؛ شناسه‌های واقعی در splits.json ذخیره می‌شوند. آموزش و نرمال‌سازی اهداف فقط از داده آموزش؛ انتخاب checkpoint با اعتبارسنجی؛ MAE و R2 در واحد اصلی. مقایسه RF چندخروجی با همان داده آموزش/آزمون (متمایز از RF تک‌هدف E21). زمان گزارش شامل استخراج ویژگی‌ها و آماده‌سازی داده نیست. یک اجرای آموزشی کوچک نه بازتولید مقاله و نه اثبات برتری.
خروجی: settings.json, splits.json, metrics.csv, predictions.csv, model.pt. موفقیت فقط وقتی settings.json دارای status=complete باشد. آزمایش‌های واقعی E26/E28 پس از تدوین راهنمای اولیه انجام و آرشیو شده‌اند؛ برای نتایج ثبت‌شده به research_evidence/CORE_RESULTS.md مراجعه کنید. اجرای مجدد برای مشاهده نتایج ضروری نیست. برای بررسی خروجی، فایل‌های CSV و JSON و لاگ ترمینال کافی است؛ checkpoint را محلی حفظ کنید.

## در صورت الزام ۱۰۰ هزار گراف (فعلاً اجرا نشود)
```bat
.venv\Scripts\python.exe -m graph_properties.benchmark --graphs 100000 --out property_results --generate-only
```
ابتدا نسخه پشتیبان تهیه کنید؛ فایل CSV موجود پیش از ادامه کنترل می‌شود. در صورت داده ناقص/ناسازگار اجرای جدید متوقف می‌شود. فایل معتبر قبلی خودکار حذف یا بازنویسی نمی‌شود. نتیجه قدیمی prediction.csv برای ۱۰ هزار گراف است و در حالت generate-only به‌روزرسانی نمی‌شود. نسخه و منشأ مولد را برای توسعه بیشتر ثبت کنید. 
