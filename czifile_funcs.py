"""مولّد تلقائياً — مكتبة czifile لـ APL.

مكتبة czifile للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية czifile، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CZIFILE_FUNCS = {
    "كزيفيل_اتاتشمينت_ديريكتوري_سيجمينت": "czifile.AttachmentDirectorySegment",
    "كزيفيل_اتاتشمينت_ديريكتوري_سيجمينت_ملف_بوسيتيونس": "czifile.AttachmentDirectorySegment.file_positions",
    "كزيفيل_اتاتشمينت_سيجمينت": "czifile.AttachmentSegment",
    "كزيفيل_اتاتشمينت_سيجمينت_بيانات": "czifile.AttachmentSegment.data",
    "كزيفيل_اتاتشمينت_سيجمينت_ساف": "czifile.AttachmentSegment.save",
    "كزيفيل_اتاتشمينت_ينتري_A_1": "czifile.AttachmentEntryA1",
    "كزيفيل_اتاتشمينت_ينتري_A_1_اقرأ_ملف_بوسيتيون": "czifile.AttachmentEntryA1.read_file_position",
    "كزيفيل_اتاتشمينت_ينتري_A_1_بيانات_سيجمينت": "czifile.AttachmentEntryA1.data_segment",
    "كزيفيل_ديريكتوري_ينتري_DV": "czifile.DirectoryEntryDV",
    "كزيفيل_ديريكتوري_ينتري_DV_اقرأ_ملف_بوسيتيون": "czifile.DirectoryEntryDV.read_file_position",
    "كزيفيل_ديريكتوري_ينتري_DV_اكسيس": "czifile.DirectoryEntryDV.axes",
    "كزيفيل_ديريكتوري_ينتري_DV_بدء": "czifile.DirectoryEntryDV.start",
    "كزيفيل_ديريكتوري_ينتري_DV_بيانات_سيجمينت": "czifile.DirectoryEntryDV.data_segment",
    "كزيفيل_ديريكتوري_ينتري_DV_بيكسيل_نوع": "czifile.DirectoryEntryDV.pixel_type",
    "كزيفيل_ديريكتوري_ينتري_DV_ستوراج_حجم": "czifile.DirectoryEntryDV.storage_size",
    "كزيفيل_ديريكتوري_ينتري_DV_ستوريد_شاب": "czifile.DirectoryEntryDV.stored_shape",
    "كزيفيل_ديريكتوري_ينتري_DV_شاب": "czifile.DirectoryEntryDV.shape",
    "كزيفيل_ديريكتوري_ينتري_DV_موسيك_فهرس": "czifile.DirectoryEntryDV.mosaic_index",
    "كزيفيل_ديليتيد_سيجمينت": "czifile.DeletedSegment",
    "كزيفيل_ديمينسيون_ينتري_DV_1": "czifile.DimensionEntryDV1",
    "كزيفيل_سوب_بلوك_ديريكتوري_سيجمينت": "czifile.SubBlockDirectorySegment",
    "كزيفيل_سوب_بلوك_ديريكتوري_سيجمينت_ملف_بوسيتيونس": "czifile.SubBlockDirectorySegment.file_positions",
    "كزيفيل_سوب_بلوك_سيجمينت": "czifile.SubBlockSegment",
    "كزيفيل_سوب_بلوك_سيجمينت_اتاتشمينتس": "czifile.SubBlockSegment.attachments",
    "كزيفيل_سوب_بلوك_سيجمينت_بيانات": "czifile.SubBlockSegment.data",
    "كزيفيل_سوب_بلوك_سيجمينت_ميتاداتا": "czifile.SubBlockSegment.metadata",
    "كزيفيل_سيجمينت": "czifile.Segment",
    "كزيفيل_سيجمينت_بيانات": "czifile.Segment.data",
    "كزيفيل_سيجمينت_نوت_فاوند_خطأ": "czifile.SegmentNotFoundError",
    "كزيفيل_كزي_2_تيف_مين": "czifile.czi2tif.main",
    "كزيفيل_كزي_ملف": "czifile.CziFile",
    "كزيفيل_كزي_ملف_أغلق": "czifile.CziFile.close",
    "كزيفيل_كزي_ملف_اتاتشمينت_ديريكتوري": "czifile.CziFile.attachment_directory",
    "كزيفيل_كزي_ملف_اتاتشمينتس": "czifile.CziFile.attachments",
    "كزيفيل_كزي_ملف_اساري": "czifile.CziFile.asarray",
    "كزيفيل_كزي_ملف_اكسيس": "czifile.CziFile.axes",
    "كزيفيل_كزي_ملف_بدء": "czifile.CziFile.start",
    "كزيفيل_كزي_ملف_دتيب": "czifile.CziFile.dtype",
    "كزيفيل_كزي_ملف_ساف_اتاتشمينتس": "czifile.CziFile.save_attachments",
    "كزيفيل_كزي_ملف_سوبلوك_ديريكتوري": "czifile.CziFile.subblock_directory",
    "كزيفيل_كزي_ملف_سوبلوكس": "czifile.CziFile.subblocks",
    "كزيفيل_كزي_ملف_سيجمينتس": "czifile.CziFile.segments",
    "كزيفيل_كزي_ملف_شاب": "czifile.CziFile.shape",
    "كزيفيل_كزي_ملف_فيلتيريد_سوبلوك_ديريكتوري": "czifile.CziFile.filtered_subblock_directory",
    "كزيفيل_كزي_ملف_ميتاداتا": "czifile.CziFile.metadata",
    "كزيفيل_كزيفيل_اقرأ_فوكوس_بوسيتيونس": "czifile.czifile.read_focus_positions",
    "كزيفيل_كزيفيل_اقرأ_كسمل": "czifile.czifile.read_xml",
    "كزيفيل_كزيفيل_اقرأ_لوكوب_تابل": "czifile.czifile.read_lookup_table",
    "كزيفيل_كزيفيل_اقرأ_وقت_ستامبس": "czifile.czifile.read_time_stamps",
    "كزيفيل_كزيفيل_اقرأ_يفينت_قائمة": "czifile.czifile.read_event_list",
    "كزيفيل_كزيفيل_بايتات_2_نص": "czifile.czifile.bytes2str",
    "كزيفيل_كزيفيل_بيتيستر": "czifile.czifile.bytestr",
    "كزيفيل_كزيفيل_ستريبنول": "czifile.czifile.stripnull",
    "كزيفيل_كزيفيل_سكويز_اكسيس": "czifile.czifile.squeeze_axes",
    "كزيفيل_كزيفيل_طابق_فيلينام": "czifile.czifile.match_filename",
    "كزيفيل_كزيفيل_لازياتر": "czifile.czifile.lazyattr",
    "كزيفيل_كزيفيل_مين": "czifile.czifile.main",
    "كزيفيل_كزيفيل_نص_2_بايتات": "czifile.czifile.str2bytes",
    "كزيفيل_كزيفيل_ونيكود": "czifile.czifile.unicode",
    "كزيفيل_ملف_هيدير_سيجمينت": "czifile.FileHeaderSegment",
    "كزيفيل_ميتاداتا_سيجمينت": "czifile.MetadataSegment",
    "كزيفيل_ميتاداتا_سيجمينت_بيانات": "czifile.MetadataSegment.data",
    "كزيفيل_ونكنون_سيجمينت": "czifile.UnknownSegment",
    "كزيفيل_يفينت_قائمة_ينتري": "czifile.EventListEntry",
    "كزيفيل_يمريد": "czifile.imread",
}

CZIFILE_CONSTS = {
    "كزيفيل_اتاتشمينت_ديريكتوري_سيجمينت_SID": "czifile.AttachmentDirectorySegment.SID",
    "كزيفيل_اتاتشمينت_سيجمينت_SID": "czifile.AttachmentSegment.SID",
    "كزيفيل_ديليتيد_سيجمينت_SID": "czifile.DeletedSegment.SID",
    "كزيفيل_سوب_بلوك_ديريكتوري_سيجمينت_SID": "czifile.SubBlockDirectorySegment.SID",
    "كزيفيل_سوب_بلوك_سيجمينت_SID": "czifile.SubBlockSegment.SID",
    "كزيفيل_ملف_هيدير_سيجمينت_SID": "czifile.FileHeaderSegment.SID",
    "كزيفيل_ميتاداتا_سيجمينت_SID": "czifile.MetadataSegment.SID",
}

IMPORT_MODULES = ['czifile', 'czifile.czi2tif', 'czifile.czifile']
IMPORT_CHECK = r"(?<![\w.])(?:czifile)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CZIFILE_HELP = [
    "# czifile - مكتبة czifile للغة APL",
]

_CZIFILE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _czifile_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CZIFILE_CONSTS:
        return CZIFILE_CONSTS[word]
    if word in CZIFILE_FUNCS:
        return CZIFILE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CZIFILE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CZIFILE_TOKEN.sub(_czifile_replace, text)
