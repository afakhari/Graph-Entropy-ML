# تحلیل و ارزیابی نقش آنتروپی گراف در پیش‌بینی خواص ساختاری و انتخاب رأس‌های مناسب برای برچسب‌گذاری با استفاده از یادگیری ماشین و شبکه‌های عصبی گرافی

*Analysis and Evaluation of Graph Entropy in Structural Property Prediction and Active Node Selection Using Machine Learning and Graph Neural Networks*

**نسخه پژوهشی با مقاله E36 — ۲۸ دسامبر ۲۰۲۶.** شاخه main شامل نسخه پژوهشی ادغام‌شده است؛ شاخه research/graph-properties برای حفظ تاریخچه باقی مانده است. دو محور اصلی پروژه: پیش‌بینی قطر و شعاع طیفی با Random Forest و GNN؛ انتخاب رأس برای برچسب‌گذاری با GCN و آنتروپی ساختاری. ۱۰ هزار گراف مصنوعی، ۳۹ اجرای ممیزی‌شده یادگیری فعال، و دو اجرای هم‌بودجه GNN معمولی و GNN همراه آنتروپی روی ۶۰۰ گراف. تولید ۱۰۰ هزار گراف هنوز انجام نشده و مشروط به الزام استاد است.

## نقطه شروع
- [مقاله انگلیسی کامل و راهنمای کامپایل LaTeX](paper/README.md)
- [نتایج اصلی و محدودیت‌ها](research_evidence/CORE_RESULTS.md)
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
