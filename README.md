# مكتبة mir_eval للغة APL

تقييم استرجاع الموسيقى. كلمات عربية للغة APL تلف حزمة Python الحقيقية `mir_eval`.

## التثبيت

```
عمار مكتبة تحميل mir_eval
```

أو من داخل مشروعك:

```apl
استورد mir_eval
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `mir_eval`، فلازم تكون متسطبة:

```
pip install mir_eval
```

## الكلمات اللي بتضيفها

**187 عنصراً عربياً** (الدوال: 177، الثوابت: 10).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مير_إيفال_اليجنمينت_ابسولوت_خطأ` | `mir_eval.alignment.absolute_error` | دالة |
| `مير_إيفال_اليجنمينت_بيرسينتاج_كوريكت` | `mir_eval.alignment.percentage_correct` | دالة |
| `مير_إيفال_اليجنمينت_بيرسينتاج_كوريكت_سيجمينتس` | `mir_eval.alignment.percentage_correct_segments` | دالة |
| `مير_إيفال_اليجنمينت_فاليدات` | `mir_eval.alignment.validate` | دالة |
| `مير_إيفال_اليجنمينت_كاراوك_بيرسيبتوال_متري` | `mir_eval.alignment.karaoke_perceptual_metric` | دالة |
| `مير_إيفال_اليجنمينت_يفالوات` | `mir_eval.alignment.evaluate` | دالة |
| `مير_إيفال_باتيرن_أول_ن_تارجيت_بروبورتيون_R` | `mir_eval.pattern.first_n_target_proportion_R` | دالة |
| `مير_إيفال_باتيرن_أول_ن_ثري_لير_P` | `mir_eval.pattern.first_n_three_layer_P` | دالة |
| `مير_إيفال_باتيرن_ثري_لير_FPR` | `mir_eval.pattern.three_layer_FPR` | دالة |
| `مير_إيفال_باتيرن_ستاندارد_FPR` | `mir_eval.pattern.standard_FPR` | دالة |
| `مير_إيفال_باتيرن_فاليدات` | `mir_eval.pattern.validate` | دالة |
| `مير_إيفال_باتيرن_وكورينك_FPR` | `mir_eval.pattern.occurrence_FPR` | دالة |
| `مير_إيفال_باتيرن_يستابليشمينت_FPR` | `mir_eval.pattern.establishment_FPR` | دالة |
| `مير_إيفال_باتيرن_يفالوات` | `mir_eval.pattern.evaluate` | دالة |
| `مير_إيفال_بيت_ب_سكور` | `mir_eval.beat.p_score` | دالة |
| `مير_إيفال_بيت_تريم_بيتس` | `mir_eval.beat.trim_beats` | دالة |
| `مير_إيفال_بيت_جوتو` | `mir_eval.beat.goto` | دالة |
| `مير_إيفال_بيت_سيمجيل` | `mir_eval.beat.cemgil` | دالة |
| `مير_إيفال_بيت_ف_ميسور` | `mir_eval.beat.f_measure` | دالة |
| `مير_إيفال_بيت_فاليدات` | `mir_eval.beat.validate` | دالة |
| `مير_إيفال_بيت_كونتينويتي` | `mir_eval.beat.continuity` | دالة |
| `مير_إيفال_بيت_يفالوات` | `mir_eval.beat.evaluate` | دالة |
| `مير_إيفال_بيت_ينفورماتيون_جين` | `mir_eval.beat.information_gain` | دالة |
| `مير_إيفال_ترانسكريبتيون_بريسيسيون_ريكال_ف_1_وفيرلاب` | `mir_eval.transcription.precision_recall_f1_overlap` | دالة |
| `مير_إيفال_ترانسكريبتيون_طابق_نوت_وفسيتس` | `mir_eval.transcription.match_note_offsets` | دالة |
| `مير_إيفال_ترانسكريبتيون_طابق_نوت_ونسيتس` | `mir_eval.transcription.match_note_onsets` | دالة |
| `مير_إيفال_ترانسكريبتيون_طابق_نوتيس` | `mir_eval.transcription.match_notes` | دالة |
| `مير_إيفال_ترانسكريبتيون_فاليدات` | `mir_eval.transcription.validate` | دالة |
| `مير_إيفال_ترانسكريبتيون_فاليدات_ينتيرفالس` | `mir_eval.transcription.validate_intervals` | دالة |
| `مير_إيفال_ترانسكريبتيون_فيلوسيتي_بريسيسيون_ريكال_ف_1_وفيرلاب` | `mir_eval.transcription_velocity.precision_recall_f1_overlap` | دالة |
| `مير_إيفال_ترانسكريبتيون_فيلوسيتي_طابق_نوتيس` | `mir_eval.transcription_velocity.match_notes` | دالة |
| `مير_إيفال_ترانسكريبتيون_فيلوسيتي_فاليدات` | `mir_eval.transcription_velocity.validate` | دالة |
| `مير_إيفال_ترانسكريبتيون_فيلوسيتي_يفالوات` | `mir_eval.transcription_velocity.evaluate` | دالة |
| `مير_إيفال_ترانسكريبتيون_متوسط_وفيرلاب_راتيو` | `mir_eval.transcription.average_overlap_ratio` | دالة |
| `مير_إيفال_ترانسكريبتيون_وفسيت_بريسيسيون_ريكال_ف_1` | `mir_eval.transcription.offset_precision_recall_f1` | دالة |
| `مير_إيفال_ترانسكريبتيون_ونسيت_بريسيسيون_ريكال_ف_1` | `mir_eval.transcription.onset_precision_recall_f1` | دالة |
| `مير_إيفال_ترانسكريبتيون_يفالوات` | `mir_eval.transcription.evaluate` | دالة |
| `مير_إيفال_تشورد_اربط` | `mir_eval.chord.join` | دالة |
| `مير_إيفال_تشورد_بيتش_كلاس_إلى_سيميتون` | `mir_eval.chord.pitch_class_to_semitone` | دالة |
| `مير_إيفال_تشورد_تريادس` | `mir_eval.chord.triads` | دالة |
| `مير_إيفال_تشورد_تريادس_ينف` | `mir_eval.chord.triads_inv` | دالة |
| `مير_إيفال_تشورد_تيترادس` | `mir_eval.chord.tetrads` | دالة |
| `مير_إيفال_تشورد_تيترادس_ينف` | `mir_eval.chord.tetrads_inv` | دالة |
| `مير_إيفال_تشورد_ثيردس` | `mir_eval.chord.thirds` | دالة |
| `مير_إيفال_تشورد_ثيردس_ينف` | `mir_eval.chord.thirds_inv` | دالة |
| `مير_إيفال_تشورد_دوّر_بيتماب_إلى_روت` | `mir_eval.chord.rotate_bitmap_to_root` | دالة |
| `مير_إيفال_تشورد_دوّر_بيتمابس_إلى_روتس` | `mir_eval.chord.rotate_bitmaps_to_roots` | دالة |
| `مير_إيفال_تشورد_ديريكتيونال_هامينج_ديستانك` | `mir_eval.chord.directional_hamming_distance` | دالة |
| `مير_إيفال_تشورد_روت` | `mir_eval.chord.root` | دالة |
| `مير_إيفال_تشورد_ريدوك_يكستينديد_كواليتي` | `mir_eval.chord.reduce_extended_quality` | دالة |
| `مير_إيفال_تشورد_سكال_ديجري_إلى_بيتماب` | `mir_eval.chord.scale_degree_to_bitmap` | دالة |
| `مير_إيفال_تشورد_سكال_ديجري_إلى_سيميتون` | `mir_eval.chord.scale_degree_to_semitone` | دالة |
| `مير_إيفال_تشورد_سيج` | `mir_eval.chord.seg` | دالة |
| `مير_إيفال_تشورد_سيفينثس` | `mir_eval.chord.sevenths` | دالة |
| `مير_إيفال_تشورد_سيفينثس_ينف` | `mir_eval.chord.sevenths_inv` | دالة |
| `مير_إيفال_تشورد_فاليدات` | `mir_eval.chord.validate` | دالة |
| `مير_إيفال_تشورد_فاليدات_تشورد_لابيل` | `mir_eval.chord.validate_chord_label` | دالة |
| `مير_إيفال_تشورد_قسّم` | `mir_eval.chord.split` | دالة |
| `مير_إيفال_تشورد_كواليتي_إلى_بيتماب` | `mir_eval.chord.quality_to_bitmap` | دالة |
| `مير_إيفال_تشورد_ماجمين` | `mir_eval.chord.majmin` | دالة |
| `مير_إيفال_تشورد_ماجمين_ينف` | `mir_eval.chord.majmin_inv` | دالة |
| `مير_إيفال_تشورد_ميرج_تشورد_ينتيرفالس` | `mir_eval.chord.merge_chord_intervals` | دالة |
| `مير_إيفال_تشورد_ميريكس` | `mir_eval.chord.mirex` | دالة |
| `مير_إيفال_تشورد_وفيرسيج` | `mir_eval.chord.overseg` | دالة |
| `مير_إيفال_تشورد_ونديرسيج` | `mir_eval.chord.underseg` | دالة |
| `مير_إيفال_تشورد_ويغتيد_اكوراسي` | `mir_eval.chord.weighted_accuracy` | دالة |
| `مير_إيفال_تشورد_يفالوات` | `mir_eval.chord.evaluate` | دالة |
| `مير_إيفال_تشورد_ينفاليد_تشورد_استثناء` | `mir_eval.chord.InvalidChordException` | دالة |
| `مير_إيفال_تشورد_ينكود` | `mir_eval.chord.encode` | دالة |
| `مير_إيفال_تشورد_ينكود_كثير` | `mir_eval.chord.encode_many` | دالة |
| `مير_إيفال_تيمبو_ديتيكتيون` | `mir_eval.tempo.detection` | دالة |
| `مير_إيفال_تيمبو_فاليدات` | `mir_eval.tempo.validate` | دالة |
| `مير_إيفال_تيمبو_فاليدات_تيمبي` | `mir_eval.tempo.validate_tempi` | دالة |
| `مير_إيفال_تيمبو_يفالوات` | `mir_eval.tempo.evaluate` | دالة |
| `مير_إيفال_ديسبلي_بيانو_رول` | `mir_eval.display.piano_roll` | دالة |
| `مير_إيفال_ديسبلي_بيتش` | `mir_eval.display.pitch` | دالة |
| `مير_إيفال_ديسبلي_تيكير_بيتش` | `mir_eval.display.ticker_pitch` | دالة |
| `مير_إيفال_ديسبلي_تيكير_نوتيس` | `mir_eval.display.ticker_notes` | دالة |
| `مير_إيفال_ديسبلي_سيباراتيون` | `mir_eval.display.separation` | دالة |
| `مير_إيفال_ديسبلي_سيجمينتس` | `mir_eval.display.segments` | دالة |
| `مير_إيفال_ديسبلي_لابيليد_ينتيرفالس` | `mir_eval.display.labeled_intervals` | دالة |
| `مير_إيفال_ديسبلي_مولتيبيتش` | `mir_eval.display.multipitch` | دالة |
| `مير_إيفال_ديسبلي_هيرارتشي` | `mir_eval.display.hierarchy` | دالة |
| `مير_إيفال_ديسبلي_يفينتس` | `mir_eval.display.events` | دالة |
| `مير_إيفال_ديسبلي_ينتيرفال_فورماتير` | `mir_eval.display.IntervalFormatter` | دالة |
| `مير_إيفال_سونيفي_بيتش_كونتاور` | `mir_eval.sonify.pitch_contour` | دالة |
| `مير_إيفال_سونيفي_تشروما` | `mir_eval.sonify.chroma` | دالة |
| `مير_إيفال_سونيفي_تشوردس` | `mir_eval.sonify.chords` | دالة |
| `مير_إيفال_سونيفي_كليكس` | `mir_eval.sonify.clicks` | دالة |
| `مير_إيفال_سونيفي_وقت_فريكوينسي` | `mir_eval.sonify.time_frequency` | دالة |
| `مير_إيفال_سيباراتيون_بس_يفال_ساورسيس` | `mir_eval.separation.bss_eval_sources` | دالة |
| `مير_إيفال_سيباراتيون_بس_يفال_ساورسيس_فراميويس` | `mir_eval.separation.bss_eval_sources_framewise` | دالة |
| `مير_إيفال_سيباراتيون_بس_يفال_يماجيس` | `mir_eval.separation.bss_eval_images` | دالة |
| `مير_إيفال_سيباراتيون_بس_يفال_يماجيس_فراميويس` | `mir_eval.separation.bss_eval_images_framewise` | دالة |
| `مير_إيفال_سيباراتيون_فاليدات` | `mir_eval.separation.validate` | دالة |
| `مير_إيفال_سيباراتيون_يفالوات` | `mir_eval.separation.evaluate` | دالة |
| `مير_إيفال_سيجمينت_اري` | `mir_eval.segment.ari` | دالة |
| `مير_إيفال_سيجمينت_بيرويس` | `mir_eval.segment.pairwise` | دالة |
| `مير_إيفال_سيجمينت_ديتيكتيون` | `mir_eval.segment.detection` | دالة |
| `مير_إيفال_سيجمينت_ديفياتيون` | `mir_eval.segment.deviation` | دالة |
| `مير_إيفال_سيجمينت_راند_فهرس` | `mir_eval.segment.rand_index` | دالة |
| `مير_إيفال_سيجمينت_فاليدات_باونداري` | `mir_eval.segment.validate_boundary` | دالة |
| `مير_إيفال_سيجمينت_فاليدات_ستروكتور` | `mir_eval.segment.validate_structure` | دالة |
| `مير_إيفال_سيجمينت_فميسور` | `mir_eval.segment.vmeasure` | دالة |
| `مير_إيفال_سيجمينت_موتوال_ينفورماتيون` | `mir_eval.segment.mutual_information` | دالة |
| `مير_إيفال_سيجمينت_نك` | `mir_eval.segment.nce` | دالة |
| `مير_إيفال_سيجمينت_يفالوات` | `mir_eval.segment.evaluate` | دالة |
| `مير_إيفال_مفتاح_فاليدات` | `mir_eval.key.validate` | دالة |
| `مير_إيفال_مفتاح_فاليدات_مفتاح` | `mir_eval.key.validate_key` | دالة |
| `مير_إيفال_مفتاح_قسّم_مفتاح_نص` | `mir_eval.key.split_key_string` | دالة |
| `مير_إيفال_مفتاح_ويغتيد_سكور` | `mir_eval.key.weighted_score` | دالة |
| `مير_إيفال_مفتاح_يفالوات` | `mir_eval.key.evaluate` | دالة |
| `مير_إيفال_مولتيبيتش_ريسامبل_مولتيبيتش` | `mir_eval.multipitch.resample_multipitch` | دالة |
| `مير_إيفال_مولتيبيتش_فاليدات` | `mir_eval.multipitch.validate` | دالة |
| `مير_إيفال_مولتيبيتش_فريكوينسيس_إلى_ميدي` | `mir_eval.multipitch.frequencies_to_midi` | دالة |
| `مير_إيفال_مولتيبيتش_كومبوت_اكوراسي` | `mir_eval.multipitch.compute_accuracy` | دالة |
| `مير_إيفال_مولتيبيتش_كومبوت_نوم_صحيح_بوسيتيفيس` | `mir_eval.multipitch.compute_num_true_positives` | دالة |
| `مير_إيفال_مولتيبيتش_كومبوت_نوم_فريقس` | `mir_eval.multipitch.compute_num_freqs` | دالة |
| `مير_إيفال_مولتيبيتش_كومبوت_ير_سكور` | `mir_eval.multipitch.compute_err_score` | دالة |
| `مير_إيفال_مولتيبيتش_ميتريكس` | `mir_eval.multipitch.metrics` | دالة |
| `مير_إيفال_مولتيبيتش_ميدي_إلى_تشروما` | `mir_eval.multipitch.midi_to_chroma` | دالة |
| `مير_إيفال_مولتيبيتش_يفالوات` | `mir_eval.multipitch.evaluate` | دالة |
| `مير_إيفال_ميلودي_إلى_سينت_فويسينج` | `mir_eval.melody.to_cent_voicing` | دالة |
| `مير_إيفال_ميلودي_راو_بيتش_اكوراسي` | `mir_eval.melody.raw_pitch_accuracy` | دالة |
| `مير_إيفال_ميلودي_راو_تشروما_اكوراسي` | `mir_eval.melody.raw_chroma_accuracy` | دالة |
| `مير_إيفال_ميلودي_ريسامبل_ميلودي_سيريس` | `mir_eval.melody.resample_melody_series` | دالة |
| `مير_إيفال_ميلودي_فاليدات` | `mir_eval.melody.validate` | دالة |
| `مير_إيفال_ميلودي_فاليدات_فويسينج` | `mir_eval.melody.validate_voicing` | دالة |
| `مير_إيفال_ميلودي_فريق_إلى_فويسينج` | `mir_eval.melody.freq_to_voicing` | دالة |
| `مير_إيفال_ميلودي_فويسينج_خطأ_الارم` | `mir_eval.melody.voicing_false_alarm` | دالة |
| `مير_إيفال_ميلودي_فويسينج_ريكال` | `mir_eval.melody.voicing_recall` | دالة |
| `مير_إيفال_ميلودي_فويسينج_ميسوريس` | `mir_eval.melody.voicing_measures` | دالة |
| `مير_إيفال_ميلودي_كونستانت_هوب_تيميباس` | `mir_eval.melody.constant_hop_timebase` | دالة |
| `مير_إيفال_ميلودي_هز_2_سينتس` | `mir_eval.melody.hz2cents` | دالة |
| `مير_إيفال_ميلودي_وفيرال_اكوراسي` | `mir_eval.melody.overall_accuracy` | دالة |
| `مير_إيفال_ميلودي_يفالوات` | `mir_eval.melody.evaluate` | دالة |
| `مير_إيفال_هيرارتشي_تميسور` | `mir_eval.hierarchy.tmeasure` | دالة |
| `مير_إيفال_هيرارتشي_فاليدات_هير_ينتيرفالس` | `mir_eval.hierarchy.validate_hier_intervals` | دالة |
| `مير_إيفال_هيرارتشي_لميسور` | `mir_eval.hierarchy.lmeasure` | دالة |
| `مير_إيفال_هيرارتشي_يفالوات` | `mir_eval.hierarchy.evaluate` | دالة |
| `مير_إيفال_وتيل_ادجوست_يفينتس` | `mir_eval.util.adjust_events` | دالة |
| `مير_إيفال_وتيل_ادجوست_ينتيرفالس` | `mir_eval.util.adjust_intervals` | دالة |
| `مير_إيفال_وتيل_باونداريس_إلى_ينتيرفالس` | `mir_eval.util.boundaries_to_intervals` | دالة |
| `مير_إيفال_وتيل_جينيرات_لابيلس` | `mir_eval.util.generate_labels` | دالة |
| `مير_إيفال_وتيل_ديبريكاتيد` | `mir_eval.util.deprecated` | دالة |
| `مير_إيفال_وتيل_رتّب_لابيليد_ينتيرفالس` | `mir_eval.util.sort_labeled_intervals` | دالة |
| `مير_إيفال_وتيل_صفّي_كوارجس` | `mir_eval.util.filter_kwargs` | دالة |
| `مير_إيفال_وتيل_طابق_يفينتس` | `mir_eval.util.match_events` | دالة |
| `مير_إيفال_وتيل_ف_ميسور` | `mir_eval.util.f_measure` | دالة |
| `مير_إيفال_وتيل_فاليدات_فريكوينسيس` | `mir_eval.util.validate_frequencies` | دالة |
| `مير_إيفال_وتيل_فاليدات_يفينتس` | `mir_eval.util.validate_events` | دالة |
| `مير_إيفال_وتيل_فاليدات_ينتيرفالس` | `mir_eval.util.validate_intervals` | دالة |
| `مير_إيفال_وتيل_فهرس_لابيلس` | `mir_eval.util.index_labels` | دالة |
| `مير_إيفال_وتيل_ميدي_إلى_هز` | `mir_eval.util.midi_to_hz` | دالة |
| `مير_إيفال_وتيل_ميرج_لابيليد_ينتيرفالس` | `mir_eval.util.merge_labeled_intervals` | دالة |
| `مير_إيفال_وتيل_هز_إلى_ميدي` | `mir_eval.util.hz_to_midi` | دالة |
| `مير_إيفال_وتيل_يملك_كوارجس` | `mir_eval.util.has_kwargs` | دالة |
| `مير_إيفال_وتيل_ينتيربولات_ينتيرفالس` | `mir_eval.util.interpolate_intervals` | دالة |
| `مير_إيفال_وتيل_ينتيرسيكت_فيليس` | `mir_eval.util.intersect_files` | دالة |
| `مير_إيفال_وتيل_ينتيرفالس_إلى_باونداريس` | `mir_eval.util.intervals_to_boundaries` | دالة |
| `مير_إيفال_وتيل_ينتيرفالس_إلى_دوراتيونس` | `mir_eval.util.intervals_to_durations` | دالة |
| `مير_إيفال_وتيل_ينتيرفالس_إلى_سامبليس` | `mir_eval.util.intervals_to_samples` | دالة |
| `مير_إيفال_ونسيت_ف_ميسور` | `mir_eval.onset.f_measure` | دالة |
| `مير_إيفال_ونسيت_فاليدات` | `mir_eval.onset.validate` | دالة |
| `مير_إيفال_ونسيت_يفالوات` | `mir_eval.onset.evaluate` | دالة |
| `مير_إيفال_يو_حمّل_باتيرنس` | `mir_eval.io.load_patterns` | دالة |
| `مير_إيفال_يو_حمّل_تيمبو` | `mir_eval.io.load_tempo` | دالة |
| `مير_إيفال_يو_حمّل_ديليميتيد` | `mir_eval.io.load_delimited` | دالة |
| `مير_إيفال_يو_حمّل_راجيد_وقت_سيريس` | `mir_eval.io.load_ragged_time_series` | دالة |
| `مير_إيفال_يو_حمّل_فالويد_ينتيرفالس` | `mir_eval.io.load_valued_intervals` | دالة |
| `مير_إيفال_يو_حمّل_لابيليد_يفينتس` | `mir_eval.io.load_labeled_events` | دالة |
| `مير_إيفال_يو_حمّل_لابيليد_ينتيرفالس` | `mir_eval.io.load_labeled_intervals` | دالة |
| `مير_إيفال_يو_حمّل_مفتاح` | `mir_eval.io.load_key` | دالة |
| `مير_إيفال_يو_حمّل_واف` | `mir_eval.io.load_wav` | دالة |
| `مير_إيفال_يو_حمّل_وقت_سيريس` | `mir_eval.io.load_time_series` | دالة |
| `مير_إيفال_يو_حمّل_يفينتس` | `mir_eval.io.load_events` | دالة |
| `مير_إيفال_يو_حمّل_ينتيرفالس` | `mir_eval.io.load_intervals` | دالة |
| `مير_إيفال_بيت_MAX_TIME` | `mir_eval.beat.MAX_TIME` | ثابت |
| `مير_إيفال_ترانسكريبتيون_N_ديسيمالس` | `mir_eval.transcription.N_DECIMALS` | ثابت |
| `مير_إيفال_تشورد_NO_CHORD` | `mir_eval.chord.NO_CHORD` | ثابت |
| `مير_إيفال_تشورد_X_CHORD` | `mir_eval.chord.X_CHORD` | ثابت |
| `مير_إيفال_تشورد_بيتماب_طول` | `mir_eval.chord.BITMAP_LENGTH` | ثابت |
| `مير_إيفال_سيباراتيون_MAX_ساورسيس` | `mir_eval.separation.MAX_SOURCES` | ثابت |
| `مير_إيفال_مولتيبيتش_MAX_FREQ` | `mir_eval.multipitch.MAX_FREQ` | ثابت |
| `مير_إيفال_مولتيبيتش_MAX_TIME` | `mir_eval.multipitch.MAX_TIME` | ثابت |
| `مير_إيفال_مولتيبيتش_MIN_FREQ` | `mir_eval.multipitch.MIN_FREQ` | ثابت |
| `مير_إيفال_ونسيت_MAX_TIME` | `mir_eval.onset.MAX_TIME` | ثابت |
