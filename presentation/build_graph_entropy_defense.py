"""Build the Persian defense deck. Python 3 + python-pptx; no training or network."""
from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.xmlchemy import OxmlElement

P=Presentation(); P.slide_width=Inches(13.333333); P.slide_height=Inches(7.5)
W,H=13.333333,7.5
NAVY='17364C'; TEAL='137C80'; INK='203648'; SLATE='667786'; MUTED='D9E4E8'; PAPER='F7FAFB'; WHITE='FFFFFF'; RUST='B7634E'; LIGHT='E5F2F1'; FONT='Noto Sans Arabic'; LATIN='Aptos'

def rgb(c):return RGBColor.from_string(c)
def rect(s,x,y,w,h,fill,stroke=None,radius=False):
    z=s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE if radius else MSO_SHAPE.RECTANGLE,Inches(x),Inches(y),Inches(w),Inches(h));z.fill.solid();z.fill.fore_color.rgb=rgb(fill);z.line.fill.background() if not stroke else None
    if stroke:z.line.color.rgb=rgb(stroke);z.line.width=Pt(.6)
    if radius:z.adjustments[0]=0.11
    return z

def text(s,x,y,w,h,t,sz=22,c=INK,bold=False,rtl=True,align=None,margin=0.05):
    z=s.shapes.add_textbox(Inches(x),Inches(y),Inches(w),Inches(h));tf=z.text_frame;tf.clear();tf.word_wrap=True;tf.margin_left=tf.margin_right=Inches(margin);tf.margin_top=tf.margin_bottom=Inches(0);tf.vertical_anchor=MSO_ANCHOR.MIDDLE
    for i,line in enumerate(t.split('\n')):
        p=tf.paragraphs[0] if i==0 else tf.add_paragraph();p.alignment=align or (PP_ALIGN.RIGHT if rtl else PP_ALIGN.LEFT);p.space_after=Pt(3);p.space_before=Pt(0);p.line_spacing=1.16
        pr=p._p.get_or_add_pPr();pr.set('rtl','1' if rtl else '0');r=p.add_run();r.text=line; r.font.name=FONT if rtl else LATIN;r.font.size=Pt(sz);r.font.bold=bold;r.font.color.rgb=rgb(c);rp=r._r.get_or_add_rPr();rp.set('lang','fa-IR' if rtl else 'en-US');cs=OxmlElement('a:cs');cs.set('typeface',FONT);rp.append(cs)
    return z

def note(s,t):
    s.notes_slide.notes_text_frame.text=t

def slide(title,sub=''):
    s=P.slides.add_slide(P.slide_layouts[6]);s.background.fill.solid();s.background.fill.fore_color.rgb=rgb(PAPER)
    rect(s,0,0,W,.13,TEAL);text(s,.55,.26,12.2,.70,title,29,NAVY,True)
    if sub:text(s,.55,1.00,12.2,.47,sub,15,SLATE)
    rect(s,.55,1.57,12.2,.023,MUTED);rect(s,.55,7.04,12.2,.02,MUTED)
    text(s,.55,7.08,1.1,.3,f'{len(P.slides):02d}',11,SLATE,False,False)
    text(s,6.05,7.08,6.7,.30,'پژوهش آنتروپی گراف | دانشگاه علم و صنعت ایران',10,SLATE)
    return s

def panel(s,x,y,w,h,title,body):
    rect(s,x,y,w,h,WHITE,MUTED,True);rect(s,x+w-.06,y+.22,.06,h-.44,TEAL);text(s,x+.23,y+.18,w-.48,.50,title,20,NAVY,True);text(s,x+.23,y+.78,w-.48,h-.95,body,17,INK)

def banner(s,t,y=6.22):
    rect(s,.65,y,12.03,.62,LIGHT);text(s,.85,y+.035,11.64,.55,t,16,TEAL,True)

def metric(s,x,y,w,v,label,detail=''):
    rect(s,x,y,w,1.55,WHITE,MUTED,True);text(s,x+.17,y+.12,w-.34,.64,v,37,TEAL,True,False,PP_ALIGN.CENTER);text(s,x+.12,y+.82,w-.24,.38,label,16,NAVY,True,True,PP_ALIGN.CENTER)
    if detail:text(s,x+.12,y+1.18,w-.24,.28,detail,11,SLATE,False,True,PP_ALIGN.CENTER)

