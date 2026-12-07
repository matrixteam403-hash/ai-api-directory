<p align="center"><img src="screenshot.png" alt="Matrix AI API Directory screenshot" width="100%"></p>

# Matrix AI API Directory

فهرستی فارسی و ریسپانسیو برای پیدا کردن ارائه‌دهندگان API هوش مصنوعی، دیدن توضیحات، شرایط اعلام‌شده و نشانی API در موارد موجود.

**[باز کردن سایت](https://matrixteam403-hash.github.io/ai-api-directory/)** · [English](#english) · [گزارش مشکل](https://github.com/matrixteam403-hash/ai-api-directory/issues)

## امکانات

- جست‌وجو در نام، نشانی و توضیحات ارائه‌دهندگان
- فیلتر مستندات رسمی و ارائه‌دهندگان معرفی‌شده
- نمایش و کپی آدرس سایت و آدرس API در صورت موجود بودن
- طراحی مشکی و سبز، مناسب موبایل، تبلت و دسکتاپ
- برچسب‌گذاری مطالب برگرفته از مستندات رسمی و موارد تست‌نشده
- رابط فارسی و انگلیسی؛ **توضیحات ارائه‌دهندگان فعلاً فارسی‌اند**

> **مهم:** شرایط رایگان، نام مدل‌ها، اعتبار و نشانی API موارد معرفی‌شده مستقلاً تست نشده‌اند و ممکن است تغییر کنند، منقضی شده یا نیازمند پرداخت باشند. موارد «مستندات رسمی» بر پایه مستندات‌اند، نه تست عملی حساب یا API. هیچ سرویس ناشناسی را با داده حساس یا کلید شخصی امتحان نکنید. ارتباط با هیچ ارائه‌دهنده‌ای تأیید یا تضمین نمی‌شود.

## اجرا و توسعه

پروژه استاتیک است و مرحله نصب یا ساخت ندارد. `index.html` را در مرورگر باز کنید یا در پوشه پروژه اجرا کنید:

```bash
python3 -m http.server 8000
```

سپس به `http://localhost:8000` بروید. داده‌ها داخل ثابت `DATA` در فایل `index.html` قرار دارند. دسترسی به فونت Google و faviconهای Google نیازمند شبکه است؛ در صورت قطع شبکه فونت و نشان جایگزین استفاده می‌شود. ارسال محتوا به سایت‌های ارائه‌دهنده صرفاً با کلیک شما انجام می‌شود. امکان کپی در مرورگر به دسترسی کلیپ‌بورد و محیط امن وابسته است.

### آزمون

```bash
python3 -m unittest discover -s tests -v
```

این تست‌ها ساختار داده را بررسی می‌کنند و آزمایش اتصال یا اعتبار APIها نیستند.

## English

A static directory of AI API providers with search, filtering, API addresses when available, and responsive dark-green styling. UI navigation supports Persian and English; provider descriptions are currently Persian.

**[Live site](https://matrixteam403-hash.github.io/ai-api-directory/)**

Provider offers, claims and community-listed API URLs have not been independently tested and can expire or require payment. Entries labelled official documentation are based on provider documentation, not live API tests. Review pricing, privacy and security before use. The site loads Google Fonts and favicon images from Google when network access is available; providers are opened only when you select a link.

## License

[MIT](LICENSE). Provider names and logos belong to their respective owners; listing does not imply affiliation or endorsement.
