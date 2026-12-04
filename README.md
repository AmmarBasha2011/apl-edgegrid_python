# مكتبة edgegrid_python للغة APL

مكتبة akamai للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `akamai`.

## التثبيت

```
عمار مكتبة تحميل edgegrid_python
```

أو من داخل مشروعك:

```apl
استورد akamai
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `akamai`، فلازم تكون متسطبة:

```
pip install edgegrid-python
```

## الكلمات اللي بتضيفها

**21 عنصراً عربياً** (الدوال: 21، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `اكامي_يدجيجريد_يدجيجريد_أساس_64_شا_256` | `akamai.edgegrid.edgegrid.base64_sha256` | دالة |
| `اكامي_يدجيجريد_يدجيجريد_أساس_64_هماك_شا_256` | `akamai.edgegrid.edgegrid.base64_hmac_sha256` | دالة |
| `اكامي_يدجيجريد_يدجيجريد_اقرأ_بودي_كونتينت` | `akamai.edgegrid.edgegrid.read_body_content` | دالة |
| `اكامي_يدجيجريد_يدجيجريد_اقرأ_تدفق_اند_ريويند` | `akamai.edgegrid.edgegrid.read_stream_and_rewind` | دالة |
| `اكامي_يدجيجريد_يدجيجريد_جديد_نونك` | `akamai.edgegrid.edgegrid.new_nonce` | دالة |
| `اكامي_يدجيجريد_يدجيجريد_ديتيرمين_بودي_طول` | `akamai.edgegrid.edgegrid.determine_body_len` | دالة |
| `اكامي_يدجيجريد_يدجيجريد_يج_تيميستامب` | `akamai.edgegrid.edgegrid.eg_timestamp` | دالة |
| `اكامي_يدجيجريد_يدجيجريد_يدج_جريد_اوث` | `akamai.edgegrid.edgegrid.EdgeGridAuth` | دالة |
| `اكامي_يدجيجريد_يدجيجريد_يدج_جريد_اوث_فروم_يدجيرك` | `akamai.edgegrid.edgegrid.EdgeGridAuth.from_edgerc` | دالة |
| `اكامي_يدجيجريد_يدجيجريد_يدج_جريد_اوث_هاندل_ريديريكت` | `akamai.edgegrid.edgegrid.EdgeGridAuth.handle_redirect` | دالة |
| `اكامي_يدجيجريد_يدجيجريد_يدج_جريد_اوث_هيديرس` | `akamai.edgegrid.edgegrid.EdgeGridAuthHeaders` | دالة |
| `اكامي_يدجيجريد_يدجيجريد_يدج_جريد_اوث_هيديرس_جلب_هيدير_فيرسيونس` | `akamai.edgegrid.edgegrid.EdgeGridAuthHeaders.get_header_versions` | دالة |
| `اكامي_يدجيجريد_يدجيجريد_يدج_جريد_اوث_هيديرس_سيجن_ريكويست` | `akamai.edgegrid.edgegrid.EdgeGridAuthHeaders.sign_request` | دالة |
| `اكامي_يدجيجريد_يدجيجريد_يدج_جريد_اوث_هيديرس_كانونيكاليز_هيديرس` | `akamai.edgegrid.edgegrid.EdgeGridAuthHeaders.canonicalize_headers` | دالة |
| `اكامي_يدجيجريد_يدجيجريد_يدج_جريد_اوث_هيديرس_ماك_اوث_هيدير` | `akamai.edgegrid.edgegrid.EdgeGridAuthHeaders.make_auth_header` | دالة |
| `اكامي_يدجيجريد_يدجيجريد_يدج_جريد_اوث_هيديرس_ماك_بيانات_إلى_سيجن` | `akamai.edgegrid.edgegrid.EdgeGridAuthHeaders.make_data_to_sign` | دالة |
| `اكامي_يدجيجريد_يدجيجريد_يدج_جريد_اوث_هيديرس_ماك_سيجنينج_مفتاح` | `akamai.edgegrid.edgegrid.EdgeGridAuthHeaders.make_signing_key` | دالة |
| `اكامي_يدجيجريد_يدجيجريد_يدج_جريد_اوث_هيديرس_ماك_كونتينت_هاش` | `akamai.edgegrid.edgegrid.EdgeGridAuthHeaders.make_content_hash` | دالة |
| `اكامي_يدجيجريد_يدجيرك_يدج_رك` | `akamai.edgegrid.edgerc.EdgeRc` | دالة |
| `اكامي_يدجيجريد_يدجيرك_يدج_رك_جيتليست` | `akamai.edgegrid.edgerc.EdgeRc.getlist` | دالة |
| `اكامي_يدجيجريد_يدجيرك_يدج_رك_وبتيونكسفورم` | `akamai.edgegrid.edgerc.EdgeRc.optionxform` | دالة |