def table(s,x,y,width,headers,rows,fracs,fs=16,rowh=.58):
    xx=x
    for h,f in zip(headers,fracs):
        ww=width*f;rect(s,xx,y,ww,rowh,NAVY);text(s,xx+.06,y+.04,ww-.12,rowh-.08,h,fs,WHITE,True,False,PP_ALIGN.CENTER);xx+=ww
    for i,row in enumerate(rows):
        xx=x;yy=y+(i+1)*rowh
        for j,(v,f) in enumerate(zip(row,fracs)):
            ww=width*f;rect(s,xx,yy,ww,rowh,WHITE if i%2==0 else 'EDF3F5');text(s,xx+.07,yy+.03,ww-.14,rowh-.06,v,fs,INK,j==0,False,PP_ALIGN.LEFT if j==0 else PP_ALIGN.CENTER);xx+=ww
    rect(s,x,y+(len(rows)+1)*rowh,width,.025,MUTED)

# 01 title
s=P.slides.add_slide(P.slide_layouts[6]);s.background.fill.solid();s.background.fill.fore_color.rgb=rgb(NAVY);rect(s,0,0,W,.17,TEAL)
text(s,.65,.48,12.0,.55,'پروژه پژوهشی | نسخه نهایی پنج‌بذری',19,'A5D6D3',True)
text(s,.65,1.22,12.0,1.62,'تحلیل و ارزیابی نقش آنتروپی گراف\nدر یادگیری ماشین و انتخاب رأس برای برچسب‌گذاری',36,WHITE,True)
text(s,.65,3.02,12.0,.64,'پیش‌بینی خواص ساختاری و یادگیری فعال با GCN',23,'C5DEE0')
for x,w,v,label in [(9.13,3.45,'150','اجرای یادگیری فعال'),(5.1,3.45,'10','اجرای رگرسیون'),(1.07,3.45,'360','بنچمارک انتخاب رأس')]:
    rect(s,x,4.25,w,1.16,'24475B');text(s,x+.1,4.34,w-.2,.5,v,32,WHITE,True,False,PP_ALIGN.CENTER);text(s,x+.1,4.9,w-.2,.35,label,14,'C5DEE0',False,True,PP_ALIGN.CENTER)
text(s,.65,5.8,12,1.15,'امیرعلی فخاری | دانشگاه علم و صنعت ایران\nاستاد: دکتر علائیان',20,WHITE)
note(s,'در این ارائه دو پرسش اصلی را پاسخ می‌دهم: آیا ویژگی‌های آنتروپی به پیش‌بینی خواص گراف کمک می‌کنند و آیا انتخاب رأس بر مبنای آنتروپی پس از کنترل درجه و پوشش اجتماع همچنان مزیت دارد؟')
# 02
s=slide('دو پرسش پژوهش، یک مبنای مشترک','آنتروپی، ساختار گراف را توصیف می‌کند؛ اما الزاماً اطلاعات برچسب‌ها را اندازه نمی‌گیرد.')
panel(s,6.77,1.87,5.9,3.78,'۱ | پیش‌بینی خواص گراف','آیا افزودن ویژگی‌های آنتروپی به مدل یادگیری، تخمین قطر و شعاع طیفی را بهبود می‌دهد؟\n\nکنترل: GCN معمولی و Random Forest')
panel(s,.66,1.87,5.9,3.78,'۲ | یادگیری فعال','با بودجه محدود برچسب‌گذاری، کدام رأس‌ها باید انتخاب شوند؟\n\nکنترل: Random، درجه و پوشش اجتماعات')
banner(s,'سهم پژوهش: تفکیک اثر آنتروپی از عوامل ساختاری ساده‌تر، نه ادعای الگوریتم برتر جهانی.')
note(s,'قطر بیشترین فاصله کوتاه‌ترین مسیر در گراف همبند است؛ شعاع طیفی بزرگ‌ترین قدرمطلق مقدار ویژه ماتریس مجاورت. در محور دوم مدل طبقه‌بندی پس از هر انتخاب دوباره آموزش داده می‌شود.')
# 03
s=slide('از آنتروپی ساختاری تا امتیاز هر رأس','تقسیم گراف به اجتماع‌ها، حجم درجات و یال‌های مرزی را در نظر می‌گیرد.')
# stylized mathematical flow
for i,(x,title,formula,body) in enumerate([(8.78,'آنتروپی یک‌بعدی','H₁ = Σᵥ (dᵥ/W) log₂(W/dᵥ)','اطلاعات توزیع جرم درجه'),(4.72,'آنتروپی دوبعدی','H₂ = Σᵥ sᵥ','اطلاعات درون و بین اجتماعات'),(.65,'امتیاز ساختاری','sᵥ = (dᵥ/W) log₂(W꜀/dᵥ)\n+ (bᵥ/W) log₂(W/W꜀)','سهم رأس از توصیف ساختار')]):
    rect(s,x,2.00,3.88,3.36,WHITE,MUTED,True);text(s,x+.12,2.17,3.64,.55,title,19,NAVY,True,True,PP_ALIGN.CENTER);text(s,x+.12,2.97,3.64,1.18,formula,17,TEAL,True,False,PP_ALIGN.CENTER);text(s,x+.12,4.53,3.64,.45,body,14,SLATE,False,True,PP_ALIGN.CENTER)
