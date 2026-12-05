"""مولّد تلقائياً — مكتبة pyfunctional لـ APL.

مكتبة functional للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية functional، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYFUNCTIONAL_FUNCS = {
    "فونكتيونال_بيبيلين_تسلسل": "functional.pipeline.Sequence",
    "فونكتيونال_بيبيلين_تسلسل_آخر": "functional.pipeline.Sequence.last",
    "فونكتيونال_بيبيلين_تسلسل_آخر_خيار": "functional.pipeline.Sequence.last_option",
    "فونكتيونال_بيبيلين_تسلسل_أدنى": "functional.pipeline.Sequence.min",
    "فونكتيونال_بيبيلين_تسلسل_أدنى_حسب": "functional.pipeline.Sequence.min_by",
    "فونكتيونال_بيبيلين_تسلسل_أسقط": "functional.pipeline.Sequence.drop",
    "فونكتيونال_بيبيلين_تسلسل_أسقط_وهيل": "functional.pipeline.Sequence.drop_while",
    "فونكتيونال_بيبيلين_تسلسل_أسقط_يمين": "functional.pipeline.Sequence.drop_right",
    "فونكتيونال_بيبيلين_تسلسل_أقصى": "functional.pipeline.Sequence.max",
    "فونكتيونال_بيبيلين_تسلسل_أقصى_حسب": "functional.pipeline.Sequence.max_by",
    "فونكتيونال_بيبيلين_تسلسل_أول": "functional.pipeline.Sequence.first",
    "فونكتيونال_بيبيلين_تسلسل_أي": "functional.pipeline.Sequence.any",
    "فونكتيونال_بيبيلين_تسلسل_إلى_بانداس": "functional.pipeline.Sequence.to_pandas",
    "فونكتيونال_بيبيلين_تسلسل_إلى_جسون": "functional.pipeline.Sequence.to_json",
    "فونكتيونال_بيبيلين_تسلسل_إلى_جسونل": "functional.pipeline.Sequence.to_jsonl",
    "فونكتيونال_بيبيلين_تسلسل_إلى_سقليت_3": "functional.pipeline.Sequence.to_sqlite3",
    "فونكتيونال_بيبيلين_تسلسل_إلى_ضبط": "functional.pipeline.Sequence.to_set",
    "فونكتيونال_بيبيلين_تسلسل_إلى_قائمة": "functional.pipeline.Sequence.to_list",
    "فونكتيونال_بيبيلين_تسلسل_إلى_قاموس": "functional.pipeline.Sequence.to_dict",
    "فونكتيونال_بيبيلين_تسلسل_إلى_كسف": "functional.pipeline.Sequence.to_csv",
    "فونكتيونال_بيبيلين_تسلسل_إلى_ملف": "functional.pipeline.Sequence.to_file",
    "فونكتيونال_بيبيلين_تسلسل_اتحاد": "functional.pipeline.Sequence.union",
    "فونكتيونال_بيبيلين_تسلسل_اجريجات": "functional.pipeline.Sequence.aggregate",
    "فونكتيونال_بيبيلين_تسلسل_اربط": "functional.pipeline.Sequence.join",
    "فونكتيونال_بيبيلين_تسلسل_اضمم": "functional.pipeline.Sequence.zip",
    "فونكتيونال_بيبيلين_تسلسل_اضمم_ويث_فهرس": "functional.pipeline.Sequence.zip_with_index",
    "فونكتيونال_بيبيلين_تسلسل_اطّلع": "functional.pipeline.Sequence.peek",
    "فونكتيونال_بيبيلين_تسلسل_اعكس": "functional.pipeline.Sequence.reverse",
    "فونكتيونال_بيبيلين_تسلسل_اوتير_اربط": "functional.pipeline.Sequence.outer_join",
    "فونكتيونال_بيبيلين_تسلسل_تقاطع": "functional.pipeline.Sequence.intersection",
    "فونكتيونال_بيبيلين_تسلسل_تيلس": "functional.pipeline.Sequence.tails",
    "فونكتيونال_بيبيلين_تسلسل_جد": "functional.pipeline.Sequence.find",
    "فونكتيونال_بيبيلين_تسلسل_جدولة": "functional.pipeline.Sequence.tabulate",
    "فونكتيونال_بيبيلين_تسلسل_جمّع_حسب": "functional.pipeline.Sequence.group_by",
    "فونكتيونال_بيبيلين_تسلسل_جمّع_حسب_مفتاح": "functional.pipeline.Sequence.group_by_key",
    "فونكتيونال_بيبيلين_تسلسل_حجم": "functional.pipeline.Sequence.size",
    "فونكتيونال_بيبيلين_تسلسل_خذ": "functional.pipeline.Sequence.take",
    "فونكتيونال_بيبيلين_تسلسل_خذ_وهيل": "functional.pipeline.Sequence.take_while",
    "فونكتيونال_بيبيلين_تسلسل_ذاكرة_مؤقتة": "functional.pipeline.Sequence.cache",
    "فونكتيونال_بيبيلين_تسلسل_ذيل": "functional.pipeline.Sequence.tail",
    "فونكتيونال_بيبيلين_تسلسل_رأس": "functional.pipeline.Sequence.head",
    "فونكتيونال_بيبيلين_تسلسل_رأس_خيار": "functional.pipeline.Sequence.head_option",
    "فونكتيونال_بيبيلين_تسلسل_راكم": "functional.pipeline.Sequence.accumulate",
    "فونكتيونال_بيبيلين_تسلسل_ريدوك": "functional.pipeline.Sequence.reduce",
    "فونكتيونال_بيبيلين_تسلسل_ريدوك_حسب_مفتاح": "functional.pipeline.Sequence.reduce_by_key",
    "فونكتيونال_بيبيلين_تسلسل_ستارماب": "functional.pipeline.Sequence.starmap",
    "فونكتيونال_بيبيلين_تسلسل_سطّح": "functional.pipeline.Sequence.flatten",
    "فونكتيونال_بيبيلين_تسلسل_سماب": "functional.pipeline.Sequence.smap",
    "فونكتيونال_بيبيلين_تسلسل_سيليكت": "functional.pipeline.Sequence.select",
    "فونكتيونال_بيبيلين_تسلسل_شريحة": "functional.pipeline.Sequence.slice",
    "فونكتيونال_بيبيلين_تسلسل_شو": "functional.pipeline.Sequence.show",
    "فونكتيونال_بيبيلين_تسلسل_صفّي": "functional.pipeline.Sequence.filter",
    "فونكتيونال_بيبيلين_تسلسل_صفّي_نوت": "functional.pipeline.Sequence.filter_not",
    "فونكتيونال_بيبيلين_تسلسل_ضبط": "functional.pipeline.Sequence.set",
    "فونكتيونال_بيبيلين_تسلسل_ضرب": "functional.pipeline.Sequence.product",
    "فونكتيونال_بيبيلين_تسلسل_طبّق": "functional.pipeline.Sequence.map",
    "فونكتيونال_بيبيلين_تسلسل_طول": "functional.pipeline.Sequence.len",
    "فونكتيونال_بيبيلين_تسلسل_عدد": "functional.pipeline.Sequence.count",
    "فونكتيونال_بيبيلين_تسلسل_عدد_حسب_قيمة": "functional.pipeline.Sequence.count_by_value",
    "فونكتيونال_بيبيلين_تسلسل_عدد_حسب_مفتاح": "functional.pipeline.Sequence.count_by_key",
    "فونكتيونال_بيبيلين_تسلسل_فرق": "functional.pipeline.Sequence.difference",
    "فونكتيونال_بيبيلين_تسلسل_فلات_طبّق": "functional.pipeline.Sequence.flat_map",
    "فونكتيونال_بيبيلين_تسلسل_فور_كل": "functional.pipeline.Sequence.for_all",
    "فونكتيونال_بيبيلين_تسلسل_فور_يتش": "functional.pipeline.Sequence.for_each",
    "فونكتيونال_بيبيلين_تسلسل_فولد_يسار": "functional.pipeline.Sequence.fold_left",
    "فونكتيونال_بيبيلين_تسلسل_فولد_يمين": "functional.pipeline.Sequence.fold_right",
    "فونكتيونال_بيبيلين_تسلسل_قائمة": "functional.pipeline.Sequence.list",
    "فونكتيونال_بيبيلين_تسلسل_قاموس": "functional.pipeline.Sequence.dict",
    "فونكتيونال_بيبيلين_تسلسل_قسّم": "functional.pipeline.Sequence.partition",
    "فونكتيونال_بيبيلين_تسلسل_كارتيسيان": "functional.pipeline.Sequence.cartesian",
    "فونكتيونال_بيبيلين_تسلسل_كل": "functional.pipeline.Sequence.all",
    "فونكتيونال_بيبيلين_تسلسل_ماك_نص": "functional.pipeline.Sequence.make_string",
    "فونكتيونال_بيبيلين_تسلسل_متماثل_فرق": "functional.pipeline.Sequence.symmetric_difference",
    "فونكتيونال_بيبيلين_تسلسل_متوسط": "functional.pipeline.Sequence.average",
    "فونكتيونال_بيبيلين_تسلسل_مجموع": "functional.pipeline.Sequence.sum",
    "فونكتيونال_بيبيلين_تسلسل_مجمّع": "functional.pipeline.Sequence.grouped",
    "فونكتيونال_بيبيلين_تسلسل_مرتب": "functional.pipeline.Sequence.sorted",
    "فونكتيونال_بيبيلين_تسلسل_مميز": "functional.pipeline.Sequence.distinct",
    "فونكتيونال_بيبيلين_تسلسل_مميز_حسب": "functional.pipeline.Sequence.distinct_by",
    "فونكتيونال_بيبيلين_تسلسل_منزلق": "functional.pipeline.Sequence.sliding",
    "فونكتيونال_بيبيلين_تسلسل_نون_يمبتي": "functional.pipeline.Sequence.non_empty",
    "فونكتيونال_بيبيلين_تسلسل_وردير_حسب": "functional.pipeline.Sequence.order_by",
    "فونكتيونال_بيبيلين_تسلسل_وهير": "functional.pipeline.Sequence.where",
    "فونكتيونال_بيبيلين_تسلسل_يسار_اربط": "functional.pipeline.Sequence.left_join",
    "فونكتيونال_بيبيلين_تسلسل_يكسيستس": "functional.pipeline.Sequence.exists",
    "فونكتيونال_بيبيلين_تسلسل_يمبتي": "functional.pipeline.Sequence.empty",
    "فونكتيونال_بيبيلين_تسلسل_يمين_اربط": "functional.pipeline.Sequence.right_join",
    "فونكتيونال_بيبيلين_تسلسل_ينوميرات": "functional.pipeline.Sequence.enumerate",
    "فونكتيونال_بيبيلين_تسلسل_ينيت": "functional.pipeline.Sequence.init",
    "فونكتيونال_بيبيلين_تسلسل_ينيتس": "functional.pipeline.Sequence.inits",
    "فونكتيونال_بيبيلين_تسلسل_ينير_اربط": "functional.pipeline.Sequence.inner_join",
    "فونكتيونال_بيبيلين_مدّد": "functional.pipeline.extend",
    "فونكتيونال_ترانسفورماتيونس_أسقط_ت": "functional.transformations.drop_t",
    "فونكتيونال_ترانسفورماتيونس_أسقط_وهيل_ت": "functional.transformations.drop_while_t",
    "فونكتيونال_ترانسفورماتيونس_أسقط_يمين_ت": "functional.transformations.drop_right_t",
    "فونكتيونال_ترانسفورماتيونس_اتحاد_ت": "functional.transformations.union_t",
    "فونكتيونال_ترانسفورماتيونس_اربط_ت": "functional.transformations.join_t",
    "فونكتيونال_ترانسفورماتيونس_اربط_يمبل": "functional.transformations.join_impl",
    "فونكتيونال_ترانسفورماتيونس_اسم": "functional.transformations.name",
    "فونكتيونال_ترانسفورماتيونس_اضمم_ت": "functional.transformations.zip_t",
    "فونكتيونال_ترانسفورماتيونس_اضمم_ويث_فهرس_ت": "functional.transformations.zip_with_index_t",
    "فونكتيونال_ترانسفورماتيونس_اطّلع_ت": "functional.transformations.peek_t",
    "فونكتيونال_ترانسفورماتيونس_اطّلع_يمبل": "functional.transformations.peek_impl",
    "فونكتيونال_ترانسفورماتيونس_ترانسفورماتيون": "functional.transformations.Transformation",
    "فونكتيونال_ترانسفورماتيونس_تقاطع_ت": "functional.transformations.intersection_t",
    "فونكتيونال_ترانسفورماتيونس_تيلس_ت": "functional.transformations.tails_t",
    "فونكتيونال_ترانسفورماتيونس_جمّع_حسب_ت": "functional.transformations.group_by_t",
    "فونكتيونال_ترانسفورماتيونس_جمّع_حسب_مفتاح_ت": "functional.transformations.group_by_key_t",
    "فونكتيونال_ترانسفورماتيونس_جمّع_حسب_مفتاح_يمبل": "functional.transformations.group_by_key_impl",
    "فونكتيونال_ترانسفورماتيونس_جمّع_حسب_يمبل": "functional.transformations.group_by_impl",
    "فونكتيونال_ترانسفورماتيونس_خذ_ت": "functional.transformations.take_t",
    "فونكتيونال_ترانسفورماتيونس_خذ_وهيل_ت": "functional.transformations.take_while_t",
    "فونكتيونال_ترانسفورماتيونس_ذيل_ت": "functional.transformations.tail_t",
    "فونكتيونال_ترانسفورماتيونس_راكم_ت": "functional.transformations.accumulate_t",
    "فونكتيونال_ترانسفورماتيونس_راكم_يمبل": "functional.transformations.accumulate_impl",
    "فونكتيونال_ترانسفورماتيونس_ريدوك_حسب_مفتاح_ت": "functional.transformations.reduce_by_key_t",
    "فونكتيونال_ترانسفورماتيونس_ريدوك_حسب_مفتاح_يمبل": "functional.transformations.reduce_by_key_impl",
    "فونكتيونال_ترانسفورماتيونس_ستارماب_ت": "functional.transformations.starmap_t",
    "فونكتيونال_ترانسفورماتيونس_سطّح_ت": "functional.transformations.flatten_t",
    "فونكتيونال_ترانسفورماتيونس_سيليكت_ت": "functional.transformations.select_t",
    "فونكتيونال_ترانسفورماتيونس_شريحة_ت": "functional.transformations.slice_t",
    "فونكتيونال_ترانسفورماتيونس_صفّي_ت": "functional.transformations.filter_t",
    "فونكتيونال_ترانسفورماتيونس_صفّي_نوت_ت": "functional.transformations.filter_not_t",
    "فونكتيونال_ترانسفورماتيونس_طبّق_ت": "functional.transformations.map_t",
    "فونكتيونال_ترانسفورماتيونس_عدد_حسب_قيمة_ت": "functional.transformations.count_by_value_t",
    "فونكتيونال_ترانسفورماتيونس_عدد_حسب_قيمة_يمبل": "functional.transformations.count_by_value_impl",
    "فونكتيونال_ترانسفورماتيونس_عدد_حسب_مفتاح_ت": "functional.transformations.count_by_key_t",
    "فونكتيونال_ترانسفورماتيونس_عدد_حسب_مفتاح_يمبل": "functional.transformations.count_by_key_impl",
    "فونكتيونال_ترانسفورماتيونس_فرق_ت": "functional.transformations.difference_t",
    "فونكتيونال_ترانسفورماتيونس_فلات_طبّق_ت": "functional.transformations.flat_map_t",
    "فونكتيونال_ترانسفورماتيونس_فلات_طبّق_يمبل": "functional.transformations.flat_map_impl",
    "فونكتيونال_ترانسفورماتيونس_قسّم_ت": "functional.transformations.partition_t",
    "فونكتيونال_ترانسفورماتيونس_قسّم_يمبل": "functional.transformations.partition_impl",
    "فونكتيونال_ترانسفورماتيونس_كارتيسيان_ت": "functional.transformations.cartesian_t",
    "فونكتيونال_ترانسفورماتيونس_متماثل_فرق_ت": "functional.transformations.symmetric_difference_t",
    "فونكتيونال_ترانسفورماتيونس_مجمّع_ت": "functional.transformations.grouped_t",
    "فونكتيونال_ترانسفورماتيونس_مجمّع_يمبل": "functional.transformations.grouped_impl",
    "فونكتيونال_ترانسفورماتيونس_مرتب_ت": "functional.transformations.sorted_t",
    "فونكتيونال_ترانسفورماتيونس_معكوس_ت": "functional.transformations.reversed_t",
    "فونكتيونال_ترانسفورماتيونس_مميز_ت": "functional.transformations.distinct_t",
    "فونكتيونال_ترانسفورماتيونس_مميز_حسب_ت": "functional.transformations.distinct_by_t",
    "فونكتيونال_ترانسفورماتيونس_منزلق_ت": "functional.transformations.sliding_t",
    "فونكتيونال_ترانسفورماتيونس_منزلق_يمبل": "functional.transformations.sliding_impl",
    "فونكتيونال_ترانسفورماتيونس_وردير_حسب_ت": "functional.transformations.order_by_t",
    "فونكتيونال_ترانسفورماتيونس_وهير_ت": "functional.transformations.where_t",
    "فونكتيونال_ترانسفورماتيونس_ينوميرات_ت": "functional.transformations.enumerate_t",
    "فونكتيونال_ترانسفورماتيونس_ينيت_ت": "functional.transformations.init_t",
    "فونكتيونال_ترانسفورماتيونس_ينيتس_ت": "functional.transformations.inits_t",
    "فونكتيونال_ترانسفورماتيونس_ينير_اربط_يمبل": "functional.transformations.inner_join_impl",
    "فونكتيونال_ستريمس_باراليل_تدفق": "functional.streams.ParallelStream",
    "فونكتيونال_ستريمس_تدفق": "functional.streams.Stream",
    "فونكتيونال_ستريمس_تدفق_افتح": "functional.streams.Stream.open",
    "فونكتيونال_ستريمس_تدفق_جسون": "functional.streams.Stream.json",
    "فونكتيونال_ستريمس_تدفق_جسونل": "functional.streams.Stream.jsonl",
    "فونكتيونال_ستريمس_تدفق_سقليت_3": "functional.streams.Stream.sqlite3",
    "فونكتيونال_ستريمس_تدفق_سلسلة": "functional.streams.Stream.chain",
    "فونكتيونال_ستريمس_تدفق_كسف": "functional.streams.Stream.csv",
    "فونكتيونال_ستريمس_تدفق_كسف_قاموس_ريدير": "functional.streams.Stream.csv_dict_reader",
    "فونكتيونال_ستريمس_تدفق_مدى": "functional.streams.Stream.range",
    "فونكتيونال_لينيج_لينيج": "functional.lineage.Lineage",
    "فونكتيونال_لينيج_لينيج_ابلي": "functional.lineage.Lineage.apply",
    "فونكتيونال_لينيج_لينيج_ذاكرة_مؤقتة_سكان": "functional.lineage.Lineage.cache_scan",
    "فونكتيونال_لينيج_لينيج_يفالوات": "functional.lineage.Lineage.evaluate",
    "فونكتيونال_وتيل_افتراضي_قيمة": "functional.util.default_value",
    "فونكتيونال_وتيل_باراليليز": "functional.util.parallelize",
    "فونكتيونال_وتيل_باك": "functional.util.pack",
    "فونكتيونال_وتيل_قسّم_يفيري": "functional.util.split_every",
    "فونكتيونال_وتيل_كسول_باراليليز": "functional.util.lazy_parallelize",
    "فونكتيونال_وتيل_كومبوت_قسّم_حجم": "functional.util.compute_partition_size",
    "فونكتيونال_وتيل_كومبوس": "functional.util.compose",
    "فونكتيونال_وتيل_هل_بريميتيف": "functional.util.is_primitive",
    "فونكتيونال_وتيل_هل_تابولاتابل": "functional.util.is_tabulatable",
    "فونكتيونال_وتيل_هل_ناميدتوبل": "functional.util.is_namedtuple",
    "فونكتيونال_وتيل_هل_يتيرابل": "functional.util.is_iterable",
    "فونكتيونال_وتيل_ونباك": "functional.util.unpack",
    "فونكتيونال_وتيل_يدينتيتي": "functional.util.identity",
    "فونكتيونال_يكسيكوتيون_باراليل_يكسيكوتيون_ينجين": "functional.execution.ParallelExecutionEngine",
    "فونكتيونال_يكسيكوتيون_باراليل_يكسيكوتيون_ينجين_يفالوات": "functional.execution.ParallelExecutionEngine.evaluate",
    "فونكتيونال_يكسيكوتيون_يكسيكوتيون_ستراتيجيس": "functional.execution.ExecutionStrategies",
    "فونكتيونال_يكسيكوتيون_يكسيكوتيون_ينجين": "functional.execution.ExecutionEngine",
    "فونكتيونال_يكسيكوتيون_يكسيكوتيون_ينجين_يفالوات": "functional.execution.ExecutionEngine.evaluate",
    "فونكتيونال_يو_BZ_2_ملف": "functional.io.BZ2File",
    "فونكتيونال_يو_BZ_2_ملف_اقرأ": "functional.io.BZ2File.read",
    "فونكتيونال_يو_GZ_ملف": "functional.io.GZFile",
    "فونكتيونال_يو_GZ_ملف_اقرأ": "functional.io.GZFile.read",
    "فونكتيونال_يو_XZ_ملف": "functional.io.XZFile",
    "فونكتيونال_يو_XZ_ملف_اقرأ": "functional.io.XZFile.read",
    "فونكتيونال_يو_جلب_اقرأ_فونكتيون": "functional.io.get_read_function",
    "فونكتيونال_يو_ريوسابل_ملف": "functional.io.ReusableFile",
    "فونكتيونال_يو_ريوسابل_ملف_اقرأ": "functional.io.ReusableFile.read",
    "فونكتيونال_يو_كومبريسيد_ملف": "functional.io.CompressedFile",
    "فونكتيونال_يو_كومبريسيد_ملف_هل_كومبريسيد": "functional.io.CompressedFile.is_compressed",
    "فونكتيونال_يو_ونيفيرسال_اكتب_افتح": "functional.io.universal_write_open",
}

PYFUNCTIONAL_CONSTS = {
    "فونكتيونال_بيبيلين_WRITE_MODE": "functional.pipeline.WRITE_MODE",
    "فونكتيونال_وتيل_CPU_COUNT": "functional.util.CPU_COUNT",
    "فونكتيونال_وتيل_بروتوكول": "functional.util.PROTOCOL",
    "فونكتيونال_يكسيكوتيون_يكسيكوتيون_ستراتيجيس_PRE_كومبوت": "functional.execution.ExecutionStrategies.PRE_COMPUTE",
    "فونكتيونال_يكسيكوتيون_يكسيكوتيون_ستراتيجيس_باراليل": "functional.execution.ExecutionStrategies.PARALLEL",
    "فونكتيونال_يو_N_كومبريسيون_CHECK_BYTES": "functional.io.N_COMPRESSION_CHECK_BYTES",
    "فونكتيونال_يو_WRITE_MODE": "functional.io.WRITE_MODE",
}

IMPORT_MODULES = ['functional', 'functional.execution', 'functional.io', 'functional.lineage', 'functional.pipeline', 'functional.streams', 'functional.transformations', 'functional.util']
IMPORT_CHECK = r"(?<![\w.])(?:functional)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYFUNCTIONAL_HELP = [
    "# pyfunctional - مكتبة functional للغة APL",
]

_PYFUNCTIONAL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyfunctional_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYFUNCTIONAL_CONSTS:
        return PYFUNCTIONAL_CONSTS[word]
    if word in PYFUNCTIONAL_FUNCS:
        return PYFUNCTIONAL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYFUNCTIONAL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYFUNCTIONAL_TOKEN.sub(_pyfunctional_replace, text)
