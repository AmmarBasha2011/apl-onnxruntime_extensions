"""مولّد تلقائياً — مكتبة onnxruntime_extensions لـ APL.

مكتبة onnxruntime_extensions للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية onnxruntime_extensions، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ONNXRUNTIME_EXTENSIONS_FUNCS = {
    "ونكسرونتيم_يكستينسيونس_ب_ابي_توكينيزير": "onnxruntime_extensions.pp_api.Tokenizer",
    "ونكسرونتيم_يكستينسيونس_ب_ابي_توكينيزير_ابلي_تشات_تيمبلات": "onnxruntime_extensions.pp_api.Tokenizer.apply_chat_template",
    "ونكسرونتيم_يكستينسيونس_ب_ابي_توكينيزير_توكينيز": "onnxruntime_extensions.pp_api.Tokenizer.tokenize",
    "ونكسرونتيم_يكستينسيونس_ب_ابي_توكينيزير_حدّث_خيارات": "onnxruntime_extensions.pp_api.Tokenizer.update_options",
    "ونكسرونتيم_يكستينسيونس_ب_ابي_توكينيزير_ديتوكينيز": "onnxruntime_extensions.pp_api.Tokenizer.detokenize",
    "ونكسرونتيم_يكستينسيونس_ب_ابي_يماج_بروسيسور": "onnxruntime_extensions.pp_api.ImageProcessor",
    "ونكسرونتيم_يكستينسيونس_ب_ابي_يماج_بروسيسور_إلى_نومبي": "onnxruntime_extensions.pp_api.ImageProcessor.to_numpy",
    "ونكسرونتيم_يكستينسيونس_ب_ابي_يماج_بروسيسور_بر_بروسيس": "onnxruntime_extensions.pp_api.ImageProcessor.pre_process",
    "ونكسرونتيم_يكستينسيونس_تولس_أضف_بر_بوست_بروسيسينج_إلى_موديل_NLP_تاسك_نوع": "onnxruntime_extensions.tools.add_pre_post_processing_to_model.NLPTaskType",
    "ونكسرونتيم_يكستينسيونس_تولس_أضف_بر_بوست_بروسيسينج_إلى_موديل_ترانسفورميرس_اند_بيرت": "onnxruntime_extensions.tools.add_pre_post_processing_to_model.transformers_and_bert",
    "ونكسرونتيم_يكستينسيونس_تولس_أضف_بر_بوست_بروسيسينج_إلى_موديل_توكينيزير_نوع": "onnxruntime_extensions.tools.add_pre_post_processing_to_model.TokenizerType",
    "ونكسرونتيم_يكستينسيونس_تولس_أضف_بر_بوست_بروسيسينج_إلى_موديل_سوبيريسولوتيون": "onnxruntime_extensions.tools.add_pre_post_processing_to_model.superresolution",
    "ونكسرونتيم_يكستينسيونس_تولس_أضف_بر_بوست_بروسيسينج_إلى_موديل_موبيلينيت": "onnxruntime_extensions.tools.add_pre_post_processing_to_model.mobilenet",
    "ونكسرونتيم_يكستينسيونس_تولس_أضف_بر_بوست_بروسيسينج_إلى_موديل_موديل_ساورك": "onnxruntime_extensions.tools.add_pre_post_processing_to_model.ModelSource",
    "ونكسرونتيم_يكستينسيونس_تولس_أضف_بر_بوست_بروسيسينج_إلى_موديل_مين": "onnxruntime_extensions.tools.add_pre_post_processing_to_model.main",
    "ونكسرونتيم_يكستينسيونس_تولس_أضف_بر_بوست_بروسيسينج_إلى_موديل_يماجينيت_بريبروسيسينج": "onnxruntime_extensions.tools.add_pre_post_processing_to_model.imagenet_preprocessing",
    "ونكسرونتيم_يكستينسيونس_تولس_أضف_بر_بوست_بروسيسينج_إلى_موديل_يولو_ديتيكتيون": "onnxruntime_extensions.tools.add_pre_post_processing_to_model.yolo_detection",
    "ونكسرونتيم_يكستينسيونس_تولس_أضف_هوجينج_فاك_CLIP_يماج_بروسيسور_إلى_موديل_قاموس_2_كلاس": "onnxruntime_extensions.tools.add_HuggingFace_CLIPImageProcessor_to_model.Dict2Class",
    "ونكسرونتيم_يكستينسيونس_تولس_أضف_هوجينج_فاك_CLIP_يماج_بروسيسور_إلى_موديل_كليب_يماج_بروسيسور": "onnxruntime_extensions.tools.add_HuggingFace_CLIPImageProcessor_to_model.clip_image_processor",
    "ونكسرونتيم_يكستينسيونس_تولس_أضف_هوجينج_فاك_CLIP_يماج_بروسيسور_إلى_موديل_مين": "onnxruntime_extensions.tools.add_HuggingFace_CLIPImageProcessor_to_model.main",
    "ونكسرونتيم_يكستينسيونس_تولس_أضف_هوجينج_فاك_CLIP_يماج_بروسيسور_إلى_موديل_يماج_بروسيسور": "onnxruntime_extensions.tools.add_HuggingFace_CLIPImageProcessor_to_model.image_processor",
    "ونكسرونتيم_يكستينسيونس_تولس_بر_بوست_بروسيسينج_بر_بوست_بروسيسور_بر_بوست_بروسيسور": "onnxruntime_extensions.tools.pre_post_processing.pre_post_processor.PrePostProcessor",
    "ونكسرونتيم_يكستينسيونس_تولس_بر_بوست_بروسيسينج_بر_بوست_بروسيسور_بر_بوست_بروسيسور_أضف_بر_بروسيسينج": "onnxruntime_extensions.tools.pre_post_processing.pre_post_processor.PrePostProcessor.add_pre_processing",
    "ونكسرونتيم_يكستينسيونس_تولس_بر_بوست_بروسيسينج_بر_بوست_بروسيسور_بر_بوست_بروسيسور_أضف_بوست_بروسيسينج": "onnxruntime_extensions.tools.pre_post_processing.pre_post_processor.PrePostProcessor.add_post_processing",
    "ونكسرونتيم_يكستينسيونس_تولس_بر_بوست_بروسيسينج_بر_بوست_بروسيسور_بر_بوست_بروسيسور_شغّل": "onnxruntime_extensions.tools.pre_post_processing.pre_post_processor.PrePostProcessor.run",
    "ونكسرونتيم_يكستينسيونس_تولس_بر_بوست_بروسيسينج_ستيب_ديبوج": "onnxruntime_extensions.tools.pre_post_processing.step.Debug",
    "ونكسرونتيم_يكستينسيونس_تولس_بر_بوست_بروسيسينج_ستيب_ستيب": "onnxruntime_extensions.tools.pre_post_processing.step.Step",
    "ونكسرونتيم_يكستينسيونس_تولس_بر_بوست_بروسيسينج_ستيب_ستيب_ابلي": "onnxruntime_extensions.tools.pre_post_processing.step.Step.apply",
    "ونكسرونتيم_يكستينسيونس_تولس_بر_بوست_بروسيسينج_ستيب_ستيب_كونيكت": "onnxruntime_extensions.tools.pre_post_processing.step.Step.connect",
    "ونكسرونتيم_يكستينسيونس_تولس_بر_بوست_بروسيسينج_ستيبس_جينيرال_ارج_أقصى": "onnxruntime_extensions.tools.pre_post_processing.steps.general.ArgMax",
    "ونكسرونتيم_يكستينسيونس_تولس_بر_بوست_بروسيسينج_ستيبس_جينيرال_اعكس_اكسيس": "onnxruntime_extensions.tools.pre_post_processing.steps.general.ReverseAxis",
    "ونكسرونتيم_يكستينسيونس_تولس_بر_بوست_بروسيسينج_ستيبس_جينيرال_بدّل": "onnxruntime_extensions.tools.pre_post_processing.steps.general.Transpose",
    "ونكسرونتيم_يكستينسيونس_تولس_بر_بوست_بروسيسينج_ستيبس_جينيرال_سكويز": "onnxruntime_extensions.tools.pre_post_processing.steps.general.Squeeze",
    "ونكسرونتيم_يكستينسيونس_تولس_بر_بوست_بروسيسينج_ستيبس_جينيرال_سوفتماكس": "onnxruntime_extensions.tools.pre_post_processing.steps.general.Softmax",
    "ونكسرونتيم_يكستينسيونس_تولس_بر_بوست_بروسيسينج_ستيبس_جينيرال_قسّم": "onnxruntime_extensions.tools.pre_post_processing.steps.general.Split",
    "ونكسرونتيم_يكستينسيونس_تولس_بر_بوست_بروسيسينج_ستيبس_جينيرال_ونسكويز": "onnxruntime_extensions.tools.pre_post_processing.steps.general.Unsqueeze",
    "ونكسرونتيم_يكستينسيونس_تولس_بر_بوست_بروسيسينج_ستيبس_جينيرال_يدينتيتي": "onnxruntime_extensions.tools.pre_post_processing.steps.general.Identity",
    "ونكسرونتيم_يكستينسيونس_تولس_بر_بوست_بروسيسينج_ستيبس_فيسيون_Y_كب_كر_إلى_بيكسيلس": "onnxruntime_extensions.tools.pre_post_processing.steps.vision.YCbCrToPixels",
    "ونكسرونتيم_يكستينسيونس_تولس_بر_بوست_بروسيسينج_ستيبس_فيسيون_بيكسيلس_إلى_Y_كب_كر": "onnxruntime_extensions.tools.pre_post_processing.steps.vision.PixelsToYCbCr",
    "ونكسرونتيم_يكستينسيونس_تولس_بر_بوست_بروسيسينج_ستيبس_فيسيون_تشانيلس_آخر_إلى_تشانيلس_أول": "onnxruntime_extensions.tools.pre_post_processing.steps.vision.ChannelsLastToChannelsFirst",
    "ونكسرونتيم_يكستينسيونس_تولس_بر_بوست_بروسيسينج_ستيبس_فيسيون_دراو_باوندينج_بوكسيس": "onnxruntime_extensions.tools.pre_post_processing.steps.vision.DrawBoundingBoxes",
    "ونكسرونتيم_يكستينسيونس_تولس_بر_بوست_بروسيسينج_ستيبس_فيسيون_ريسيز": "onnxruntime_extensions.tools.pre_post_processing.steps.vision.Resize",
    "ونكسرونتيم_يكستينسيونس_تولس_بر_بوست_بروسيسينج_ستيبس_فيسيون_سكال_NMS_باوندينج_بوكسيس_اند_مفتاح_بوينتس": "onnxruntime_extensions.tools.pre_post_processing.steps.vision.ScaleNMSBoundingBoxesAndKeyPoints",
    "ونكسرونتيم_يكستينسيونس_تولس_بر_بوست_بروسيسينج_ستيبس_فيسيون_سيليكت_بيست_باوندينج_بوكسيس_حسب_NMS": "onnxruntime_extensions.tools.pre_post_processing.steps.vision.SelectBestBoundingBoxesByNMS",
    "ونكسرونتيم_يكستينسيونس_تولس_بر_بوست_بروسيسينج_ستيبس_فيسيون_سينتير_كروب": "onnxruntime_extensions.tools.pre_post_processing.steps.vision.CenterCrop",
    "ونكسرونتيم_يكستينسيونس_تولس_بر_بوست_بروسيسينج_ستيبس_فيسيون_عشري_إلى_يماج_بايتات": "onnxruntime_extensions.tools.pre_post_processing.steps.vision.FloatToImageBytes",
    "ونكسرونتيم_يكستينسيونس_تولس_بر_بوست_بروسيسينج_ستيبس_فيسيون_قسّم_اوت_بوكس_اند_سكور_ويث_كونف": "onnxruntime_extensions.tools.pre_post_processing.steps.vision.SplitOutBoxAndScoreWithConf",
    "ونكسرونتيم_يكستينسيونس_تولس_بر_بوست_بروسيسينج_ستيبس_فيسيون_كونفيرت_BGR_إلى_يماج": "onnxruntime_extensions.tools.pre_post_processing.steps.vision.ConvertBGRToImage",
    "ونكسرونتيم_يكستينسيونس_تولس_بر_بوست_بروسيسينج_ستيبس_فيسيون_كونفيرت_يماج_إلى_BGR": "onnxruntime_extensions.tools.pre_post_processing.steps.vision.ConvertImageToBGR",
    "ونكسرونتيم_يكستينسيونس_تولس_بر_بوست_بروسيسينج_ستيبس_فيسيون_ليتير_بوكس": "onnxruntime_extensions.tools.pre_post_processing.steps.vision.LetterBox",
    "ونكسرونتيم_يكستينسيونس_تولس_بر_بوست_بروسيسينج_ستيبس_فيسيون_نورماليز": "onnxruntime_extensions.tools.pre_post_processing.steps.vision.Normalize",
    "ونكسرونتيم_يكستينسيونس_تولس_بر_بوست_بروسيسينج_ستيبس_فيسيون_يماج_بايتات_إلى_عشري": "onnxruntime_extensions.tools.pre_post_processing.steps.vision.ImageBytesToFloat",
    "ونكسرونتيم_يكستينسيونس_تولس_بر_بوست_بروسيسينج_ستيبس_نلب_بيرت_توكينيزير": "onnxruntime_extensions.tools.pre_post_processing.steps.nlp.BertTokenizer",
    "ونكسرونتيم_يكستينسيونس_تولس_بر_بوست_بروسيسينج_ستيبس_نلب_بيرت_توكينيزير_QA_ديكودير": "onnxruntime_extensions.tools.pre_post_processing.steps.nlp.BertTokenizerQADecoder",
    "ونكسرونتيم_يكستينسيونس_تولس_بر_بوست_بروسيسينج_ستيبس_نلب_توكينيزير_بارام": "onnxruntime_extensions.tools.pre_post_processing.steps.nlp.TokenizerParam",
    "ونكسرونتيم_يكستينسيونس_تولس_بر_بوست_بروسيسينج_ستيبس_نلب_سينتينك_بيك_توكينيزير": "onnxruntime_extensions.tools.pre_post_processing.steps.nlp.SentencePieceTokenizer",
    "ونكسرونتيم_يكستينسيونس_تولس_بر_بوست_بروسيسينج_وتيلس_IO_ينتري_قيمة_بريسيرفير": "onnxruntime_extensions.tools.pre_post_processing.utils.IOEntryValuePreserver",
    "ونكسرونتيم_يكستينسيونس_تولس_بر_بوست_بروسيسينج_وتيلس_إنشاء_كوستوم_وب_تشيكير_كونتيكست": "onnxruntime_extensions.tools.pre_post_processing.utils.create_custom_op_checker_context",
    "ونكسرونتيم_يكستينسيونس_تولس_بر_بوست_بروسيسينج_وتيلس_إنشاء_ناميد_قيمة": "onnxruntime_extensions.tools.pre_post_processing.utils.create_named_value",
    "ونكسرونتيم_يكستينسيونس_تولس_بر_بوست_بروسيسينج_وتيلس_سانيتيز_اوتبوت_ناميس": "onnxruntime_extensions.tools.pre_post_processing.utils.sanitize_output_names",
    "ونكسرونتيم_يكستينسيونس_تولس_بر_بوست_بروسيسينج_وتيلس_يو_طبّق_ينتري": "onnxruntime_extensions.tools.pre_post_processing.utils.IoMapEntry",
    "ونكسرونتيم_يكستينسيونس_كفت_بيتشوان_2_كونفيرتير": "onnxruntime_extensions.cvt.Baichuan2Converter",
    "ونكسرونتيم_يكستينسيونس_كفت_بيتشوان_2_كونفيرتير_بر_توكينيزير": "onnxruntime_extensions.cvt.Baichuan2Converter.pre_tokenizer",
    "ونكسرونتيم_يكستينسيونس_كفت_بيتشوان_2_كونفيرتير_ديكودير": "onnxruntime_extensions.cvt.Baichuan2Converter.decoder",
    "ونكسرونتيم_يكستينسيونس_كفت_بيتشوان_2_كونفيرتير_فوكاب": "onnxruntime_extensions.cvt.Baichuan2Converter.vocab",
    "ونكسرونتيم_يكستينسيونس_كفت_بيتشوان_2_كونفيرتير_نورماليزير": "onnxruntime_extensions.cvt.Baichuan2Converter.normalizer",
    "ونكسرونتيم_يكستينسيونس_كفت_بيتشوان_2_كونفيرتير_ونك_يد": "onnxruntime_extensions.cvt.Baichuan2Converter.unk_id",
    "ونكسرونتيم_يكستينسيونس_كفت_تشات_جلم_كونفيرتير": "onnxruntime_extensions.cvt.ChatGlmConverter",
    "ونكسرونتيم_يكستينسيونس_كفت_تشات_جلم_كونفيرتير_بر_توكينيزير": "onnxruntime_extensions.cvt.ChatGlmConverter.pre_tokenizer",
    "ونكسرونتيم_يكستينسيونس_كفت_تشات_جلم_كونفيرتير_نورماليزير": "onnxruntime_extensions.cvt.ChatGlmConverter.normalizer",
    "ونكسرونتيم_يكستينسيونس_كفت_جين_بروسيسينج_موديلس": "onnxruntime_extensions.cvt.gen_processing_models",
    "ونكسرونتيم_يكستينسيونس_كفت_دونلود_توكينيزير": "onnxruntime_extensions.cvt.download_tokenizer",
    "ونكسرونتيم_يكستينسيونس_كفت_فاليدات_توكينيزير": "onnxruntime_extensions.cvt.validate_tokenizer",
    "ونكسرونتيم_يكستينسيونس_كفت_كونفيرت_توكينيزير": "onnxruntime_extensions.cvt.convert_tokenizer",
    "ونكسرونتيم_يكستينسيونس_كمد_ORT_يكست_كوماندس": "onnxruntime_extensions.cmd.ORTExtCommands",
    "ونكسرونتيم_يكستينسيونس_كمد_ORT_يكست_كوماندس_سيلفتشيك": "onnxruntime_extensions.cmd.ORTExtCommands.selfcheck",
    "ونكسرونتيم_يكستينسيونس_كمد_ORT_يكست_كوماندس_شغّل": "onnxruntime_extensions.cmd.ORTExtCommands.run",
    "ونكسرونتيم_يكستينسيونس_كمد_مين": "onnxruntime_extensions.cmd.main",
    "ونكسرونتيم_يكستينسيونس_وتيل_احذف_ونوسيد_كونستانتس": "onnxruntime_extensions.util.remove_unused_constants",
    "ونكسرونتيم_يكستينسيونس_وتيل_احذف_ونوسيد_ينيتياليزيرس": "onnxruntime_extensions.util.remove_unused_initializers",
    "ونكسرونتيم_يكستينسيونس_وتيل_اقرأ_ملف": "onnxruntime_extensions.util.read_file",
    "ونكسرونتيم_يكستينسيونس_وتيل_جلب_تيست_بيانات_ملف": "onnxruntime_extensions.util.get_test_data_file",
    "ونكسرونتيم_يكستينسيونس_وتيل_كويك_ميرج": "onnxruntime_extensions.util.quick_merge",
    "ونكسرونتيم_يكستينسيونس_وتيل_ميل_فيلتيربانك": "onnxruntime_extensions.util.mel_filterbank",
}

ONNXRUNTIME_EXTENSIONS_CONSTS = {
}

IMPORT_MODULES = ['onnxruntime_extensions', 'onnxruntime_extensions.cmd', 'onnxruntime_extensions.cvt', 'onnxruntime_extensions.pp_api', 'onnxruntime_extensions.tools.add_HuggingFace_CLIPImageProcessor_to_model', 'onnxruntime_extensions.tools.add_pre_post_processing_to_model', 'onnxruntime_extensions.tools.pre_post_processing.pre_post_processor', 'onnxruntime_extensions.tools.pre_post_processing.step', 'onnxruntime_extensions.tools.pre_post_processing.steps.general', 'onnxruntime_extensions.tools.pre_post_processing.steps.nlp', 'onnxruntime_extensions.tools.pre_post_processing.steps.vision', 'onnxruntime_extensions.tools.pre_post_processing.utils', 'onnxruntime_extensions.util']
IMPORT_CHECK = r"(?<![\w.])(?:onnxruntime_extensions)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ONNXRUNTIME_EXTENSIONS_HELP = [
    "# onnxruntime_extensions - مكتبة onnxruntime_extensions للغة APL",
]

_ONNXRUNTIME_EXTENSIONS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _onnxruntime_extensions_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ONNXRUNTIME_EXTENSIONS_CONSTS:
        return ONNXRUNTIME_EXTENSIONS_CONSTS[word]
    if word in ONNXRUNTIME_EXTENSIONS_FUNCS:
        return ONNXRUNTIME_EXTENSIONS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ONNXRUNTIME_EXTENSIONS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ONNXRUNTIME_EXTENSIONS_TOKEN.sub(_onnxruntime_extensions_replace, text)
