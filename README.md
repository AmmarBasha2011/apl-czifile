# مكتبة czifile للغة APL

مكتبة czifile للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `czifile`.

## التثبيت

```
عمار مكتبة تحميل czifile
```

أو من داخل مشروعك:

```apl
استورد czifile
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `czifile`، فلازم تكون متسطبة:

```
pip install czifile
```

## الكلمات اللي بتضيفها

**72 عنصراً عربياً** (الدوال: 65، الثوابت: 7).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كزيفيل_اتاتشمينت_ديريكتوري_سيجمينت` | `czifile.AttachmentDirectorySegment` | دالة |
| `كزيفيل_اتاتشمينت_ديريكتوري_سيجمينت_ملف_بوسيتيونس` | `czifile.AttachmentDirectorySegment.file_positions` | دالة |
| `كزيفيل_اتاتشمينت_سيجمينت` | `czifile.AttachmentSegment` | دالة |
| `كزيفيل_اتاتشمينت_سيجمينت_بيانات` | `czifile.AttachmentSegment.data` | دالة |
| `كزيفيل_اتاتشمينت_سيجمينت_ساف` | `czifile.AttachmentSegment.save` | دالة |
| `كزيفيل_اتاتشمينت_ينتري_A_1` | `czifile.AttachmentEntryA1` | دالة |
| `كزيفيل_اتاتشمينت_ينتري_A_1_اقرأ_ملف_بوسيتيون` | `czifile.AttachmentEntryA1.read_file_position` | دالة |
| `كزيفيل_اتاتشمينت_ينتري_A_1_بيانات_سيجمينت` | `czifile.AttachmentEntryA1.data_segment` | دالة |
| `كزيفيل_ديريكتوري_ينتري_DV` | `czifile.DirectoryEntryDV` | دالة |
| `كزيفيل_ديريكتوري_ينتري_DV_اقرأ_ملف_بوسيتيون` | `czifile.DirectoryEntryDV.read_file_position` | دالة |
| `كزيفيل_ديريكتوري_ينتري_DV_اكسيس` | `czifile.DirectoryEntryDV.axes` | دالة |
| `كزيفيل_ديريكتوري_ينتري_DV_بدء` | `czifile.DirectoryEntryDV.start` | دالة |
| `كزيفيل_ديريكتوري_ينتري_DV_بيانات_سيجمينت` | `czifile.DirectoryEntryDV.data_segment` | دالة |
| `كزيفيل_ديريكتوري_ينتري_DV_بيكسيل_نوع` | `czifile.DirectoryEntryDV.pixel_type` | دالة |
| `كزيفيل_ديريكتوري_ينتري_DV_ستوراج_حجم` | `czifile.DirectoryEntryDV.storage_size` | دالة |
| `كزيفيل_ديريكتوري_ينتري_DV_ستوريد_شاب` | `czifile.DirectoryEntryDV.stored_shape` | دالة |
| `كزيفيل_ديريكتوري_ينتري_DV_شاب` | `czifile.DirectoryEntryDV.shape` | دالة |
| `كزيفيل_ديريكتوري_ينتري_DV_موسيك_فهرس` | `czifile.DirectoryEntryDV.mosaic_index` | دالة |
| `كزيفيل_ديليتيد_سيجمينت` | `czifile.DeletedSegment` | دالة |
| `كزيفيل_ديمينسيون_ينتري_DV_1` | `czifile.DimensionEntryDV1` | دالة |
| `كزيفيل_سوب_بلوك_ديريكتوري_سيجمينت` | `czifile.SubBlockDirectorySegment` | دالة |
| `كزيفيل_سوب_بلوك_ديريكتوري_سيجمينت_ملف_بوسيتيونس` | `czifile.SubBlockDirectorySegment.file_positions` | دالة |
| `كزيفيل_سوب_بلوك_سيجمينت` | `czifile.SubBlockSegment` | دالة |
| `كزيفيل_سوب_بلوك_سيجمينت_اتاتشمينتس` | `czifile.SubBlockSegment.attachments` | دالة |
| `كزيفيل_سوب_بلوك_سيجمينت_بيانات` | `czifile.SubBlockSegment.data` | دالة |
| `كزيفيل_سوب_بلوك_سيجمينت_ميتاداتا` | `czifile.SubBlockSegment.metadata` | دالة |
| `كزيفيل_سيجمينت` | `czifile.Segment` | دالة |
| `كزيفيل_سيجمينت_بيانات` | `czifile.Segment.data` | دالة |
| `كزيفيل_سيجمينت_نوت_فاوند_خطأ` | `czifile.SegmentNotFoundError` | دالة |
| `كزيفيل_كزي_2_تيف_مين` | `czifile.czi2tif.main` | دالة |
| `كزيفيل_كزي_ملف` | `czifile.CziFile` | دالة |
| `كزيفيل_كزي_ملف_أغلق` | `czifile.CziFile.close` | دالة |
| `كزيفيل_كزي_ملف_اتاتشمينت_ديريكتوري` | `czifile.CziFile.attachment_directory` | دالة |
| `كزيفيل_كزي_ملف_اتاتشمينتس` | `czifile.CziFile.attachments` | دالة |
| `كزيفيل_كزي_ملف_اساري` | `czifile.CziFile.asarray` | دالة |
| `كزيفيل_كزي_ملف_اكسيس` | `czifile.CziFile.axes` | دالة |
| `كزيفيل_كزي_ملف_بدء` | `czifile.CziFile.start` | دالة |
| `كزيفيل_كزي_ملف_دتيب` | `czifile.CziFile.dtype` | دالة |
| `كزيفيل_كزي_ملف_ساف_اتاتشمينتس` | `czifile.CziFile.save_attachments` | دالة |
| `كزيفيل_كزي_ملف_سوبلوك_ديريكتوري` | `czifile.CziFile.subblock_directory` | دالة |
| `كزيفيل_كزي_ملف_سوبلوكس` | `czifile.CziFile.subblocks` | دالة |
| `كزيفيل_كزي_ملف_سيجمينتس` | `czifile.CziFile.segments` | دالة |
| `كزيفيل_كزي_ملف_شاب` | `czifile.CziFile.shape` | دالة |
| `كزيفيل_كزي_ملف_فيلتيريد_سوبلوك_ديريكتوري` | `czifile.CziFile.filtered_subblock_directory` | دالة |
| `كزيفيل_كزي_ملف_ميتاداتا` | `czifile.CziFile.metadata` | دالة |
| `كزيفيل_كزيفيل_اقرأ_فوكوس_بوسيتيونس` | `czifile.czifile.read_focus_positions` | دالة |
| `كزيفيل_كزيفيل_اقرأ_كسمل` | `czifile.czifile.read_xml` | دالة |
| `كزيفيل_كزيفيل_اقرأ_لوكوب_تابل` | `czifile.czifile.read_lookup_table` | دالة |
| `كزيفيل_كزيفيل_اقرأ_وقت_ستامبس` | `czifile.czifile.read_time_stamps` | دالة |
| `كزيفيل_كزيفيل_اقرأ_يفينت_قائمة` | `czifile.czifile.read_event_list` | دالة |
| `كزيفيل_كزيفيل_بايتات_2_نص` | `czifile.czifile.bytes2str` | دالة |
| `كزيفيل_كزيفيل_بيتيستر` | `czifile.czifile.bytestr` | دالة |
| `كزيفيل_كزيفيل_ستريبنول` | `czifile.czifile.stripnull` | دالة |
| `كزيفيل_كزيفيل_سكويز_اكسيس` | `czifile.czifile.squeeze_axes` | دالة |
| `كزيفيل_كزيفيل_طابق_فيلينام` | `czifile.czifile.match_filename` | دالة |
| `كزيفيل_كزيفيل_لازياتر` | `czifile.czifile.lazyattr` | دالة |
| `كزيفيل_كزيفيل_مين` | `czifile.czifile.main` | دالة |
| `كزيفيل_كزيفيل_نص_2_بايتات` | `czifile.czifile.str2bytes` | دالة |
| `كزيفيل_كزيفيل_ونيكود` | `czifile.czifile.unicode` | دالة |
| `كزيفيل_ملف_هيدير_سيجمينت` | `czifile.FileHeaderSegment` | دالة |
| `كزيفيل_ميتاداتا_سيجمينت` | `czifile.MetadataSegment` | دالة |
| `كزيفيل_ميتاداتا_سيجمينت_بيانات` | `czifile.MetadataSegment.data` | دالة |
| `كزيفيل_ونكنون_سيجمينت` | `czifile.UnknownSegment` | دالة |
| `كزيفيل_يفينت_قائمة_ينتري` | `czifile.EventListEntry` | دالة |
| `كزيفيل_يمريد` | `czifile.imread` | دالة |
| `كزيفيل_اتاتشمينت_ديريكتوري_سيجمينت_SID` | `czifile.AttachmentDirectorySegment.SID` | ثابت |
| `كزيفيل_اتاتشمينت_سيجمينت_SID` | `czifile.AttachmentSegment.SID` | ثابت |
| `كزيفيل_ديليتيد_سيجمينت_SID` | `czifile.DeletedSegment.SID` | ثابت |
| `كزيفيل_سوب_بلوك_ديريكتوري_سيجمينت_SID` | `czifile.SubBlockDirectorySegment.SID` | ثابت |
| `كزيفيل_سوب_بلوك_سيجمينت_SID` | `czifile.SubBlockSegment.SID` | ثابت |
| `كزيفيل_ملف_هيدير_سيجمينت_SID` | `czifile.FileHeaderSegment.SID` | ثابت |
| `كزيفيل_ميتاداتا_سيجمينت_SID` | `czifile.MetadataSegment.SID` | ثابت |
