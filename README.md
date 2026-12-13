# Khadamati Portal

بوابة روابط مستقلة لا تتصل بقاعدة البيانات ولا تتطلب تثبيت مكتبات إضافية.

1. ارفع محتويات ZIP إلى مستودع GitHub جديد `khadamati-portal`.
2. أنشئ خدمة جديدة من المستودع في مشروع Railway الحالي.
3. في Variables أضف `CLAIMS_URL` و`CONTRACTS_URL`، وضع الرابط العام الكامل HTTPS لكل نظام، من Settings / Networking في خدمته. يمكن استخدام reference variables كذلك، مثل `https://${{khadamati-daily-contracts.RAILWAY_PUBLIC_DOMAIN}}`.
4. اعتمد التغييرات في الخدمة الجديدة، ثم Settings / Networking / Generate Domain.
5. اختبر الرابطين. لا تغير إعدادات الأنظمة الأخرى أو PostgreSQL.

تشغيل محلي: `python app.py` ثم http://localhost:8080. في حال غياب رابط يظهر زر غير قابل للنقر.
