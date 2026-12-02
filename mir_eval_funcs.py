"""مولّد تلقائياً — مكتبة mir_eval لـ APL.

تقييم استرجاع الموسيقى.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mir_eval، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MIR_EVAL_FUNCS = {
    "مير_إيفال_اليجنمينت_ابسولوت_خطأ": "mir_eval.alignment.absolute_error",
    "مير_إيفال_اليجنمينت_بيرسينتاج_كوريكت": "mir_eval.alignment.percentage_correct",
    "مير_إيفال_اليجنمينت_بيرسينتاج_كوريكت_سيجمينتس": "mir_eval.alignment.percentage_correct_segments",
    "مير_إيفال_اليجنمينت_فاليدات": "mir_eval.alignment.validate",
    "مير_إيفال_اليجنمينت_كاراوك_بيرسيبتوال_متري": "mir_eval.alignment.karaoke_perceptual_metric",
    "مير_إيفال_اليجنمينت_يفالوات": "mir_eval.alignment.evaluate",
    "مير_إيفال_باتيرن_أول_ن_تارجيت_بروبورتيون_R": "mir_eval.pattern.first_n_target_proportion_R",
    "مير_إيفال_باتيرن_أول_ن_ثري_لير_P": "mir_eval.pattern.first_n_three_layer_P",
    "مير_إيفال_باتيرن_ثري_لير_FPR": "mir_eval.pattern.three_layer_FPR",
    "مير_إيفال_باتيرن_ستاندارد_FPR": "mir_eval.pattern.standard_FPR",
    "مير_إيفال_باتيرن_فاليدات": "mir_eval.pattern.validate",
    "مير_إيفال_باتيرن_وكورينك_FPR": "mir_eval.pattern.occurrence_FPR",
    "مير_إيفال_باتيرن_يستابليشمينت_FPR": "mir_eval.pattern.establishment_FPR",
    "مير_إيفال_باتيرن_يفالوات": "mir_eval.pattern.evaluate",
    "مير_إيفال_بيت_ب_سكور": "mir_eval.beat.p_score",
    "مير_إيفال_بيت_تريم_بيتس": "mir_eval.beat.trim_beats",
    "مير_إيفال_بيت_جوتو": "mir_eval.beat.goto",
    "مير_إيفال_بيت_سيمجيل": "mir_eval.beat.cemgil",
    "مير_إيفال_بيت_ف_ميسور": "mir_eval.beat.f_measure",
    "مير_إيفال_بيت_فاليدات": "mir_eval.beat.validate",
    "مير_إيفال_بيت_كونتينويتي": "mir_eval.beat.continuity",
    "مير_إيفال_بيت_يفالوات": "mir_eval.beat.evaluate",
    "مير_إيفال_بيت_ينفورماتيون_جين": "mir_eval.beat.information_gain",
    "مير_إيفال_ترانسكريبتيون_بريسيسيون_ريكال_ف_1_وفيرلاب": "mir_eval.transcription.precision_recall_f1_overlap",
    "مير_إيفال_ترانسكريبتيون_طابق_نوت_وفسيتس": "mir_eval.transcription.match_note_offsets",
    "مير_إيفال_ترانسكريبتيون_طابق_نوت_ونسيتس": "mir_eval.transcription.match_note_onsets",
    "مير_إيفال_ترانسكريبتيون_طابق_نوتيس": "mir_eval.transcription.match_notes",
    "مير_إيفال_ترانسكريبتيون_فاليدات": "mir_eval.transcription.validate",
    "مير_إيفال_ترانسكريبتيون_فاليدات_ينتيرفالس": "mir_eval.transcription.validate_intervals",
    "مير_إيفال_ترانسكريبتيون_فيلوسيتي_بريسيسيون_ريكال_ف_1_وفيرلاب": "mir_eval.transcription_velocity.precision_recall_f1_overlap",
    "مير_إيفال_ترانسكريبتيون_فيلوسيتي_طابق_نوتيس": "mir_eval.transcription_velocity.match_notes",
    "مير_إيفال_ترانسكريبتيون_فيلوسيتي_فاليدات": "mir_eval.transcription_velocity.validate",
    "مير_إيفال_ترانسكريبتيون_فيلوسيتي_يفالوات": "mir_eval.transcription_velocity.evaluate",
    "مير_إيفال_ترانسكريبتيون_متوسط_وفيرلاب_راتيو": "mir_eval.transcription.average_overlap_ratio",
    "مير_إيفال_ترانسكريبتيون_وفسيت_بريسيسيون_ريكال_ف_1": "mir_eval.transcription.offset_precision_recall_f1",
    "مير_إيفال_ترانسكريبتيون_ونسيت_بريسيسيون_ريكال_ف_1": "mir_eval.transcription.onset_precision_recall_f1",
    "مير_إيفال_ترانسكريبتيون_يفالوات": "mir_eval.transcription.evaluate",
    "مير_إيفال_تشورد_اربط": "mir_eval.chord.join",
    "مير_إيفال_تشورد_بيتش_كلاس_إلى_سيميتون": "mir_eval.chord.pitch_class_to_semitone",
    "مير_إيفال_تشورد_تريادس": "mir_eval.chord.triads",
    "مير_إيفال_تشورد_تريادس_ينف": "mir_eval.chord.triads_inv",
    "مير_إيفال_تشورد_تيترادس": "mir_eval.chord.tetrads",
    "مير_إيفال_تشورد_تيترادس_ينف": "mir_eval.chord.tetrads_inv",
    "مير_إيفال_تشورد_ثيردس": "mir_eval.chord.thirds",
    "مير_إيفال_تشورد_ثيردس_ينف": "mir_eval.chord.thirds_inv",
    "مير_إيفال_تشورد_دوّر_بيتماب_إلى_روت": "mir_eval.chord.rotate_bitmap_to_root",
    "مير_إيفال_تشورد_دوّر_بيتمابس_إلى_روتس": "mir_eval.chord.rotate_bitmaps_to_roots",
    "مير_إيفال_تشورد_ديريكتيونال_هامينج_ديستانك": "mir_eval.chord.directional_hamming_distance",
    "مير_إيفال_تشورد_روت": "mir_eval.chord.root",
    "مير_إيفال_تشورد_ريدوك_يكستينديد_كواليتي": "mir_eval.chord.reduce_extended_quality",
    "مير_إيفال_تشورد_سكال_ديجري_إلى_بيتماب": "mir_eval.chord.scale_degree_to_bitmap",
    "مير_إيفال_تشورد_سكال_ديجري_إلى_سيميتون": "mir_eval.chord.scale_degree_to_semitone",
    "مير_إيفال_تشورد_سيج": "mir_eval.chord.seg",
    "مير_إيفال_تشورد_سيفينثس": "mir_eval.chord.sevenths",
    "مير_إيفال_تشورد_سيفينثس_ينف": "mir_eval.chord.sevenths_inv",
    "مير_إيفال_تشورد_فاليدات": "mir_eval.chord.validate",
    "مير_إيفال_تشورد_فاليدات_تشورد_لابيل": "mir_eval.chord.validate_chord_label",
    "مير_إيفال_تشورد_قسّم": "mir_eval.chord.split",
    "مير_إيفال_تشورد_كواليتي_إلى_بيتماب": "mir_eval.chord.quality_to_bitmap",
    "مير_إيفال_تشورد_ماجمين": "mir_eval.chord.majmin",
    "مير_إيفال_تشورد_ماجمين_ينف": "mir_eval.chord.majmin_inv",
    "مير_إيفال_تشورد_ميرج_تشورد_ينتيرفالس": "mir_eval.chord.merge_chord_intervals",
    "مير_إيفال_تشورد_ميريكس": "mir_eval.chord.mirex",
    "مير_إيفال_تشورد_وفيرسيج": "mir_eval.chord.overseg",
    "مير_إيفال_تشورد_ونديرسيج": "mir_eval.chord.underseg",
    "مير_إيفال_تشورد_ويغتيد_اكوراسي": "mir_eval.chord.weighted_accuracy",
    "مير_إيفال_تشورد_يفالوات": "mir_eval.chord.evaluate",
    "مير_إيفال_تشورد_ينفاليد_تشورد_استثناء": "mir_eval.chord.InvalidChordException",
    "مير_إيفال_تشورد_ينكود": "mir_eval.chord.encode",
    "مير_إيفال_تشورد_ينكود_كثير": "mir_eval.chord.encode_many",
    "مير_إيفال_تيمبو_ديتيكتيون": "mir_eval.tempo.detection",
    "مير_إيفال_تيمبو_فاليدات": "mir_eval.tempo.validate",
    "مير_إيفال_تيمبو_فاليدات_تيمبي": "mir_eval.tempo.validate_tempi",
    "مير_إيفال_تيمبو_يفالوات": "mir_eval.tempo.evaluate",
    "مير_إيفال_ديسبلي_بيانو_رول": "mir_eval.display.piano_roll",
    "مير_إيفال_ديسبلي_بيتش": "mir_eval.display.pitch",
    "مير_إيفال_ديسبلي_تيكير_بيتش": "mir_eval.display.ticker_pitch",
    "مير_إيفال_ديسبلي_تيكير_نوتيس": "mir_eval.display.ticker_notes",
    "مير_إيفال_ديسبلي_سيباراتيون": "mir_eval.display.separation",
    "مير_إيفال_ديسبلي_سيجمينتس": "mir_eval.display.segments",
    "مير_إيفال_ديسبلي_لابيليد_ينتيرفالس": "mir_eval.display.labeled_intervals",
    "مير_إيفال_ديسبلي_مولتيبيتش": "mir_eval.display.multipitch",
    "مير_إيفال_ديسبلي_هيرارتشي": "mir_eval.display.hierarchy",
    "مير_إيفال_ديسبلي_يفينتس": "mir_eval.display.events",
    "مير_إيفال_ديسبلي_ينتيرفال_فورماتير": "mir_eval.display.IntervalFormatter",
    "مير_إيفال_سونيفي_بيتش_كونتاور": "mir_eval.sonify.pitch_contour",
    "مير_إيفال_سونيفي_تشروما": "mir_eval.sonify.chroma",
    "مير_إيفال_سونيفي_تشوردس": "mir_eval.sonify.chords",
    "مير_إيفال_سونيفي_كليكس": "mir_eval.sonify.clicks",
    "مير_إيفال_سونيفي_وقت_فريكوينسي": "mir_eval.sonify.time_frequency",
    "مير_إيفال_سيباراتيون_بس_يفال_ساورسيس": "mir_eval.separation.bss_eval_sources",
    "مير_إيفال_سيباراتيون_بس_يفال_ساورسيس_فراميويس": "mir_eval.separation.bss_eval_sources_framewise",
    "مير_إيفال_سيباراتيون_بس_يفال_يماجيس": "mir_eval.separation.bss_eval_images",
    "مير_إيفال_سيباراتيون_بس_يفال_يماجيس_فراميويس": "mir_eval.separation.bss_eval_images_framewise",
    "مير_إيفال_سيباراتيون_فاليدات": "mir_eval.separation.validate",
    "مير_إيفال_سيباراتيون_يفالوات": "mir_eval.separation.evaluate",
    "مير_إيفال_سيجمينت_اري": "mir_eval.segment.ari",
    "مير_إيفال_سيجمينت_بيرويس": "mir_eval.segment.pairwise",
    "مير_إيفال_سيجمينت_ديتيكتيون": "mir_eval.segment.detection",
    "مير_إيفال_سيجمينت_ديفياتيون": "mir_eval.segment.deviation",
    "مير_إيفال_سيجمينت_راند_فهرس": "mir_eval.segment.rand_index",
    "مير_إيفال_سيجمينت_فاليدات_باونداري": "mir_eval.segment.validate_boundary",
    "مير_إيفال_سيجمينت_فاليدات_ستروكتور": "mir_eval.segment.validate_structure",
    "مير_إيفال_سيجمينت_فميسور": "mir_eval.segment.vmeasure",
    "مير_إيفال_سيجمينت_موتوال_ينفورماتيون": "mir_eval.segment.mutual_information",
    "مير_إيفال_سيجمينت_نك": "mir_eval.segment.nce",
    "مير_إيفال_سيجمينت_يفالوات": "mir_eval.segment.evaluate",
    "مير_إيفال_مفتاح_فاليدات": "mir_eval.key.validate",
    "مير_إيفال_مفتاح_فاليدات_مفتاح": "mir_eval.key.validate_key",
    "مير_إيفال_مفتاح_قسّم_مفتاح_نص": "mir_eval.key.split_key_string",
    "مير_إيفال_مفتاح_ويغتيد_سكور": "mir_eval.key.weighted_score",
    "مير_إيفال_مفتاح_يفالوات": "mir_eval.key.evaluate",
    "مير_إيفال_مولتيبيتش_ريسامبل_مولتيبيتش": "mir_eval.multipitch.resample_multipitch",
    "مير_إيفال_مولتيبيتش_فاليدات": "mir_eval.multipitch.validate",
    "مير_إيفال_مولتيبيتش_فريكوينسيس_إلى_ميدي": "mir_eval.multipitch.frequencies_to_midi",
    "مير_إيفال_مولتيبيتش_كومبوت_اكوراسي": "mir_eval.multipitch.compute_accuracy",
    "مير_إيفال_مولتيبيتش_كومبوت_نوم_صحيح_بوسيتيفيس": "mir_eval.multipitch.compute_num_true_positives",
    "مير_إيفال_مولتيبيتش_كومبوت_نوم_فريقس": "mir_eval.multipitch.compute_num_freqs",
    "مير_إيفال_مولتيبيتش_كومبوت_ير_سكور": "mir_eval.multipitch.compute_err_score",
    "مير_إيفال_مولتيبيتش_ميتريكس": "mir_eval.multipitch.metrics",
    "مير_إيفال_مولتيبيتش_ميدي_إلى_تشروما": "mir_eval.multipitch.midi_to_chroma",
    "مير_إيفال_مولتيبيتش_يفالوات": "mir_eval.multipitch.evaluate",
    "مير_إيفال_ميلودي_إلى_سينت_فويسينج": "mir_eval.melody.to_cent_voicing",
    "مير_إيفال_ميلودي_راو_بيتش_اكوراسي": "mir_eval.melody.raw_pitch_accuracy",
    "مير_إيفال_ميلودي_راو_تشروما_اكوراسي": "mir_eval.melody.raw_chroma_accuracy",
    "مير_إيفال_ميلودي_ريسامبل_ميلودي_سيريس": "mir_eval.melody.resample_melody_series",
    "مير_إيفال_ميلودي_فاليدات": "mir_eval.melody.validate",
    "مير_إيفال_ميلودي_فاليدات_فويسينج": "mir_eval.melody.validate_voicing",
    "مير_إيفال_ميلودي_فريق_إلى_فويسينج": "mir_eval.melody.freq_to_voicing",
    "مير_إيفال_ميلودي_فويسينج_خطأ_الارم": "mir_eval.melody.voicing_false_alarm",
    "مير_إيفال_ميلودي_فويسينج_ريكال": "mir_eval.melody.voicing_recall",
    "مير_إيفال_ميلودي_فويسينج_ميسوريس": "mir_eval.melody.voicing_measures",
    "مير_إيفال_ميلودي_كونستانت_هوب_تيميباس": "mir_eval.melody.constant_hop_timebase",
    "مير_إيفال_ميلودي_هز_2_سينتس": "mir_eval.melody.hz2cents",
    "مير_إيفال_ميلودي_وفيرال_اكوراسي": "mir_eval.melody.overall_accuracy",
    "مير_إيفال_ميلودي_يفالوات": "mir_eval.melody.evaluate",
    "مير_إيفال_هيرارتشي_تميسور": "mir_eval.hierarchy.tmeasure",
    "مير_إيفال_هيرارتشي_فاليدات_هير_ينتيرفالس": "mir_eval.hierarchy.validate_hier_intervals",
    "مير_إيفال_هيرارتشي_لميسور": "mir_eval.hierarchy.lmeasure",
    "مير_إيفال_هيرارتشي_يفالوات": "mir_eval.hierarchy.evaluate",
    "مير_إيفال_وتيل_ادجوست_يفينتس": "mir_eval.util.adjust_events",
    "مير_إيفال_وتيل_ادجوست_ينتيرفالس": "mir_eval.util.adjust_intervals",
    "مير_إيفال_وتيل_باونداريس_إلى_ينتيرفالس": "mir_eval.util.boundaries_to_intervals",
    "مير_إيفال_وتيل_جينيرات_لابيلس": "mir_eval.util.generate_labels",
    "مير_إيفال_وتيل_ديبريكاتيد": "mir_eval.util.deprecated",
    "مير_إيفال_وتيل_رتّب_لابيليد_ينتيرفالس": "mir_eval.util.sort_labeled_intervals",
    "مير_إيفال_وتيل_صفّي_كوارجس": "mir_eval.util.filter_kwargs",
    "مير_إيفال_وتيل_طابق_يفينتس": "mir_eval.util.match_events",
    "مير_إيفال_وتيل_ف_ميسور": "mir_eval.util.f_measure",
    "مير_إيفال_وتيل_فاليدات_فريكوينسيس": "mir_eval.util.validate_frequencies",
    "مير_إيفال_وتيل_فاليدات_يفينتس": "mir_eval.util.validate_events",
    "مير_إيفال_وتيل_فاليدات_ينتيرفالس": "mir_eval.util.validate_intervals",
    "مير_إيفال_وتيل_فهرس_لابيلس": "mir_eval.util.index_labels",
    "مير_إيفال_وتيل_ميدي_إلى_هز": "mir_eval.util.midi_to_hz",
    "مير_إيفال_وتيل_ميرج_لابيليد_ينتيرفالس": "mir_eval.util.merge_labeled_intervals",
    "مير_إيفال_وتيل_هز_إلى_ميدي": "mir_eval.util.hz_to_midi",
    "مير_إيفال_وتيل_يملك_كوارجس": "mir_eval.util.has_kwargs",
    "مير_إيفال_وتيل_ينتيربولات_ينتيرفالس": "mir_eval.util.interpolate_intervals",
    "مير_إيفال_وتيل_ينتيرسيكت_فيليس": "mir_eval.util.intersect_files",
    "مير_إيفال_وتيل_ينتيرفالس_إلى_باونداريس": "mir_eval.util.intervals_to_boundaries",
    "مير_إيفال_وتيل_ينتيرفالس_إلى_دوراتيونس": "mir_eval.util.intervals_to_durations",
    "مير_إيفال_وتيل_ينتيرفالس_إلى_سامبليس": "mir_eval.util.intervals_to_samples",
    "مير_إيفال_ونسيت_ف_ميسور": "mir_eval.onset.f_measure",
    "مير_إيفال_ونسيت_فاليدات": "mir_eval.onset.validate",
    "مير_إيفال_ونسيت_يفالوات": "mir_eval.onset.evaluate",
    "مير_إيفال_يو_حمّل_باتيرنس": "mir_eval.io.load_patterns",
    "مير_إيفال_يو_حمّل_تيمبو": "mir_eval.io.load_tempo",
    "مير_إيفال_يو_حمّل_ديليميتيد": "mir_eval.io.load_delimited",
    "مير_إيفال_يو_حمّل_راجيد_وقت_سيريس": "mir_eval.io.load_ragged_time_series",
    "مير_إيفال_يو_حمّل_فالويد_ينتيرفالس": "mir_eval.io.load_valued_intervals",
    "مير_إيفال_يو_حمّل_لابيليد_يفينتس": "mir_eval.io.load_labeled_events",
    "مير_إيفال_يو_حمّل_لابيليد_ينتيرفالس": "mir_eval.io.load_labeled_intervals",
    "مير_إيفال_يو_حمّل_مفتاح": "mir_eval.io.load_key",
    "مير_إيفال_يو_حمّل_واف": "mir_eval.io.load_wav",
    "مير_إيفال_يو_حمّل_وقت_سيريس": "mir_eval.io.load_time_series",
    "مير_إيفال_يو_حمّل_يفينتس": "mir_eval.io.load_events",
    "مير_إيفال_يو_حمّل_ينتيرفالس": "mir_eval.io.load_intervals",
}

MIR_EVAL_CONSTS = {
    "مير_إيفال_بيت_MAX_TIME": "mir_eval.beat.MAX_TIME",
    "مير_إيفال_ترانسكريبتيون_N_ديسيمالس": "mir_eval.transcription.N_DECIMALS",
    "مير_إيفال_تشورد_NO_CHORD": "mir_eval.chord.NO_CHORD",
    "مير_إيفال_تشورد_X_CHORD": "mir_eval.chord.X_CHORD",
    "مير_إيفال_تشورد_بيتماب_طول": "mir_eval.chord.BITMAP_LENGTH",
    "مير_إيفال_سيباراتيون_MAX_ساورسيس": "mir_eval.separation.MAX_SOURCES",
    "مير_إيفال_مولتيبيتش_MAX_FREQ": "mir_eval.multipitch.MAX_FREQ",
    "مير_إيفال_مولتيبيتش_MAX_TIME": "mir_eval.multipitch.MAX_TIME",
    "مير_إيفال_مولتيبيتش_MIN_FREQ": "mir_eval.multipitch.MIN_FREQ",
    "مير_إيفال_ونسيت_MAX_TIME": "mir_eval.onset.MAX_TIME",
}

IMPORT_MODULES = ['mir_eval', 'mir_eval.alignment', 'mir_eval.beat', 'mir_eval.chord', 'mir_eval.display', 'mir_eval.hierarchy', 'mir_eval.io', 'mir_eval.key', 'mir_eval.melody', 'mir_eval.multipitch', 'mir_eval.onset', 'mir_eval.pattern', 'mir_eval.segment', 'mir_eval.separation', 'mir_eval.sonify', 'mir_eval.tempo', 'mir_eval.transcription', 'mir_eval.transcription_velocity', 'mir_eval.util']
IMPORT_CHECK = r"(?<![\w.])(?:mir_eval)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MIR_EVAL_HELP = [
    "# mir_eval - تقييم استرجاع الموسيقى",
]

_MIR_EVAL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mir_eval_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MIR_EVAL_CONSTS:
        return MIR_EVAL_CONSTS[word]
    if word in MIR_EVAL_FUNCS:
        return MIR_EVAL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MIR_EVAL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MIR_EVAL_TOKEN.sub(_mir_eval_replace, text)
