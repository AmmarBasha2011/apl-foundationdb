Last updated: 2026-12-07

# مكتبة foundationdb للغة APL

مكتبة fdb للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `fdb`.

## التثبيت

```
عمار مكتبة تحميل foundationdb
```

أو من داخل مشروعك:

```apl
استورد fdb
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `fdb`، فلازم تكون متسطبة:

```
pip install foundationdb
```

## الكلمات اللي بتضيفها

**46 عنصراً عربياً** (الدوال: 29، الثوابت: 17).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فدب_ابي_فيرسيون` | `fdb.api_version` | دالة |
| `فدب_افتح` | `fdb.open` | دالة |
| `فدب_ترانساكتيونال` | `fdb.transactional` | دالة |
| `فدب_جلب_ابي_فيرسيون` | `fdb.get_api_version` | دالة |
| `فدب_سوبسباك_يمبل_سوبسباك` | `fdb.subspace_impl.Subspace` | دالة |
| `فدب_سوبسباك_يمبل_سوبسباك_اس_فاونداتيوندب_مفتاح` | `fdb.subspace_impl.Subspace.as_foundationdb_key` | دالة |
| `فدب_سوبسباك_يمبل_سوبسباك_باك` | `fdb.subspace_impl.Subspace.pack` | دالة |
| `فدب_سوبسباك_يمبل_سوبسباك_باك_ويث_فيرسيونستامب` | `fdb.subspace_impl.Subspace.pack_with_versionstamp` | دالة |
| `فدب_سوبسباك_يمبل_سوبسباك_سوبسباك` | `fdb.subspace_impl.Subspace.subspace` | دالة |
| `فدب_سوبسباك_يمبل_سوبسباك_مدى` | `fdb.subspace_impl.Subspace.range` | دالة |
| `فدب_سوبسباك_يمبل_سوبسباك_مفتاح` | `fdb.subspace_impl.Subspace.key` | دالة |
| `فدب_سوبسباك_يمبل_سوبسباك_ونباك` | `fdb.subspace_impl.Subspace.unpack` | دالة |
| `فدب_سوبسباك_يمبل_سوبسباك_يحتوي` | `fdb.subspace_impl.Subspace.contains` | دالة |
| `فدب_صف_باك` | `fdb.tuple.pack` | دالة |
| `فدب_صف_باك_ويث_فيرسيونستامب` | `fdb.tuple.pack_with_versionstamp` | دالة |
| `فدب_صف_سينجل_عشري` | `fdb.tuple.SingleFloat` | دالة |
| `فدب_صف_فيرسيونستامب` | `fdb.tuple.Versionstamp` | دالة |
| `فدب_صف_فيرسيونستامب_إلى_بايتات` | `fdb.tuple.Versionstamp.to_bytes` | دالة |
| `فدب_صف_فيرسيونستامب_فاليدات_تر_فيرسيون` | `fdb.tuple.Versionstamp.validate_tr_version` | دالة |
| `فدب_صف_فيرسيونستامب_فاليدات_وسير_فيرسيون` | `fdb.tuple.Versionstamp.validate_user_version` | دالة |
| `فدب_صف_فيرسيونستامب_فروم_بايتات` | `fdb.tuple.Versionstamp.from_bytes` | دالة |
| `فدب_صف_فيرسيونستامب_كومبليتيد` | `fdb.tuple.Versionstamp.completed` | دالة |
| `فدب_صف_فيرسيونستامب_هل_كومبليت` | `fdb.tuple.Versionstamp.is_complete` | دالة |
| `فدب_صف_فيرسيونستامب_ينكومبليت` | `fdb.tuple.Versionstamp.incomplete` | دالة |
| `فدب_صف_كومبار` | `fdb.tuple.compare` | دالة |
| `فدب_صف_مدى` | `fdb.tuple.range` | دالة |
| `فدب_صف_ونباك` | `fdb.tuple.unpack` | دالة |
| `فدب_صف_يملك_ينكومبليت_فيرسيونستامب` | `fdb.tuple.has_incomplete_versionstamp` | دالة |
| `فدب_هل_ابي_فيرسيون_سيليكتيد` | `fdb.is_api_version_selected` | دالة |
| `فدب_ابيفيرسيون_FDB_فيرسيون` | `fdb.apiversion.FDB_VERSION` | ثابت |
| `فدب_ابيفيرسيون_لاتيست_API_فيرسيون` | `fdb.apiversion.LATEST_API_VERSION` | ثابت |
| `فدب_صف_BYTES_CODE` | `fdb.tuple.BYTES_CODE` | ثابت |
| `فدب_صف_FALSE_CODE` | `fdb.tuple.FALSE_CODE` | ثابت |
| `فدب_صف_FLOAT_CODE` | `fdb.tuple.FLOAT_CODE` | ثابت |
| `فدب_صف_INT_ZERO_CODE` | `fdb.tuple.INT_ZERO_CODE` | ثابت |
| `فدب_صف_NEG_INT_START` | `fdb.tuple.NEG_INT_START` | ثابت |
| `فدب_صف_NULL_CODE` | `fdb.tuple.NULL_CODE` | ثابت |
| `فدب_صف_POS_INT_END` | `fdb.tuple.POS_INT_END` | ثابت |
| `فدب_صف_TRUE_CODE` | `fdb.tuple.TRUE_CODE` | ثابت |
| `فدب_صف_UUID_CODE` | `fdb.tuple.UUID_CODE` | ثابت |
| `فدب_صف_داوبل_CODE` | `fdb.tuple.DOUBLE_CODE` | ثابت |
| `فدب_صف_فيرسيونستامب_CODE` | `fdb.tuple.VERSIONSTAMP_CODE` | ثابت |
| `فدب_صف_فيرسيونستامب_طول` | `fdb.tuple.Versionstamp.LENGTH` | ثابت |
| `فدب_صف_نص_CODE` | `fdb.tuple.STRING_CODE` | ثابت |
| `فدب_صف_نيستيد_CODE` | `fdb.tuple.NESTED_CODE` | ثابت |
| `فدب_لاتيست_API_فيرسيون` | `fdb.LATEST_API_VERSION` | ثابت |