banner(s,'d: درجه رأس | W: مجموع درجات | W꜀: حجم اجتماع | b: درجه مرزی')
note(s,'پارتیشن با greedy modularity ساخته می‌شود. مجموع امتیاز رأس‌ها برابر H2 برای همان پارتیشن است. این انتساب با فرم ثابت دو‌سطحی SES ارتباط جبری دارد و یک فرمول جدید مستقل معرفی نمی‌شود.')
# 04
s=slide('پروتکل آزمایش و کنترل‌های مقایسه','نسخه نهایی: پنج بذر تصادفی ۴۲ تا ۴۶؛ همه سیاست‌ها تحت بودجه یکسان')
metric(s,9.7,1.85,2.95,'2','گراف استنادی','Cora-ML / CiteSeer');metric(s,6.68,1.85,2.95,'15','سیاست انتخاب');metric(s,3.66,1.85,2.95,'5','بذر تصادفی');metric(s,.64,1.85,2.95,'20','پرس‌وجوی افزوده')
panel(s,6.77,3.67,5.9,2.37,'یادگیری فعال','GCN | سقف ۳۰۰ Epoch | توقف زودهنگام\n۳۱۵۰ مرحله آموزش در ۱۵۰ اجرا')
panel(s,.66,3.67,5.9,2.37,'رگرسیون','۶۰۰ گراف از مجموعه ۱۰هزار گراف\nپنج جفت GCN با ۲۰۰ Epoch؛ RF متناظر')
banner(s,'تقسیم داده و برچسب‌های اولیه هر Seed مشترک‌اند؛ بودجه ۲۰ شامل برچسب‌های اعتبارسنجی نیست.')
note(s,'Cora-ML دارای ۲۸۱۰ و CiteSeer دارای ۱۶۸۱ رأس در مؤلفه همبند مورد استفاده هستند. مجموعه‌های اعتبارسنجی و آزمون جداگانه‌اند؛ داده‌های CitationFull استفاده شده‌اند نه تقسیم Planetoid.')
# 05
s=slide('طراحی Ablation: دو عامل مستقل','پوشش اجتماع را ثابت نگه می‌داریم و نوع رتبه‌بندی را تغییر می‌دهیم.')
table(s,.65,2.00,12.03,['Ranking','No coverage','With coverage'],[['Random','Random','Community Coverage'],['Degree','Degree Ranking','Degree Coverage'],['Structural','Structural Entropy','Structural Coverage']],[.26,.37,.37],19,.78)
text(s,.75,5.26,11.85,.75,'مقایسه تعیین‌کننده: Structural Coverage در برابر Degree Coverage، زیرا هر دو از پوشش مشترک استفاده می‌کنند.',19,TEAL,True)
banner(s,'حذف آنتروپی: Community Coverage؛ جایگزینی آنتروپی با درجه: Degree Coverage')
note(s,'در پوشش اجتماع، انتخاب از اجتماع‌های دارای کمترین تعداد مطلق برچسب میان اجتماع‌های واجد کاندید انجام می‌شود. برای حالت تصادفی، انتخاب در مجموعه رأس‌های واجد شرایط یکنواخت است.')
# 06
s=slide('نتایج اصلی یادگیری فعال','Macro-F1 AULC (%) | میانگین ± انحراف معیار نمونه‌ای؛ ۵ بذر')
rows=[['Random','54.97 ± 9.81','59.78 ± 4.79'],['Degree Ranking','57.41 ± 3.94','58.86 ± 3.05'],['Structural Entropy','55.11 ± 5.30','57.92 ± 3.61'],['Community Coverage','56.88 ± 11.04','58.40 ± 6.24'],['Degree Coverage','62.65 ± 5.21','60.02 ± 4.30'],['Structural Coverage','62.82 ± 5.03','59.39 ± 4.87']]
table(s,.7,1.85,11.93,['Method','Cora-ML','CiteSeer'],rows,[.44,.28,.28],17,.55)
banner(s,'در مقایسه با Random، روش ساختاری ترکیبی در Cora-ML بهتر است؛ در CiteSeer برتری ندارد.')
note(s,'AULC مساحت نرمال‌شده زیر منحنی ۲۱ نقطه از صفر تا ۲۰ برچسب اضافه است. Macro-F1 همه کلاس‌ها را با وزن مساوی لحاظ می‌کند. در ضمیمه مقاله همه ۱۵ روش و چهار معیار گزارش شده‌اند.')
# 07
s=slide('اثر مستقل آنتروپی محدود است','اختلاف میانگین Macro-F1 AULC نسبت به روش کنترل، بر حسب واحد درصد')
table(s,.67,1.88,12,['Contrast','Cora-ML','CiteSeer'],[['Structural − Community Coverage','+5.94','+0.99'],['Structural − Degree Coverage','+0.17','−0.63'],['Structural Coverage − Pure Entropy','+7.71','+1.47'],['Hybrid − Random','+6.60','+1.55']],[.56,.22,.22],16,.72)
banner(s,'پوشش و درجه بخش مهمی از اثر را توضیح می‌دهند؛ برتری مستقل آنتروپی اثبات نشده است.')
note(s,'بازه اطمینان تقریبی مقایسه ساختاری با درجه در Cora از منفی ۱٫۲۸ تا مثبت ۱٫۶۳ و در CiteSeer از منفی ۳٫۰۱ تا مثبت ۱٫۷۵ است. با پنج جفت، حداقل p آزمون دقیق دوطرفه ۰٫۰۶۲۵ است؛ عدم معناداری به معنی اثبات هم‌ارزی نیست.')
# 08
s=slide('چرا پوشش اهمیت دارد؟','تعداد اجتماعات متمایز در ۲۰ انتخاب، میانگین پنج بذر')
methods=['Random','Structural Entropy','Community Coverage','Degree Coverage','Structural Coverage','Hybrid Coverage'];A=[8.2,4.8,20,20,20,14.8];B=[11,5.8,20,20,20,16.6]
text(s,3.20,1.77,4.45,.42,'Cora-ML',18,NAVY,True,False,PP_ALIGN.CENTER);text(s,8.08,1.77,4.45,.42,'CiteSeer',18,NAVY,True,False,PP_ALIGN.CENTER)
for i,m in enumerate(methods):
    yy=2.33+i*.58;text(s,.65,yy,2.55,.35,m,14,INK,False,False)
    for x,v in [(3.22,A[i]),(8.10,B[i])]:
        rect(s,x,yy+.04,3.72,.24,MUTED);rect(s,x,yy+.04,3.72*v/20,.24,TEAL if 'Structural Coverage'==m else '789BAA');text(s,x+3.77,yy-.05,.65,.36,f'{v:g}',13,INK,True,False,PP_ALIGN.RIGHT)
