<p align="center"><img src="screenshot.png" alt="Matrix AI API Directory screenshot" width="100%"></p>

# Matrix AI API Directory

[![Live site](https://img.shields.io/badge/Live-site-0f766e?style=flat-square&logo=githubpages&logoColor=white)](https://matrixteam.cv/ai-api-directory/) [![Telegram](https://img.shields.io/badge/Telegram-matrixteam403-26A5E4?style=flat-square&logo=telegram&logoColor=white)](https://t.me/matrixteam403) [![License: MIT](https://img.shields.io/badge/License-MIT-yellow?style=flat-square)](LICENSE)

فهرستی دوزبانه، ریسپانسیو و سبک برای پیدا کردن ارائه‌دهندگان API هوش مصنوعی: توضیح کوتاه، شرایط اعلام‌شده، نشانی API در صورت موجود بودن، مستندات و نکته ایمنی هر سرویس.

**[باز کردن سایت](https://matrixteam.cv/ai-api-directory/)** · [English](#english) · [گزارش مشکل](https://github.com/matrixteam403-hash/ai-api-directory/issues)

## آنچه این صفحه دارد

### به‌روزرسانی ۲۰۲۷/۰۱/۰۱
- ۲۱۱ سرویس: ۴ مورد تازه با برچسب «جدید» (NexRoute با سهمیه روزانه ۱۰۰ هزار توکن، Infercom با ۵ یورو اعتبار ۳۰ روزه طبق شرایط رسمی، UnoRouter با ۱۳۰+ مدل :free و Keenable با ماهانه ۱۰۰ هزار درخواست جست‌وجوی رایگان)، هر چهار مورد روی صفحه رسمی بررسی شده و بدون کارت شروع می‌شوند.
- بررسی موارد موجود: مورد تمام‌شده‌ای برای حذف پیدا نشد (Sybil که رایگانش 2027-01-01 تمام می‌شود در این دایرکتوری نبود).

### به‌روزرسانی ۲۰۲۶/۱۲/۳۱
- ۲۰۷ سرویس: ۱۵ ارائه‌دهنده‌ی رسمی تازه (از جمله Poe API، Cloudflare AI Gateway، Meta Model API، Clarifai، Venice، AkashML، CoreWeave Serverless Inference، GMI Cloud، Meshy، Tripo، Topaz Labs، Neuphonic، Vapi، DeepL و Letta) که نشانی پایه، شرایط رایگان و ثبت‌نام هرکدام از صفحه‌ی رسمی خوانده شده است.
- حذف 01.AI (零一万物): پلتفرم رسمی آن توقف تدریجی API و شارژ را اعلام کرده است.
- اصلاح نشانی پایه‌ی Mistral به `https://api.mistral.ai/v1`، پیوند AI21 (studio.ai21.com اکنون به ai21.com هدایت می‌شود)، نام‌های تازه‌ی Google Cloud Gemini Platform (Vertex AI سابق) و OCI Enterprise AI، و به‌روزرسانی پیوندهای قدیمی ۳۷ سرویس.
- «ذخیره‌شده‌ها»: دکمه‌ی ستاره روی هر کارت و در پنجره‌ی جزئیات، فیلتر «ذخیره‌شده‌ها» (`?saved=1`)؛ فهرست فقط در همین مرورگر (localStorage) نگه داشته می‌شود.
- پیوند مستقیم به هر سرویس: `?p=<id>` پنجره‌ی جزئیات همان سرویس را باز می‌کند و دکمه‌ی «کپی پیوند» در پنجره هست.
- دسترس‌پذیری: Tab داخل پنجره‌های باز (جزئیات، مقایسه، میان‌برها) می‌چرخد و بیرون نمی‌رود؛ کلاس `.sr` برای متن مخصوص صفحه‌خوان تعریف شد تا عنوان ستون اول جدول مقایسه دیگر روی صفحه دیده نشود.

### چیدمان دسته‌ای (۲۰۲۶/۱۲/۳۰)
- ۲۱۱ سرویس در هشت بخش با عنوان و شمارنده: مدل‌های زبانی و استنتاج، روترها و گیت‌وی‌ها، تصویر و ویدئو، گفتار و صدا، جست‌وجو و امبدینگ، اسناد و OCR، ابزار ایجنت‌ها، و واسط‌های معرفی‌شده‌ی تست‌نشده.
- نوار ناوبری دسته‌ها: روی دسکتاپ زیر هدر چسبان می‌ماند و بخش فعلی را هنگام اسکرول روشن می‌کند؛ روی موبایل یک ردیف چیپ قابل اسکرول افقی است.
- فیلترها: دسته (`?cat=`)، فقط رایگان (`?free=1`)، سازگار با OpenAI (`?oai=1`)، فقط دارای نشانی API، دسترسی از ایران؛ ترتیب‌ها: پیش‌فرض، نام، دارای API، رایگان‌ها اول، تازه‌ترین.
- ردیف «منتخب‌ها» با یک انتخاب از هر دسته و نوار آمار (کل، در فیلتر فعلی، رسمی، رایگان، سازگار با OpenAI، نشانی API، تعداد دسته، تازه‌ها).
- برچسب «رایگان» فقط وقتی روی کارت می‌آید که صفحه‌ی رسمی قیمت، پلن یا اعتبار رایگان را ذکر کرده باشد.

### جست‌وجو و فیلتر
- جست‌وجوی زنده در نام، دامنه، نشانی سایت و API، مستندات، توضیحات، شرایط، نکات ایمنی و دسته‌بندی — در هر دو زبان.
- نرمال‌سازی فارسی: «ي/ى → ی»، «ك → ک»، «أ/إ/آ → ا»، «ة → ه»، حذف اعراب و کسک‌ها (ZWNJ/ZWJ)، و تبدیل ارقام فارسی و عربی به لاتین. فاصله‌ها بی‌اثرند.
- فیلتر دسته‌بندی با شمارنده، فیلتر «فقط رایگان» (`?free=1`)، فیلتر «سازگار با OpenAI» (`?oai=1`)، فیلتر «فقط دارای نشانی API»، فیلتر «دسترسی از ایران» (بدون VPN شناخته‌شده / نامعلوم / VPN لازم) و مرتب‌سازی (پیش‌فرض، نام، اولویت به موارد دارای API، رایگان‌ها اول، تازه‌ترین).
- دکمه‌ی «پاک کردن همه فیلترها» همه‌ی فیلترها، تگ، ترتیب و عبارت جست‌وجو را یک‌جا پاک می‌کند.
- هایلایت عبارت جست‌وجو در نام و توضیح هر کارت (با نرمال‌سازی فارسی هم جور می‌شود؛ متن داده همیشه escape می‌شود).
- شمارنده نتیجه با `aria-live` و حالت خالی گویا: عبارت جست‌وجو، یک نکته و دکمه‌ی پاک‌سازی.

### مرور داده‌ها
- فیلتر «فقط دارای نشانی API» و جست‌وجو با هم کار می‌کنند و هر دو در URL می‌مانند (`?q=…&api=1`).
- شمارنده‌ی «در فیلتر فعلی» در بالای صفحه با هر فیلتر به‌روز می‌شود و عدد را از مجموع کل جدا نشان می‌دهد.
- «پاک کردن همه فیلترها» همه‌ی فیلترها را برمی‌گرداند، یک ورودی تاریخچه می‌سازد (دکمه‌ی برگشت به فیلترهای قبلی برمی‌گردد)، و URL را پاک می‌کند.
- فهرست کوتاه «پیشنهاد برای شروع» بالای فهرست: هشت سرویس متنوع با نشانی API و توضیح کوتاه؛ هر کدام پنجره‌ی جزئیات را باز می‌کند. با فعال بودن هر فیلتر یا جست‌وجو پنهان می‌شود.
- مقایسه: دکمه‌ی «مقایسه» روی هر کارت تا چهار سرویس را در نواری پایین صفحه نگه می‌دارد، و پنجره‌ی مقایسه نشانی API، دسته، وضعیت ایران، تگ‌ها، شرایط و دامنه را کنار هم در یک جدول نشان می‌دهد.
- شمارش در فیلتر API: با جست‌وجو، عدد روی دکمه به نتایج منطبق (مثلاً «دارای API (از ۴ نتیجه)») تغییر می‌کند، نه کل فهرست.
- نام فهرست برای صفحه‌خوان تعداد نتیجه را هم می‌گوید («فهرست ارائه‌دهندگان · نمایش ۴ از ۶۲ سرویس»).
- کارت هر سرویس: مونوگرام دوحرفی، دامنه، دسته، برچسب «تأییدشده»/«تأییدنشده»، برچسب «لینک HTTP»، خط «مناسب برای» (کاربر مناسب هر سرویس)، ردیف تگ‌های کلیک‌پذیر، شرایط اعلام‌شده، نشانی API (تست‌نشده)، نکته ایمنی، لینک مستندات و دکمه‌های بازدید و کپی.
- تگ‌ها از داده‌ها ساخته می‌شوند (چند مدل، پلن رایگان، اعتبار هدیه، کدنویسی، واسط، تأییدنشده و…) و هر کدام برچسب دوزبانه دارند. کلیک روی تگ فهرست را فیلتر می‌کند، تگ فعال به URL اضافه می‌شود (`?tag=…`) و با چیپ بالای فهرست یا کلیک دوباره پاک می‌شود.
- نوار تگ‌ها مرتب است: سه تگ اول در یک ردیف تمیز، بقیه در بخش جمع‌شونده‌ی «+n» (باز ماندن هر کارت حتی بعد از تغییر زبان حفظ می‌شود)، و در صفحه‌های خیلی باریک همان ردیف اول به‌جای شکستن، افقی اسکرول می‌شود. تگ‌های اضافی با یک انیمیشن کوتاه باز می‌شوند (در حالت کاهش حرکت خاموش است).
- برچسب دسترسی از ایران روی هر کارت: «بدون VPN شناخته‌شده»، «نامعلوم» یا «VPN لازم است»، با علامت «؟» و توضیح کوتاه هنگام نگه داشتن موس. یک خط راهنما زیر کنترل فیلتر هم می‌گوید این وضعیت حدسی است. این وضعیت فقط از دامنه و CDN حدس زده می‌شود و تست زنده نیست.
- دکمه‌ی «جزئیات» روی هر کارت یک پنجره باز می‌کند: نشانی سایت، API و مستندات، دسته، منبع داده، پیوندهای رسمی مرجع، حدس دسترسی از ایران، همه تگ‌ها، و نمونه‌ی `curl` متناسب با پروتکل API (فقط برای سرویس‌های دارای نشانی پایه). نمونه هرگز ارسال نمی‌شود. پنجره با `Esc`، دکمه بستن یا کلیک بیرون بسته می‌شود و فوکوس را به همان کارت برمی‌گرداند. باز و بسته شدنش انیمیشن کوتاه دارد (در حالت کاهش حرکت خاموش است). تگ‌های پنجره کلیک‌پذیرند، تگ فعال را نشان می‌دهند، و پنجره را می‌بندند تا نتیجه دیده شود.
- بخش «سرویس‌ها در یک نگاه»: چهار شاخص کلیدی، میله‌های سهم دسته‌بندی‌ها و حلقه‌ی درصد سرویس‌های دارای نشانی API.
- آمار هیرو: شمار سرویس‌ها، مستندات رسمی، نشانی API (با درصد) و سرویس‌های دارای دسترسی «بدون VPN شناخته‌شده».
- آمار هیرو مستقیماً از داده‌ها محاسبه می‌شود، نه دستی. درصد نشانی API در شاخص جداگانه‌ای نوشته می‌شود، پس شمارش صعودی عدد را پاک نمی‌کند.

### هم‌رسانی و میان‌برها
- نشانی اشتراک‌پذیر: جست‌وجو، دسته، فیلترهای API/رایگان/OpenAI، تگ، دسترسی از ایران، ترتیب و زبان در URL نگه داشته می‌شوند و با باز کردن لینک همان نما برمی‌گردد. تایپ در جست‌وجو فوراً نتیجه را نشان می‌دهد و بعد از یک وقفه‌ی کوتاه URL را با یک ورودی تاریخچه به‌روز می‌کند (دکمه‌ی برگشت یک قدم برمی‌گردد، نه برای هر حرف):
  `?q=open&cat=…&api=1&free=1&oai=1&tag=coding&ir=open&sort=api&lang=en`
- میان‌برها: `/` جست‌وجو را فوکوس می‌کند، `Esc` فقط عبارت جست‌وجو را پاک می‌کند (فیلترها می‌مانند)، `←/→` دسته‌ی بعدی یا قبلی را انتخاب می‌کند، `L` زبان را عوض می‌کند، `T` به بالای صفحه می‌رود و `?` راهنمای میان‌برها را باز می‌کند. میان‌برها وقتی در کادر ورودی هستید غیرفعال‌اند.
- دکمه‌ی «بالا» بعد از اسکرول، با حلقه‌ی درصد پیشرفت خواندن صفحه، و توست برای نتیجه‌ی کپی.

## دسترس‌پذیری و عملکرد

- لینک «رفتن به محتوای اصلی»، فوکوس نمایان برای همه‌ی کنترل‌ها، `aria-pressed` روی کلیدهای زبان و فیلترها، `aria-labelledby` روی هر کارت، برچسب `aria` برای لینک‌ها و حلقه‌ی درصد، و `role="status"` برای توست.
- چیدمان RTL/LTR کامل: با تغییر زبان، `lang` و `dir` و برچسب‌های دسترس‌پذیری همه‌ی بخش‌ها یک‌جا عوض می‌شوند.
- احترام به `prefers-reduced-motion`: همه‌ی انیمیشن‌ها و انتقال‌ها خاموش می‌شوند (شامل حلقه‌ی پیشرفت، باز شدن جزئیات و افکت هاور کارت‌ها).
- خوانایی: متن توضیح سرویس‌ها اندازه و فاصله‌ی خط مناسب دارد (در فارسی کمی بزرگ‌تر و بازتر)، و کلمات طولانی بدون سرریز می‌شکنند.
- سبک و بدون وابستگی: یک فایل HTML، فونت محلی و آیکون‌های SVG درون‌خطی. هیچ درخواست خارجی برای فونت یا آیکون زده نمی‌شود.
- امن‌سازی خروجی: همه‌ی متن‌های داده پیش از تزریق در HTML escape می‌شوند.
- بدون سرریز افقی از ۳۲۰px تا ۱۴۴۰px در هر دو زبان؛ نمونه‌های کد داخل کادر خودشان اسکرول می‌شوند و نشانی‌های طولانی می‌شکنند.
- طراحی بدون قاب: کارت‌ها، هیرو و کادرهای داخلی به‌جای خط دور، با پس‌زمینه‌ی ملایم از هم جدا می‌شوند و در موبایل (تا ۶۴۰px) لبه‌به‌لبه‌اند؛ دکمه‌ی «بازدید سایت» در موبایل تمام‌عرض است.

## ساختار داده

داده‌ها در ثابت `DATA` داخل `index.html` هستند و هر مورد این فیلدها را دارد:

| فیلد | معنی |
| --- | --- |
| `id` | شناسه‌ی یکتا |
| `name` | نام سرویس |
| `url` | نشانی سایت (https یا http) |
| `cat` | «مستندات رسمی» یا «پرووایدرهای معرفی‌شده» |
| `group` | بخش صفحه: `llm`، `router`، `image-video`، `speech`، `search-embed`، `doc-ocr`، `agent-tools` یا `relay` (فقط موارد معرفی‌شده) |
| `addedAt` | تاریخ افزودن (YYYY-MM-DD) |
| `short`, `desc` | توضیح کوتاه و کامل (فارسی) |
| `fit` | جمله‌ی «مناسب برای»: سرویس چه هست و برای چه کسی خوب است |
| `tags` | شناسه‌های تگ (کلیدهای `TAGS`؛ هر تگ برچسب فارسی و انگلیسی دارد) |
| `ir` | حدس دسترسی از ایران: `open`، `check` یا `vpn` |
| `irNote` | توضیح کوتاه حدس دسترسی (فارسی؛ معادل انگلیسی در `en.irNote`) |
| `offer`, `risk` | شرایط اعلام‌شده و نکته ایمنی (فارسی) |
| `base` | نشانی API، در صورت وجود (فقط https) |
| `protocol` | نوع endpoint برای ساخت نمونه‌ی درخواست؛ نمونه‌های OpenAI-compatible، Anthropic Messages، Gemini و Replicate جدا شده‌اند |
| `docs` | لینک مستندات، در صورت وجود |
| `sources` | پیوندهای https به مستندات رسمی API، مدل‌ها و قیمت‌گذاری برای موارد رسمی |
| `verified` | آیا مورد از مستندات رسمی آمده |
| `en` | همان متن‌های کوتاه، کامل، شرایط، ایمنی، «مناسب برای» و یادداشت به انگلیسی |
| `status`, `note` | یادداشت داخلی (در کارت رندر نمی‌شوند) |

برای افزودن سرویس، یک آبجکت به `DATA` اضافه کنید و `python3 -m unittest discover -s tests` را اجرا کنید.

## اجرا

پروژه استاتیک است و مرحله‌ی نصب یا ساخت ندارد. `index.html` را مستقیم باز کنید یا در پوشه پروژه:

```bash
python3 -m http.server 8000
```

سپس `http://localhost:8000` را باز کنید.

## آزمون

```bash
python3 -m unittest discover -s tests -v
```

تست‌های `tests/test_data.py` یکتایی شناسه‌ها، وجود نام و توضیح، دسته‌های مجاز، https بودن نشانی‌ها و منابع رسمی، کامل و انگلیسی بودن متن‌های `en`، رکوردهای رسمی جدید و نمونه‌های پروتکل‌محور را بررسی می‌کنند. این تست‌ها اتصال یا اعتبار زنده‌ی خود APIها را آزمایش نمی‌کنند.

## استقرار

شاخه‌ی `main` منبع سایت است و با GitHub Pages روی `https://matrixteam.cv/ai-api-directory/` منتشر می‌شود. هر تغییر روی `main` پس از چند دقیقه در سایت زنده دیده می‌شود.

> **مهم:** شرایط رایگان، نام مدل‌ها، اعتبار و نشانی API موارد معرفی‌شده مستقلاً تست نشده‌اند و ممکن است تغییر کنند، منقضی شوند یا نیازمند پرداخت باشند. موارد «مستندات رسمی» بر پایه‌ی مستندات‌اند، نه تست عملی حساب یا API. هیچ سرویس ناشناسی را با داده حساس یا کلید شخصی امتحان نکنید. ارتباط با هیچ ارائه‌دهنده‌ای تأیید یا تضمین نمی‌شود.

## English

A bilingual, responsive directory of AI API providers. Since 2027-01-01 it lists 211 services in eight category sections (LLMs & inference, routers & gateways, image & video, speech & audio, search & embeddings, documents & OCR, agent tools, and untested community relays), each with a heading and count. A category bar stays pinned under the header on desktop and highlights the section you are reading; on phones it is a sideways-scrolling chip row. Filters cover category (`?cat=`), free tier (`?free=1`, only where the official pricing page states one), OpenAI-compatible (`?oai=1`), API address and Iran access, with sorts for default, name, API first, free first and newest. A top-picks row and a stats bar sit above the list. Every entry carries a `group` field naming its section. Each card shows a short "Best for" line (what the service is and who it suits), an "Access from Iran" chip (no VPN known / unknown / VPN likely needed, inferred from the domain and CDN, not a live test) and a clean tag row: the first three tags stay on one line, the rest collapse behind "+n" (open state kept across language switches) and scroll sideways on very narrow screens. Tags (multi-model, free tier, gift credit, coding, relay, unconfirmed…) each have a Persian and English label; a tag filters the list and is kept in the URL (`?tag=`). The Iran chip carries a `?` marker (the status is a guess) plus a tooltip and a short line under the filter; a "Details" button on every card opens a panel with the site, API and docs links, category, data source, Iran guess, all tags and a copyable `curl` sample of the request shape (only when an API address exists; it is never sent). The panel opens and closes with a short animation (off under reduced motion), and closes with `Esc`, its close button or a click outside; it returns focus to the card. Tags inside the panel are clickable, mark the active tag and close the panel so the result is visible. Typing in search filters at once and updates the URL after a short pause with one history entry, so Back steps once, not per letter. The API-only filter and search combine and both stay in the URL (`?q=…&api=1`). The hero has a "shown now" counter that follows the filters, and Clear all filters restores everything, clears the URL and adds one history entry, so Back returns to your previous filters. Changing category animates the cards gently. A "Start here" shortlist at the top of the list offers eight different services with an API address and hides while any filter is active. A Compare button on each card keeps up to four services in a tray, and a compare dialog shows their API address, category, Iran status, tags, offer and domain in one table. With a search, the API filter shows how many matches have an API address. The list label for screen readers carries the result count. Extra tags open with a short fade and slide (off under reduced motion). An Iran-access filter (`?ir=`) and a "Clear all filters" button sit next to the other controls, and the hero counts services with API addresses (with a percentage) and services with no known VPN need. Search works across names, domains, API and docs addresses, descriptions, best-for lines, tag labels, offers, safety notes and categories in both languages, with Persian text normalization (Arabic letter variants, diacritics, ZWNJ and Persian/Arabic digits). Category and "API address only" filters, a sort control and a shareable URL (`?q=&cat=&api=1&sort=&lang=en`) restore the same view. A "Providers at a glance" section shows key numbers, category shares and the percentage of services with an API address. The UI is fully available in Persian (RTL, default) and English (LTR), with `lang`, `dir` and all labels switched together.

Update 2026-12-31: 15 new official providers (Poe API, Cloudflare AI Gateway, Meta Model API, Clarifai, Venice, AkashML, CoreWeave Serverless Inference, GMI Cloud, Meshy, Tripo, Topaz Labs, Neuphonic, Vapi, DeepL and Letta), each checked on its official docs and pricing pages; 01.AI removed after its platform announced the end of API service; the Mistral base URL corrected to `https://api.mistral.ai/v1`; renamed products (Google Cloud Gemini Platform, formerly Vertex AI; OCI Enterprise AI) and 37 outdated links refreshed. New UI: a star button saves providers locally (localStorage only) with a "Saved" filter (`?saved=1`); `?p=<id>` opens a provider's details directly and the panel has a "Copy link" button; Tab now stays inside open dialogs, and a `.sr` utility hides screen-reader-only text such as the compare table's corner header.

Official entries now expose first-party API, model-catalogue, and pricing references in Details; request snippets use the provider's documented protocol where it differs from OpenAI-compatible chat completions.

Search terms are highlighted in card names and descriptions, and the empty state echoes the query with a hint. Keyboard shortcuts: `/` focuses search, `Esc` clears it, `←/→` change category, `L` switches language, `T` goes to the top and `?` opens the shortcut help dialog. The back-to-top button draws your read progress as a ring. Hero numbers count up on first paint, and cards ease in on first load, category change and language change, with their sections following in a short stagger. Card hover, card motion, counting and the progress ring all stop under `prefers-reduced-motion`. Accessibility: skip link, visible focus, `aria-pressed`, `aria-live` result count, labelled cards and a `prefers-reduced-motion` fallback. Performance: one static HTML file, a locally bundled Vazirmatn font and inline SVG icons, so there are no external font or icon requests. All directory text is HTML-escaped before rendering. Run `python3 -m unittest discover -s tests -v` to check the data and markup invariants.

The layout is frameless: cards, the hero and inner boxes are separated by soft backgrounds instead of outlines, run edge to edge on phones (up to 640px), and never scroll sideways from 320px to 1440px; code samples scroll inside their own box.

**[Live site](https://matrixteam.cv/ai-api-directory/)**

Provider offers, claims and community-listed API URLs have not been independently tested and can expire or require payment. Entries labelled official documentation are based on provider documentation, not live API tests. Review pricing, privacy and security before use. Providers are opened only when you select a link.

## License

[MIT](LICENSE). Provider names and logos belong to their respective owners; listing does not imply affiliation or endorsement.
