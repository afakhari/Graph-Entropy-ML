# تحلیل و ارزیابی نقش آنتروپی گراف در پیش‌بینی خواص ساختاری و انتخاب رأس‌های مناسب برای برچسب‌گذاری با استفاده از یادگیری ماشین و شبکه‌های عصبی گرافی

*Analysis and Evaluation of Graph Entropy in Structural Property Prediction and Active Node Selection Using Machine Learning and Graph Neural Networks*

**نسخه پژوهشی با مقاله E36 — ۲۸ دسامبر ۲۰۲۶.** شاخه main شامل نسخه پژوهشی ادغام‌شده است؛ شاخه research/graph-properties برای حفظ تاریخچه باقی مانده است. دو محور اصلی پروژه: پیش‌بینی قطر و شعاع طیفی با Random Forest و GNN؛ انتخاب رأس برای برچسب‌گذاری با GCN و آنتروپی ساختاری. ۱۰ هزار گراف مصنوعی، ۳۹ اجرای ممیزی‌شده یادگیری فعال، و دو اجرای هم‌بودجه GNN معمولی و GNN همراه آنتروپی روی ۶۰۰ گراف. تولید ۱۰۰ هزار گراف هنوز انجام نشده و مشروط به الزام استاد است.

## نقطه شروع
- [مقاله انگلیسی کامل و راهنمای کامپایل LaTeX](paper/README.md)
- [نتایج اصلی و محدودیت‌ها](research_evidence/CORE_RESULTS.md)
- [مرکز شواهد، داده‌ها و مدل‌ها](research_evidence/README.md)
- [راهنمای اجرای CPU ویندوز](graph_properties/RUN_FOUNDATION_FA.md)
- [شواهد مقالات](graph_properties/LITERATURE_EVIDENCE.md)
- [تاریخچه کامل آزمایش‌ها و منابع](graph_properties/RESEARCH_EVIDENCE_REGISTER.md)
- [وضعیت پروژه](PROJECT_STATE.md)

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

---

## مستند نسخه اولیه یادگیری فعال (تاریخچه)
متن زیر از README اولیه حفظ شده است؛ وضعیت اجرای مدل‌ها و نتایج آن با E01–E28 تکمیل شده و برای وضعیت جاری به لینک‌های بالا مراجعه شود.

# استفاده از آنتروپی گراف جهت انتخاب رأس‌های مناسب برای برچسب‌گذاری

این پروژه توسعه و بازتولید محدود چارچوب MIT مقاله Uncertainty for Active Learning on Graphs (ICML 2024) است:
https://github.com/dfuchsgruber/uq-for-al-on-graphs
https://arxiv.org/abs/2405.01462
مجوز و انتساب کد اصلی حفظ شده‌اند.

## اجرا در ویندوز
در صورت نصب قبلی محیط .venv نیازی به نصب مجدد نیست. برای نصب تازه، Python 3.11 نسخه 64 بیتی و در صورت نیاز MSVC Build Tools و سپس install.bat.
- run.bat : پنج روش، بذر 42، پنج مرحله انتخاب، حداکثر 100 epoch.
- run.bat full : پنج روش، سه بذر 42/43/44، بیست مرحله انتخاب، حداکثر 100 epoch.
- .venv\Scripts\python.exe test_entropy_scores.py : آزمون عددی محاسبات.

هر دو حالت CPU و CoraML، یک split و یک initialization برای هر بذر، یک رأس جدید در هر مرحله. ابتدا یک رأس از هر کلاس با استفاده از برچسب واقعی انتخاب می‌شود (فرض آزمایشی متوازن، نه سناریوی کاملاً بدون اطلاع اولیه). انتخاب‌های بعدی فقط از pool آموزش صورت می‌گیرند. مجموعه آزمون برای تنظیم روش‌ها استفاده نمی‌شود.

## روش‌ها
Random؛ Least Confidence (aleatoric_propagated)؛ Predictive Entropy (آنتروپی شانون احتمال کلاس‌ها؛ برای GCN تک نمونه‌ای)؛ Local Graph Entropy (0.5 آنتروپی رأس + 0.5 میانگین همسایگان مستقیم؛ برای رأس منزوی آنتروپی خودش)؛ Graph Entropy Variation (H(G)-H(G-v) با احتمال متناسب با درجه و لگاریتم طبیعی). امتیاز آخر signed است و بیشترین مقدار انتخاب می‌شود؛ حذف فرضی است و گراف آموزش تغییر نمی‌کند. گراف برای محاسبه دو معیار ساختاری ساده و بدون جهت در نظر گرفته می‌شود؛ یال‌های تکراری و حلقه‌ها حذف می‌شوند.

روش محلی اقتباس ساده‌شده یک‌مرحله‌ای است، نه بازتولید کامل مقاله. روش ساختاری مبتنی بر درجه است، نه آنتروپی سلسله‌مراتبی یا von Neumann. وزن 0.5 از پیش تعیین شده و بهینه بودن آن ادعا نمی‌شود.

## خروجی
results_entropy/<timestamp>/ : فایل‌های خام PyTorch، metrics.csv، class_distribution.csv، acquired_nodes.csv، summary_by_step.csv، summary_final_auc.csv و نمودارهای Accuracy/F1/Loss/ECE/آنتروپی توزیع برچسب‌ها. AUC با محور مرحله انتخاب نرمال شده است. انحراف معیار نمونه‌ای با یک اجرا تعریف نمی‌شود. آزمون عددی قبل از آموزش اجرا می‌شود. هیچ ادعایی درباره برتری روش‌ها قبل از اجرای واقعی مطرح نمی‌شود.
خروجی قدیمی results دست‌نخورده می‌ماند. فقط فایل‌های PyTorch محلی و مورد اعتماد را باز کنید.

## منابع روش‌ها
- Fuchsgruber et al., ICML 2024, https://arxiv.org/abs/2405.01462
- Toward Optimal Disease Surveillance with Graph-Based Active Learning, https://pmc.ncbi.nlm.nih.gov/articles/PMC11670094/ (ایده آنتروپی محلی)
- Node Importance Ranking of Complex Networks with Entropy Variation, https://www.mdpi.com/1099-4300/19/7/303 (ایده تغییر آنتروپی)
- Active Learning for Graph Embedding, https://arxiv.org/abs/1705.05085 (پیشینه انتخاب مبتنی بر آنتروپی)
توابع جدید مستقل از کد مخازن دیگر نوشته شده‌اند. نسخه اولیه دو روش روی ویندوز تأیید شده است؛ نسخه پنج‌روش نیازمند تأیید اجرای کامل است.