banner(s,'پوشش ساختاری ≠ توازن کلاس‌ها؛ کلاس رأس‌های بدون برچسب در انتخاب استفاده نمی‌شود.')
note(s,'رتبه‌بندی ساختاری به‌تنهایی در چند اجتماع متمرکز می‌شود. هر سه سیاست پوششی در این داده‌ها ۲۰ اجتماع متمایز را پوشش دادند. این نتیجه نشان‌دهنده تنوع توپولوژیک است نه اثبات توازن کلاس‌ها.')
# 09
s=slide('هم‌پوشانی آنتروپی و درجه','همبستگی رتبه‌ای Spearman با درجه رأس')
table(s,.7,1.88,11.93,['Score','Cora-ML','CiteSeer'],[['H1','1.000','1.000'],['SES-style','0.975','0.945'],['Structural','0.955','0.902'],['Entropy Reduction','0.833','0.830'],['Boundary Degree','0.472','0.477']],[.44,.28,.28],18,.60)
text(s,.82,5.68,11.69,.46,'در هر ۱۰ جفت اجرای H1 Coverage و Degree Coverage، ترتیب رأس‌ها و منحنی‌های عملکرد یکسان بود.',17,TEAL,True)
banner(s,'این هم‌ارزی به محدوده درجه در دو گراف مطالعه‌شده وابسته است.')
note(s,'اگر x=d/W باشد، مشتق x log2(1/x) برابر (ln(1/x)-1)/ln2 است و برای x<1/e مثبت است. در محدوده مشاهده‌شده رتبه‌بندی H1 با درجه هم‌جهت است.')
# 10
s=slide('رگرسیون: آنتروپی برای قطر مفیدتر است','MAE میانگین ± SD | مقدار کمتر بهتر است؛ پنج جفت بذر')
table(s,.7,1.83,11.93,['Model','Diameter MAE','Spectral radius MAE'],[['GCN','2.179 ± 0.948','0.625 ± 0.314'],['GCN + Entropy','1.661 ± 0.544','0.557 ± 0.142'],['Random Forest','1.273 ± 0.178','0.377 ± 0.040']],[.36,.32,.32],17,.68)
metric(s,6.84,4.83,5.82,'23.78%','کاهش خطای قطر','بهبود در ۵ از ۵ بذر');metric(s,.67,4.83,5.82,'10.77%','کاهش خطای شعاع طیفی','بهبود در ۲ از ۵ بذر')
note(s,'مقایسه بر اساس نسبت میانگین MAE است. RF با پنج ویژگی متعارف روی همان تقسیم داده میانگین خطای پایین‌تری دارد. تغییر readout و ورودی ویژگی باهم انجام می‌شود؛ اثر هر مؤلفه جداگانه در GCN شناسایی نشده است.')
# 11
s=slide('پاسخ به افزایش تعداد Epoch','شواهد همگرایی از تاریخچه آموزش و اعتبارسنجی')
metric(s,8.76,1.90,3.88,'270,500','Epoch در طبقه‌بندی');metric(s,4.71,1.90,3.88,'573','آموزش بیش از ۱۰۰ Epoch');metric(s,.66,1.90,3.88,'13','آموزش در سقف ۳۰۰')
panel(s,6.77,3.75,5.9,2.10,'رگرسیون: بهترین مدل','هر ۱۰ کمینه Loss اعتبارسنجی پس از Epoch ۱۰۰ رخ داد.')
panel(s,.66,3.75,5.9,2.10,'بهبود داخل مسیر آموزش','میانگین بهترین Loss تا Epoch ۲۰۰ نسبت به ۱۰۰ حدود ۲۸٪ کمتر شد.')
banner(s,'این شواهد به افزایش سقف آموزش اعتبار می‌دهد؛ اثر خالص آن بر دقت آزمون جداگانه اندازه‌گیری نشده است.')
note(s,'توقف زودهنگام همچنان فعال است. میانگین بهترین Loss استاندارد اعتبارسنجی از ۰٫۱۲۲۶۶ به ۰٫۰۸۸۰۸ رسیده است. مقایسه آزمون نسخه تاریخی و جدید را نباید فقط به تعداد Epoch نسبت داد.')
# 12
s=slide('هزینه محاسباتی: پیش‌پردازش، گلوگاه اصلی','۳۶۰ تکرار معتبر از ۱۲ روش مستقل از پیش‌بینی مدل؛ بدون آموزش مجدد GCN')
table(s,.67,1.92,12,['Structural Coverage','Cora-ML','CiteSeer'],[['20 queries (total)','9.600 s','1.016 s'],['Initial / cold','9.572 s','1.002 s'],['Remaining 19 queries','17.834 ms','13.921 ms']],[.46,.27,.27],17,.77)
rect(s,.67,5.20,12,1.34,WHITE,MUTED,True);text(s,.90,5.27,11.53,.38,'کنترل Sleep',18,NAVY,True);text(s,.90,5.77,11.53,.49,'سه اجرای مجدد با همان منحنی‌ها؛ زمان‌های جدید فقط در گزارش زمان‌بندی جایگزین شدند.',16,INK)
note(s,'مقادیر میانه جداگانه‌اند و لزوماً جمع دقیق ندارند. پیش‌پردازش شامل اجتماع‌یابی و امتیازدهی است. بنچمارک AGE و Predictive Entropy و FeatProp را پوشش نمی‌دهد؛ برتری سرعت کل نسبت به آن‌ها ادعا نمی‌شود. Random و Degree Ranking در زمان کل سریع‌تر هستند.')
# 13
s=slide('نتیجه پژوهش و محدودیت‌ها','پاسخ مستند به خواسته‌های استاد: پنج Seed، میانگین و SD، Ablation، Epoch بیشتر')
panel(s,6.77,1.82,5.9,2.0,'نتیجه مثبت','آنتروپی به تخمین قطر در GCN کمک کرد؛ پوشش اجتماعات رتبه‌بندی ساختاری را بهبود داد.')
panel(s,.66,1.82,5.9,2.0,'نتیجه مشروط','با کنترل درجه، مزیت مستقل آنتروپی کوچک و وابسته به داده است؛ RF همچنان قوی‌تر است.')
panel(s,6.77,4.03,5.9,1.83,'محدودیت‌ها','دو گراف استنادی، پنج بذر، برچسب‌های اولیه متوازن و اعتبارسنجی جداگانه.')
panel(s,.66,4.03,5.9,1.83,'بازتولیدپذیری','۱۵۰ اجرا، جداول هر بذر، آرشیوها، هش‌ها و کد ممیزی در شواهد پژوهش.')
banner(s,'دستاورد: تفکیک اطلاعات توپولوژیک، درجه، پوشش و اطلاعات برچسب؛ نه ادعای برتری همگانی.')
note(s,'مولد سراسری PyTorch در CPU کاملاً در هر فاز reseed نشده است. نتایج در این پروتکل معتبرند اما نباید ادعای جداسازی کامل تصادفی بودن مطرح کرد. منابع: Li & Pan 2016؛ Kipf & Welling 2017؛ Madhawa & Murata 2020؛ Ma et al. 2023؛ Fuchsgruber et al. 2024؛ Xie et al. 2025؛ ECHO 2026. جزئیات و منابع کامل در مقاله و GitHub هستند.')
# 14
s=slide('سپاس از توجه شما','پرسش و پاسخ')
rect(s,.65,2.02,12.02,2.67,NAVY, radius=True);text(s,1.12,2.30,11.08,1.03,'آنتروپی چه زمانی اطلاعاتی فراتر از درجه و پوشش ایجاد می‌کند؟',28,WHITE,True,True,PP_ALIGN.CENTER);text(s,1.12,3.68,11.08,.56,'پرسش اصلی برای ادامه پژوهش',18,'C5DEE0',False,True,PP_ALIGN.CENTER)
text(s,.75,5.1,11.83,.48,'github.com/afakhari/Graph-Entropy-ML',20,TEAL,True,False,PP_ALIGN.CENTER)
text(s,.75,5.75,11.83,.68,'مقاله نهایی و جداول کامل شواهد در مخزن پروژه قابل بررسی‌اند.',17,SLATE,False,True,PP_ALIGN.CENTER)
note(s,'در پاسخ به سؤال استاد درباره نتیجه منفی، تأکید کنید که طراحی کنترل‌شده نشان داد مقایسه صرف با Random کافی نیست و درجه و پوشش باید به‌صورت مجزا کنترل شوند.')

out=Path(__file__).resolve().parent/'Graph_Entropy_Defense_FA.pptx';P.save(out);print(f'{len(P.slides)} slides: {out}')
