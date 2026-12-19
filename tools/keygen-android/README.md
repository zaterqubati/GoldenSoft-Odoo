# مولد مفاتيح Golden Soft (أندرويد)

تطبيق يصدر تراخيص Golden Soft على الجوال نفسه، بدون إنترنت.

- المفتاح السري (Ed25519) يُستورد مرة واحدة من ملف `GoldenSoft-license-private-key.txt`، ويُحفظ مشفّراً بالرقم السري (AES-GCM + PBKDF2).
- التطبيق لا يملك صلاحية الإنترنت، ويمنع لقطات الشاشة، ويُقفل عند الخروج منه.
- المفاتيح بنفس صيغة وحدة `gs_license`: `GS1.<payload>.<signature>`.
- الاختبارات: `tests/compare_ed25519.py` (تطابق التوقيع مع Python) و`tests/ui_test.py` (الشاشات في متصفح حقيقي بمفتاح تجريبي).
- البناء: `.github/workflows/keygen-apk.yml` ينشر `GoldenSoftKeyGen.apk` في Releases.
