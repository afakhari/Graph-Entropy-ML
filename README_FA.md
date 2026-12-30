# تحلیل و ارزیابی نقش آنتروپی گراف در پیش‌بینی خواص ساختاری و انتخاب رأس‌های مناسب برای برچسب‌گذاری با استفاده از یادگیری ماشین و شبکه‌های عصبی گرافی

*Analysis and Evaluation of Graph Entropy in Structural Property Prediction and Active Node Selection Using Machine Learning and Graph Neural Networks*

**نسخه نهایی تجربی پنج‌بذری — ۳۰ دسامبر ۲۰۲۶.** ۱۵۰ اجرای یادگیری فعال، ۱۰ اجرای رگرسیون GCN، سه بازتولید زمانی و ۳۶۰ بنچمارک مستقل تکمیل شده‌اند. نسخه سه‌بذری قبلی صرفاً سابقه پژوهش است. مجموعه ۱۰ هزار گراف مصنوعی حفظ شده است.

## مشارکت‌های پژوهشی پروژه

سهم این پروژه، بررسی تجربی نقش آنتروپی گراف در دو مسئله پیش‌بینی خواص ساختاری و انتخاب رأس است. این کار شامل ساخت و اعتبارسنجی مجموعه ۱۰ هزار گراف، مقایسه ویژگی‌های آنتروپی در Random Forest، محاسبه و ممیزی آنتروپی ساختاری، مقایسه روش‌های پوشش اجتماعات و انتخاب رأس، و ارزیابی GCN با و بدون ویژگی‌های آنتروپی است. نتایج مثبت و منفی، تنظیمات و شواهد آزمایش‌ها در مقاله و مخزن ثبت شده‌اند.

زیرساخت یادگیری فعال از چارچوب پژوهشی Fuchsgruber و همکاران (ICML 2024) توسعه یافته و مدل GCN پیش‌بینی خواص از نمونه مرجع ECHO اقتباس شده است. تفکیک مشارکت‌های این پژوهش از اجزای استفاده‌شده، همراه با منابع و مجوزها، در [NOTICE.md](NOTICE.md) آمده است.

## نقطه شروع
- [مقاله نهایی انگلیسی و راهنمای کامپایل](paper/README.md)
- [ارائه نهایی فارسی ۱۴ اسلایدی و کد تولید](presentation/README.md)
- [نتایج نهایی پنج‌بذری و محدودیت‌ها](research_evidence/revision_2026_12_30/README.md)
- [پاسخ مستند به اصلاحات استاد](docs/research/INSTRUCTOR_RESPONSE_FA.md)
- [نتایج تاریخی سه‌بذری](research_evidence/CORE_RESULTS.md)
- [مرکز شواهد، داده‌ها و مدل‌ها](research_evidence/README.md)
- [راهنمای اجرای CPU ویندوز](docs/research/RUN_FOUNDATION_FA.md)
- [شواهد مقالات](docs/research/LITERATURE_EVIDENCE.md)
- [تاریخچه کامل آزمایش‌ها و منابع](docs/research/RESEARCH_EVIDENCE_REGISTER.md)
- [مستندات پژوهش](docs/README.md)
- [منابع ارائه](presentation/README.md)

برای مشاهده نتایج، آموزش مجدد لازم نیست. هر ۱۶ فایل شواهد، از جمله سه آرشیو خام، در کامیت 22cd33ff552799215c81e880460859cefc7bc1b9 در GitHub ثبت و با شناسه محتوای Git تأیید شده‌اند. برای کنترل فایل‌های دریافت‌شده دستور `.venv\Scripts\python.exe import_evidence.py` را اجرا کنید.

## اجرای سریع (در محیط موجود ویندوز)
```bat
git switch main
git pull --ff-only origin main
.venv\Scripts\python.exe -m unittest graph_properties.test_foundation
```
برای آماده‌سازی یک کپی مستقل از آرشیو داده ثبت‌شده:
```bat
.venv\Scripts\python.exe -m zipfile -e research_evidence\raw\property_results_10000.zip .
```
فقط در صورت نبود پوشه property_results یا در پوشه مجزای تازه استخراج کنید؛ فایل‌های فعلی را بازنویسی نکنید. دستورات آموزش و بازتولید در راهنمای بالا ثبت شده‌اند. آزمایش تکمیلی لازم نیست مگر الزام استاد. همه workflowهای پژوهشی دستی هستند؛ GitHub Actions را برای بازتولید نتایج موجود اجرا نکنید.

مستندات نسخه اولیه و تاریخچه توسعه در [نسخه بایگانی‌شده](https://github.com/afakhari/Graph-Entropy-ML/tree/65d0c6cc179357a3309148c8b8816c93f9c8ef9b) حفظ شده‌اند.
