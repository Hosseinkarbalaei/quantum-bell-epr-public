[English](README.md) · [فارسی](README.fa.md)

# پارادوکس EPR و نامساوی بل

![تصویر مفهومی تألیفیِ جفت فوتون و تحلیل‌گرهای قطبش](docs/media/cover.svg)

**حسین کربلایی هادی** | مهندسی برق

نسخهٔ عمومی آموزشی، شامل ۵۰ اسلاید فارسی تعاملی دربارهٔ EPR، اسپین، قطبش نور، نامساوی بل، بازی CHSH و آزمون‌های تجربی. نسخهٔ دانشگاهی اصلی دست‌نخورده باقی مانده است؛ این نسخه، اسناد و تصاویر با مجوز نامشخص را با شکل‌های شماتیک مستقل و پیوند منابع اصلی جایگزین می‌کند.

## اجرا

**نسخهٔ منتشرشده: v0.1.0** | [یادداشت انتشار](https://github.com/Hosseinkarbalaei/quantum-bell-epr-public/releases/tag/v0.1.0)

| دریافت | کاربرد |
|---|---|
| [بستهٔ آفلاین ZIP](https://github.com/Hosseinkarbalaei/quantum-bell-epr-public/releases/download/v0.1.0/quantum-bell-epr-v0.1.0-offline.zip) | استخراج و باز کردن فایل HTML در Chrome یا Edge |
| [فایل مستقل HTML](https://github.com/Hosseinkarbalaei/quantum-bell-epr-public/releases/download/v0.1.0/EPR-Public.html) | اجرای مستقیم در مرورگر |
| [بستهٔ کد منبع ZIP](https://github.com/Hosseinkarbalaei/quantum-bell-epr-public/releases/download/v0.1.0/quantum-bell-epr-v0.1.0-source.zip) | نسخهٔ بازتولیدپذیر، ابزار ساخت و آزمون عددی |
| [کنترل صحت SHA-256](https://github.com/Hosseinkarbalaei/quantum-bell-epr-public/releases/download/v0.1.0/SHA256SUMS.txt) | تطبیق هش فایل دانلودشده |

کلید Space و جهت‌ها برای پیمایش و مرورگر دارای WebGL برای نمایش سه‌بعدی مناسب است. پیوند مقالات به اینترنت نیاز دارد.

نمای شهر و شکل‌های جایگزین، شماتیک آموزشی‌اند، نه نقشهٔ واقعی و نه عکس یا دادهٔ آزمایش. متن کامل مقالات و ترجمه‌های آن‌ها در نسخهٔ عمومی منتشر نشده‌اند؛ پیوند منابع رسمی برقرار است.

## نماهایی از نسخهٔ واقعی

![تحلیل‌گر سه‌بعدی اسپین، اسلاید ۱۷ (مدل آموزشی)](docs/media/spin-analyzer.jpg)

*تحلیل‌گر سه‌بعدی اسپین، اسلاید ۱۷ (مدل آموزشی)*

![هندسهٔ زاویه‌های CHSH، اسلاید ۲۹ (شبیه‌سازی ایده‌آل)](docs/media/chsh-angles.jpg)

*هندسهٔ زاویه‌های CHSH، اسلاید ۲۹ (شبیه‌سازی ایده‌آل)*

این دو تصویر مستقیماً از اجرای فایل منتشرشدهٔ v0.1.0 ثبت شده‌اند؛ شکل دستگاه و خروجی عددی، مدل آموزشی‌اند و دادهٔ اندازه‌گیری نیستند. [روش ثبت و دامنهٔ بررسی](QA.md).

## بازسازی و بررسی

```sh
python build.py
python -m unittest test_physics -v
```

[نقشهٔ راه](ROADMAP.md) · [راهنمای مشارکت](CONTRIBUTING.md) · [منابع](REFERENCES.md) · [دارایی‌ها و حقوق نشر](ASSET-INVENTORY.md) · [اعتبارسنجی](QA.md) · [دامنهٔ مجوز](LICENSE_SCOPE.md)

کد تألیفی با MIT و اجزای شخص ثالث تحت مجوزهای خود منتشر می‌شوند.
