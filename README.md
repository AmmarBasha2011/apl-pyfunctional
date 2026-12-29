Last updated: 2026-12-05

# مكتبة pyfunctional للغة APL

مكتبة functional للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `functional`.

## التثبيت

```
عمار مكتبة تحميل pyfunctional
```

أو من داخل مشروعك:

```apl
استورد functional
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `functional`، فلازم تكون متسطبة:

```
pip install pyfunctional
```

## الكلمات اللي بتضيفها

**200 عنصراً عربياً** (الدوال: 193، الثوابت: 7).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فونكتيونال_بيبيلين_تسلسل` | `functional.pipeline.Sequence` | دالة |
| `فونكتيونال_بيبيلين_تسلسل_آخر` | `functional.pipeline.Sequence.last` | دالة |
| `فونكتيونال_بيبيلين_تسلسل_آخر_خيار` | `functional.pipeline.Sequence.last_option` | دالة |
| `فونكتيونال_بيبيلين_تسلسل_أدنى` | `functional.pipeline.Sequence.min` | دالة |
| `فونكتيونال_بيبيلين_تسلسل_أدنى_حسب` | `functional.pipeline.Sequence.min_by` | دالة |
| `فونكتيونال_بيبيلين_تسلسل_أسقط` | `functional.pipeline.Sequence.drop` | دالة |
| `فونكتيونال_بيبيلين_تسلسل_أسقط_وهيل` | `functional.pipeline.Sequence.drop_while` | دالة |
| `فونكتيونال_بيبيلين_تسلسل_أسقط_يمين` | `functional.pipeline.Sequence.drop_right` | دالة |
| `فونكتيونال_بيبيلين_تسلسل_أقصى` | `functional.pipeline.Sequence.max` | دالة |
| `فونكتيونال_بيبيلين_تسلسل_أقصى_حسب` | `functional.pipeline.Sequence.max_by` | دالة |
| `فونكتيونال_بيبيلين_تسلسل_أول` | `functional.pipeline.Sequence.first` | دالة |
| `فونكتيونال_بيبيلين_تسلسل_أي` | `functional.pipeline.Sequence.any` | دالة |
| `فونكتيونال_بيبيلين_تسلسل_إلى_بانداس` | `functional.pipeline.Sequence.to_pandas` | دالة |
| `فونكتيونال_بيبيلين_تسلسل_إلى_جسون` | `functional.pipeline.Sequence.to_json` | دالة |
| `فونكتيونال_بيبيلين_تسلسل_إلى_جسونل` | `functional.pipeline.Sequence.to_jsonl` | دالة |
| `فونكتيونال_بيبيلين_تسلسل_إلى_سقليت_3` | `functional.pipeline.Sequence.to_sqlite3` | دالة |
| `فونكتيونال_بيبيلين_تسلسل_إلى_ضبط` | `functional.pipeline.Sequence.to_set` | دالة |
| `فونكتيونال_بيبيلين_تسلسل_إلى_قائمة` | `functional.pipeline.Sequence.to_list` | دالة |
| `فونكتيونال_بيبيلين_تسلسل_إلى_قاموس` | `functional.pipeline.Sequence.to_dict` | دالة |
| `فونكتيونال_بيبيلين_تسلسل_إلى_كسف` | `functional.pipeline.Sequence.to_csv` | دالة |
| `فونكتيونال_بيبيلين_تسلسل_إلى_ملف` | `functional.pipeline.Sequence.to_file` | دالة |
| `فونكتيونال_بيبيلين_تسلسل_اتحاد` | `functional.pipeline.Sequence.union` | دالة |
| `فونكتيونال_بيبيلين_تسلسل_اجريجات` | `functional.pipeline.Sequence.aggregate` | دالة |
| `فونكتيونال_بيبيلين_تسلسل_اربط` | `functional.pipeline.Sequence.join` | دالة |
| `فونكتيونال_بيبيلين_تسلسل_اضمم` | `functional.pipeline.Sequence.zip` | دالة |
| `فونكتيونال_بيبيلين_تسلسل_اضمم_ويث_فهرس` | `functional.pipeline.Sequence.zip_with_index` | دالة |
| `فونكتيونال_بيبيلين_تسلسل_اطّلع` | `functional.pipeline.Sequence.peek` | دالة |
| `فونكتيونال_بيبيلين_تسلسل_اعكس` | `functional.pipeline.Sequence.reverse` | دالة |
| `فونكتيونال_بيبيلين_تسلسل_اوتير_اربط` | `functional.pipeline.Sequence.outer_join` | دالة |
| `فونكتيونال_بيبيلين_تسلسل_تقاطع` | `functional.pipeline.Sequence.intersection` | دالة |
| `فونكتيونال_بيبيلين_تسلسل_تيلس` | `functional.pipeline.Sequence.tails` | دالة |
| `فونكتيونال_بيبيلين_تسلسل_جد` | `functional.pipeline.Sequence.find` | دالة |
| `فونكتيونال_بيبيلين_تسلسل_جدولة` | `functional.pipeline.Sequence.tabulate` | دالة |
| `فونكتيونال_بيبيلين_تسلسل_جمّع_حسب` | `functional.pipeline.Sequence.group_by` | دالة |
| `فونكتيونال_بيبيلين_تسلسل_جمّع_حسب_مفتاح` | `functional.pipeline.Sequence.group_by_key` | دالة |
| `فونكتيونال_بيبيلين_تسلسل_حجم` | `functional.pipeline.Sequence.size` | دالة |
| `فونكتيونال_بيبيلين_تسلسل_خذ` | `functional.pipeline.Sequence.take` | دالة |
| `فونكتيونال_بيبيلين_تسلسل_خذ_وهيل` | `functional.pipeline.Sequence.take_while` | دالة |
| `فونكتيونال_بيبيلين_تسلسل_ذاكرة_مؤقتة` | `functional.pipeline.Sequence.cache` | دالة |
| `فونكتيونال_بيبيلين_تسلسل_ذيل` | `functional.pipeline.Sequence.tail` | دالة |
| `فونكتيونال_بيبيلين_تسلسل_رأس` | `functional.pipeline.Sequence.head` | دالة |
| `فونكتيونال_بيبيلين_تسلسل_رأس_خيار` | `functional.pipeline.Sequence.head_option` | دالة |
| `فونكتيونال_بيبيلين_تسلسل_راكم` | `functional.pipeline.Sequence.accumulate` | دالة |
| `فونكتيونال_بيبيلين_تسلسل_ريدوك` | `functional.pipeline.Sequence.reduce` | دالة |
| `فونكتيونال_بيبيلين_تسلسل_ريدوك_حسب_مفتاح` | `functional.pipeline.Sequence.reduce_by_key` | دالة |
| `فونكتيونال_بيبيلين_تسلسل_ستارماب` | `functional.pipeline.Sequence.starmap` | دالة |
| `فونكتيونال_بيبيلين_تسلسل_سطّح` | `functional.pipeline.Sequence.flatten` | دالة |
| `فونكتيونال_بيبيلين_تسلسل_سماب` | `functional.pipeline.Sequence.smap` | دالة |
| `فونكتيونال_بيبيلين_تسلسل_سيليكت` | `functional.pipeline.Sequence.select` | دالة |
| `فونكتيونال_بيبيلين_تسلسل_شريحة` | `functional.pipeline.Sequence.slice` | دالة |
| `فونكتيونال_بيبيلين_تسلسل_شو` | `functional.pipeline.Sequence.show` | دالة |
| `فونكتيونال_بيبيلين_تسلسل_صفّي` | `functional.pipeline.Sequence.filter` | دالة |
| `فونكتيونال_بيبيلين_تسلسل_صفّي_نوت` | `functional.pipeline.Sequence.filter_not` | دالة |
| `فونكتيونال_بيبيلين_تسلسل_ضبط` | `functional.pipeline.Sequence.set` | دالة |
| `فونكتيونال_بيبيلين_تسلسل_ضرب` | `functional.pipeline.Sequence.product` | دالة |
| `فونكتيونال_بيبيلين_تسلسل_طبّق` | `functional.pipeline.Sequence.map` | دالة |
| `فونكتيونال_بيبيلين_تسلسل_طول` | `functional.pipeline.Sequence.len` | دالة |
| `فونكتيونال_بيبيلين_تسلسل_عدد` | `functional.pipeline.Sequence.count` | دالة |
| `فونكتيونال_بيبيلين_تسلسل_عدد_حسب_قيمة` | `functional.pipeline.Sequence.count_by_value` | دالة |
| `فونكتيونال_بيبيلين_تسلسل_عدد_حسب_مفتاح` | `functional.pipeline.Sequence.count_by_key` | دالة |
| `فونكتيونال_بيبيلين_تسلسل_فرق` | `functional.pipeline.Sequence.difference` | دالة |
| `فونكتيونال_بيبيلين_تسلسل_فلات_طبّق` | `functional.pipeline.Sequence.flat_map` | دالة |
| `فونكتيونال_بيبيلين_تسلسل_فور_كل` | `functional.pipeline.Sequence.for_all` | دالة |
| `فونكتيونال_بيبيلين_تسلسل_فور_يتش` | `functional.pipeline.Sequence.for_each` | دالة |
| `فونكتيونال_بيبيلين_تسلسل_فولد_يسار` | `functional.pipeline.Sequence.fold_left` | دالة |
| `فونكتيونال_بيبيلين_تسلسل_فولد_يمين` | `functional.pipeline.Sequence.fold_right` | دالة |
| `فونكتيونال_بيبيلين_تسلسل_قائمة` | `functional.pipeline.Sequence.list` | دالة |
| `فونكتيونال_بيبيلين_تسلسل_قاموس` | `functional.pipeline.Sequence.dict` | دالة |
| `فونكتيونال_بيبيلين_تسلسل_قسّم` | `functional.pipeline.Sequence.partition` | دالة |
| `فونكتيونال_بيبيلين_تسلسل_كارتيسيان` | `functional.pipeline.Sequence.cartesian` | دالة |
| `فونكتيونال_بيبيلين_تسلسل_كل` | `functional.pipeline.Sequence.all` | دالة |
| `فونكتيونال_بيبيلين_تسلسل_ماك_نص` | `functional.pipeline.Sequence.make_string` | دالة |
| `فونكتيونال_بيبيلين_تسلسل_متماثل_فرق` | `functional.pipeline.Sequence.symmetric_difference` | دالة |
| `فونكتيونال_بيبيلين_تسلسل_متوسط` | `functional.pipeline.Sequence.average` | دالة |
| `فونكتيونال_بيبيلين_تسلسل_مجموع` | `functional.pipeline.Sequence.sum` | دالة |
| `فونكتيونال_بيبيلين_تسلسل_مجمّع` | `functional.pipeline.Sequence.grouped` | دالة |
| `فونكتيونال_بيبيلين_تسلسل_مرتب` | `functional.pipeline.Sequence.sorted` | دالة |
| `فونكتيونال_بيبيلين_تسلسل_مميز` | `functional.pipeline.Sequence.distinct` | دالة |
| `فونكتيونال_بيبيلين_تسلسل_مميز_حسب` | `functional.pipeline.Sequence.distinct_by` | دالة |
| `فونكتيونال_بيبيلين_تسلسل_منزلق` | `functional.pipeline.Sequence.sliding` | دالة |
| `فونكتيونال_بيبيلين_تسلسل_نون_يمبتي` | `functional.pipeline.Sequence.non_empty` | دالة |
| `فونكتيونال_بيبيلين_تسلسل_وردير_حسب` | `functional.pipeline.Sequence.order_by` | دالة |
| `فونكتيونال_بيبيلين_تسلسل_وهير` | `functional.pipeline.Sequence.where` | دالة |
| `فونكتيونال_بيبيلين_تسلسل_يسار_اربط` | `functional.pipeline.Sequence.left_join` | دالة |
| `فونكتيونال_بيبيلين_تسلسل_يكسيستس` | `functional.pipeline.Sequence.exists` | دالة |
| `فونكتيونال_بيبيلين_تسلسل_يمبتي` | `functional.pipeline.Sequence.empty` | دالة |
| `فونكتيونال_بيبيلين_تسلسل_يمين_اربط` | `functional.pipeline.Sequence.right_join` | دالة |
| `فونكتيونال_بيبيلين_تسلسل_ينوميرات` | `functional.pipeline.Sequence.enumerate` | دالة |
| `فونكتيونال_بيبيلين_تسلسل_ينيت` | `functional.pipeline.Sequence.init` | دالة |
| `فونكتيونال_بيبيلين_تسلسل_ينيتس` | `functional.pipeline.Sequence.inits` | دالة |
| `فونكتيونال_بيبيلين_تسلسل_ينير_اربط` | `functional.pipeline.Sequence.inner_join` | دالة |
| `فونكتيونال_بيبيلين_مدّد` | `functional.pipeline.extend` | دالة |
| `فونكتيونال_ترانسفورماتيونس_أسقط_ت` | `functional.transformations.drop_t` | دالة |
| `فونكتيونال_ترانسفورماتيونس_أسقط_وهيل_ت` | `functional.transformations.drop_while_t` | دالة |
| `فونكتيونال_ترانسفورماتيونس_أسقط_يمين_ت` | `functional.transformations.drop_right_t` | دالة |
| `فونكتيونال_ترانسفورماتيونس_اتحاد_ت` | `functional.transformations.union_t` | دالة |
| `فونكتيونال_ترانسفورماتيونس_اربط_ت` | `functional.transformations.join_t` | دالة |
| `فونكتيونال_ترانسفورماتيونس_اربط_يمبل` | `functional.transformations.join_impl` | دالة |
| `فونكتيونال_ترانسفورماتيونس_اسم` | `functional.transformations.name` | دالة |
| `فونكتيونال_ترانسفورماتيونس_اضمم_ت` | `functional.transformations.zip_t` | دالة |
| `فونكتيونال_ترانسفورماتيونس_اضمم_ويث_فهرس_ت` | `functional.transformations.zip_with_index_t` | دالة |
| `فونكتيونال_ترانسفورماتيونس_اطّلع_ت` | `functional.transformations.peek_t` | دالة |
| `فونكتيونال_ترانسفورماتيونس_اطّلع_يمبل` | `functional.transformations.peek_impl` | دالة |
| `فونكتيونال_ترانسفورماتيونس_ترانسفورماتيون` | `functional.transformations.Transformation` | دالة |
| `فونكتيونال_ترانسفورماتيونس_تقاطع_ت` | `functional.transformations.intersection_t` | دالة |
| `فونكتيونال_ترانسفورماتيونس_تيلس_ت` | `functional.transformations.tails_t` | دالة |
| `فونكتيونال_ترانسفورماتيونس_جمّع_حسب_ت` | `functional.transformations.group_by_t` | دالة |
| `فونكتيونال_ترانسفورماتيونس_جمّع_حسب_مفتاح_ت` | `functional.transformations.group_by_key_t` | دالة |
| `فونكتيونال_ترانسفورماتيونس_جمّع_حسب_مفتاح_يمبل` | `functional.transformations.group_by_key_impl` | دالة |
| `فونكتيونال_ترانسفورماتيونس_جمّع_حسب_يمبل` | `functional.transformations.group_by_impl` | دالة |
| `فونكتيونال_ترانسفورماتيونس_خذ_ت` | `functional.transformations.take_t` | دالة |
| `فونكتيونال_ترانسفورماتيونس_خذ_وهيل_ت` | `functional.transformations.take_while_t` | دالة |
| `فونكتيونال_ترانسفورماتيونس_ذيل_ت` | `functional.transformations.tail_t` | دالة |
| `فونكتيونال_ترانسفورماتيونس_راكم_ت` | `functional.transformations.accumulate_t` | دالة |
| `فونكتيونال_ترانسفورماتيونس_راكم_يمبل` | `functional.transformations.accumulate_impl` | دالة |
| `فونكتيونال_ترانسفورماتيونس_ريدوك_حسب_مفتاح_ت` | `functional.transformations.reduce_by_key_t` | دالة |
| `فونكتيونال_ترانسفورماتيونس_ريدوك_حسب_مفتاح_يمبل` | `functional.transformations.reduce_by_key_impl` | دالة |
| `فونكتيونال_ترانسفورماتيونس_ستارماب_ت` | `functional.transformations.starmap_t` | دالة |
| `فونكتيونال_ترانسفورماتيونس_سطّح_ت` | `functional.transformations.flatten_t` | دالة |
| `فونكتيونال_ترانسفورماتيونس_سيليكت_ت` | `functional.transformations.select_t` | دالة |
| `فونكتيونال_ترانسفورماتيونس_شريحة_ت` | `functional.transformations.slice_t` | دالة |
| `فونكتيونال_ترانسفورماتيونس_صفّي_ت` | `functional.transformations.filter_t` | دالة |
| `فونكتيونال_ترانسفورماتيونس_صفّي_نوت_ت` | `functional.transformations.filter_not_t` | دالة |
| `فونكتيونال_ترانسفورماتيونس_طبّق_ت` | `functional.transformations.map_t` | دالة |
| `فونكتيونال_ترانسفورماتيونس_عدد_حسب_قيمة_ت` | `functional.transformations.count_by_value_t` | دالة |
| `فونكتيونال_ترانسفورماتيونس_عدد_حسب_قيمة_يمبل` | `functional.transformations.count_by_value_impl` | دالة |
| `فونكتيونال_ترانسفورماتيونس_عدد_حسب_مفتاح_ت` | `functional.transformations.count_by_key_t` | دالة |
| `فونكتيونال_ترانسفورماتيونس_عدد_حسب_مفتاح_يمبل` | `functional.transformations.count_by_key_impl` | دالة |
| `فونكتيونال_ترانسفورماتيونس_فرق_ت` | `functional.transformations.difference_t` | دالة |
| `فونكتيونال_ترانسفورماتيونس_فلات_طبّق_ت` | `functional.transformations.flat_map_t` | دالة |
| `فونكتيونال_ترانسفورماتيونس_فلات_طبّق_يمبل` | `functional.transformations.flat_map_impl` | دالة |
| `فونكتيونال_ترانسفورماتيونس_قسّم_ت` | `functional.transformations.partition_t` | دالة |
| `فونكتيونال_ترانسفورماتيونس_قسّم_يمبل` | `functional.transformations.partition_impl` | دالة |
| `فونكتيونال_ترانسفورماتيونس_كارتيسيان_ت` | `functional.transformations.cartesian_t` | دالة |
| `فونكتيونال_ترانسفورماتيونس_متماثل_فرق_ت` | `functional.transformations.symmetric_difference_t` | دالة |
| `فونكتيونال_ترانسفورماتيونس_مجمّع_ت` | `functional.transformations.grouped_t` | دالة |
| `فونكتيونال_ترانسفورماتيونس_مجمّع_يمبل` | `functional.transformations.grouped_impl` | دالة |
| `فونكتيونال_ترانسفورماتيونس_مرتب_ت` | `functional.transformations.sorted_t` | دالة |
| `فونكتيونال_ترانسفورماتيونس_معكوس_ت` | `functional.transformations.reversed_t` | دالة |
| `فونكتيونال_ترانسفورماتيونس_مميز_ت` | `functional.transformations.distinct_t` | دالة |
| `فونكتيونال_ترانسفورماتيونس_مميز_حسب_ت` | `functional.transformations.distinct_by_t` | دالة |
| `فونكتيونال_ترانسفورماتيونس_منزلق_ت` | `functional.transformations.sliding_t` | دالة |
| `فونكتيونال_ترانسفورماتيونس_منزلق_يمبل` | `functional.transformations.sliding_impl` | دالة |
| `فونكتيونال_ترانسفورماتيونس_وردير_حسب_ت` | `functional.transformations.order_by_t` | دالة |
| `فونكتيونال_ترانسفورماتيونس_وهير_ت` | `functional.transformations.where_t` | دالة |
| `فونكتيونال_ترانسفورماتيونس_ينوميرات_ت` | `functional.transformations.enumerate_t` | دالة |
| `فونكتيونال_ترانسفورماتيونس_ينيت_ت` | `functional.transformations.init_t` | دالة |
| `فونكتيونال_ترانسفورماتيونس_ينيتس_ت` | `functional.transformations.inits_t` | دالة |
| `فونكتيونال_ترانسفورماتيونس_ينير_اربط_يمبل` | `functional.transformations.inner_join_impl` | دالة |
| `فونكتيونال_ستريمس_باراليل_تدفق` | `functional.streams.ParallelStream` | دالة |
| `فونكتيونال_ستريمس_تدفق` | `functional.streams.Stream` | دالة |
| `فونكتيونال_ستريمس_تدفق_افتح` | `functional.streams.Stream.open` | دالة |
| `فونكتيونال_ستريمس_تدفق_جسون` | `functional.streams.Stream.json` | دالة |
| `فونكتيونال_ستريمس_تدفق_جسونل` | `functional.streams.Stream.jsonl` | دالة |
| `فونكتيونال_ستريمس_تدفق_سقليت_3` | `functional.streams.Stream.sqlite3` | دالة |
| `فونكتيونال_ستريمس_تدفق_سلسلة` | `functional.streams.Stream.chain` | دالة |
| `فونكتيونال_ستريمس_تدفق_كسف` | `functional.streams.Stream.csv` | دالة |
| `فونكتيونال_ستريمس_تدفق_كسف_قاموس_ريدير` | `functional.streams.Stream.csv_dict_reader` | دالة |
| `فونكتيونال_ستريمس_تدفق_مدى` | `functional.streams.Stream.range` | دالة |
| `فونكتيونال_لينيج_لينيج` | `functional.lineage.Lineage` | دالة |
| `فونكتيونال_لينيج_لينيج_ابلي` | `functional.lineage.Lineage.apply` | دالة |
| `فونكتيونال_لينيج_لينيج_ذاكرة_مؤقتة_سكان` | `functional.lineage.Lineage.cache_scan` | دالة |
| `فونكتيونال_لينيج_لينيج_يفالوات` | `functional.lineage.Lineage.evaluate` | دالة |
| `فونكتيونال_وتيل_افتراضي_قيمة` | `functional.util.default_value` | دالة |
| `فونكتيونال_وتيل_باراليليز` | `functional.util.parallelize` | دالة |
| `فونكتيونال_وتيل_باك` | `functional.util.pack` | دالة |
| `فونكتيونال_وتيل_قسّم_يفيري` | `functional.util.split_every` | دالة |
| `فونكتيونال_وتيل_كسول_باراليليز` | `functional.util.lazy_parallelize` | دالة |
| `فونكتيونال_وتيل_كومبوت_قسّم_حجم` | `functional.util.compute_partition_size` | دالة |
| `فونكتيونال_وتيل_كومبوس` | `functional.util.compose` | دالة |
| `فونكتيونال_وتيل_هل_بريميتيف` | `functional.util.is_primitive` | دالة |
| `فونكتيونال_وتيل_هل_تابولاتابل` | `functional.util.is_tabulatable` | دالة |
| `فونكتيونال_وتيل_هل_ناميدتوبل` | `functional.util.is_namedtuple` | دالة |
| `فونكتيونال_وتيل_هل_يتيرابل` | `functional.util.is_iterable` | دالة |
| `فونكتيونال_وتيل_ونباك` | `functional.util.unpack` | دالة |
| `فونكتيونال_وتيل_يدينتيتي` | `functional.util.identity` | دالة |
| `فونكتيونال_يكسيكوتيون_باراليل_يكسيكوتيون_ينجين` | `functional.execution.ParallelExecutionEngine` | دالة |
| `فونكتيونال_يكسيكوتيون_باراليل_يكسيكوتيون_ينجين_يفالوات` | `functional.execution.ParallelExecutionEngine.evaluate` | دالة |
| `فونكتيونال_يكسيكوتيون_يكسيكوتيون_ستراتيجيس` | `functional.execution.ExecutionStrategies` | دالة |
| `فونكتيونال_يكسيكوتيون_يكسيكوتيون_ينجين` | `functional.execution.ExecutionEngine` | دالة |
| `فونكتيونال_يكسيكوتيون_يكسيكوتيون_ينجين_يفالوات` | `functional.execution.ExecutionEngine.evaluate` | دالة |
| `فونكتيونال_يو_BZ_2_ملف` | `functional.io.BZ2File` | دالة |
| `فونكتيونال_يو_BZ_2_ملف_اقرأ` | `functional.io.BZ2File.read` | دالة |
| `فونكتيونال_يو_GZ_ملف` | `functional.io.GZFile` | دالة |
| `فونكتيونال_يو_GZ_ملف_اقرأ` | `functional.io.GZFile.read` | دالة |
| `فونكتيونال_يو_XZ_ملف` | `functional.io.XZFile` | دالة |
| `فونكتيونال_يو_XZ_ملف_اقرأ` | `functional.io.XZFile.read` | دالة |
| `فونكتيونال_يو_جلب_اقرأ_فونكتيون` | `functional.io.get_read_function` | دالة |
| `فونكتيونال_يو_ريوسابل_ملف` | `functional.io.ReusableFile` | دالة |
| `فونكتيونال_يو_ريوسابل_ملف_اقرأ` | `functional.io.ReusableFile.read` | دالة |
| `فونكتيونال_يو_كومبريسيد_ملف` | `functional.io.CompressedFile` | دالة |
| `فونكتيونال_يو_كومبريسيد_ملف_هل_كومبريسيد` | `functional.io.CompressedFile.is_compressed` | دالة |
| `فونكتيونال_يو_ونيفيرسال_اكتب_افتح` | `functional.io.universal_write_open` | دالة |
| `فونكتيونال_بيبيلين_WRITE_MODE` | `functional.pipeline.WRITE_MODE` | ثابت |
| `فونكتيونال_وتيل_CPU_COUNT` | `functional.util.CPU_COUNT` | ثابت |
| `فونكتيونال_وتيل_بروتوكول` | `functional.util.PROTOCOL` | ثابت |
| `فونكتيونال_يكسيكوتيون_يكسيكوتيون_ستراتيجيس_PRE_كومبوت` | `functional.execution.ExecutionStrategies.PRE_COMPUTE` | ثابت |
| `فونكتيونال_يكسيكوتيون_يكسيكوتيون_ستراتيجيس_باراليل` | `functional.execution.ExecutionStrategies.PARALLEL` | ثابت |
| `فونكتيونال_يو_N_كومبريسيون_CHECK_BYTES` | `functional.io.N_COMPRESSION_CHECK_BYTES` | ثابت |
| `فونكتيونال_يو_WRITE_MODE` | `functional.io.WRITE_MODE` | ثابت |
