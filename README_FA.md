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
