# مكتبة onnxruntime_extensions للغة APL

مكتبة onnxruntime_extensions للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `onnxruntime_extensions`.

## التثبيت

```
عمار مكتبة تحميل onnxruntime_extensions
```

أو من داخل مشروعك:

```apl
استورد onnxruntime_extensions
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `onnxruntime_extensions`، فلازم تكون متسطبة:

```
pip install onnxruntime_extensions
```

## الكلمات اللي بتضيفها

**84 عنصراً عربياً** (الدوال: 84، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ونكسرونتيم_يكستينسيونس_ب_ابي_توكينيزير` | `onnxruntime_extensions.pp_api.Tokenizer` | دالة |
| `ونكسرونتيم_يكستينسيونس_ب_ابي_توكينيزير_ابلي_تشات_تيمبلات` | `onnxruntime_extensions.pp_api.Tokenizer.apply_chat_template` | دالة |
| `ونكسرونتيم_يكستينسيونس_ب_ابي_توكينيزير_توكينيز` | `onnxruntime_extensions.pp_api.Tokenizer.tokenize` | دالة |
| `ونكسرونتيم_يكستينسيونس_ب_ابي_توكينيزير_حدّث_خيارات` | `onnxruntime_extensions.pp_api.Tokenizer.update_options` | دالة |
| `ونكسرونتيم_يكستينسيونس_ب_ابي_توكينيزير_ديتوكينيز` | `onnxruntime_extensions.pp_api.Tokenizer.detokenize` | دالة |
| `ونكسرونتيم_يكستينسيونس_ب_ابي_يماج_بروسيسور` | `onnxruntime_extensions.pp_api.ImageProcessor` | دالة |
| `ونكسرونتيم_يكستينسيونس_ب_ابي_يماج_بروسيسور_إلى_نومبي` | `onnxruntime_extensions.pp_api.ImageProcessor.to_numpy` | دالة |
| `ونكسرونتيم_يكستينسيونس_ب_ابي_يماج_بروسيسور_بر_بروسيس` | `onnxruntime_extensions.pp_api.ImageProcessor.pre_process` | دالة |
| `ونكسرونتيم_يكستينسيونس_تولس_أضف_بر_بوست_بروسيسينج_إلى_موديل_NLP_تاسك_نوع` | `onnxruntime_extensions.tools.add_pre_post_processing_to_model.NLPTaskType` | دالة |
| `ونكسرونتيم_يكستينسيونس_تولس_أضف_بر_بوست_بروسيسينج_إلى_موديل_ترانسفورميرس_اند_بيرت` | `onnxruntime_extensions.tools.add_pre_post_processing_to_model.transformers_and_bert` | دالة |
| `ونكسرونتيم_يكستينسيونس_تولس_أضف_بر_بوست_بروسيسينج_إلى_موديل_توكينيزير_نوع` | `onnxruntime_extensions.tools.add_pre_post_processing_to_model.TokenizerType` | دالة |
| `ونكسرونتيم_يكستينسيونس_تولس_أضف_بر_بوست_بروسيسينج_إلى_موديل_سوبيريسولوتيون` | `onnxruntime_extensions.tools.add_pre_post_processing_to_model.superresolution` | دالة |
| `ونكسرونتيم_يكستينسيونس_تولس_أضف_بر_بوست_بروسيسينج_إلى_موديل_موبيلينيت` | `onnxruntime_extensions.tools.add_pre_post_processing_to_model.mobilenet` | دالة |
| `ونكسرونتيم_يكستينسيونس_تولس_أضف_بر_بوست_بروسيسينج_إلى_موديل_موديل_ساورك` | `onnxruntime_extensions.tools.add_pre_post_processing_to_model.ModelSource` | دالة |
| `ونكسرونتيم_يكستينسيونس_تولس_أضف_بر_بوست_بروسيسينج_إلى_موديل_مين` | `onnxruntime_extensions.tools.add_pre_post_processing_to_model.main` | دالة |
| `ونكسرونتيم_يكستينسيونس_تولس_أضف_بر_بوست_بروسيسينج_إلى_موديل_يماجينيت_بريبروسيسينج` | `onnxruntime_extensions.tools.add_pre_post_processing_to_model.imagenet_preprocessing` | دالة |
| `ونكسرونتيم_يكستينسيونس_تولس_أضف_بر_بوست_بروسيسينج_إلى_موديل_يولو_ديتيكتيون` | `onnxruntime_extensions.tools.add_pre_post_processing_to_model.yolo_detection` | دالة |
| `ونكسرونتيم_يكستينسيونس_تولس_أضف_هوجينج_فاك_CLIP_يماج_بروسيسور_إلى_موديل_قاموس_2_كلاس` | `onnxruntime_extensions.tools.add_HuggingFace_CLIPImageProcessor_to_model.Dict2Class` | دالة |
| `ونكسرونتيم_يكستينسيونس_تولس_أضف_هوجينج_فاك_CLIP_يماج_بروسيسور_إلى_موديل_كليب_يماج_بروسيسور` | `onnxruntime_extensions.tools.add_HuggingFace_CLIPImageProcessor_to_model.clip_image_processor` | دالة |
| `ونكسرونتيم_يكستينسيونس_تولس_أضف_هوجينج_فاك_CLIP_يماج_بروسيسور_إلى_موديل_مين` | `onnxruntime_extensions.tools.add_HuggingFace_CLIPImageProcessor_to_model.main` | دالة |
| `ونكسرونتيم_يكستينسيونس_تولس_أضف_هوجينج_فاك_CLIP_يماج_بروسيسور_إلى_موديل_يماج_بروسيسور` | `onnxruntime_extensions.tools.add_HuggingFace_CLIPImageProcessor_to_model.image_processor` | دالة |
| `ونكسرونتيم_يكستينسيونس_تولس_بر_بوست_بروسيسينج_بر_بوست_بروسيسور_بر_بوست_بروسيسور` | `onnxruntime_extensions.tools.pre_post_processing.pre_post_processor.PrePostProcessor` | دالة |
| `ونكسرونتيم_يكستينسيونس_تولس_بر_بوست_بروسيسينج_بر_بوست_بروسيسور_بر_بوست_بروسيسور_أضف_بر_بروسيسينج` | `onnxruntime_extensions.tools.pre_post_processing.pre_post_processor.PrePostProcessor.add_pre_processing` | دالة |
| `ونكسرونتيم_يكستينسيونس_تولس_بر_بوست_بروسيسينج_بر_بوست_بروسيسور_بر_بوست_بروسيسور_أضف_بوست_بروسيسينج` | `onnxruntime_extensions.tools.pre_post_processing.pre_post_processor.PrePostProcessor.add_post_processing` | دالة |
| `ونكسرونتيم_يكستينسيونس_تولس_بر_بوست_بروسيسينج_بر_بوست_بروسيسور_بر_بوست_بروسيسور_شغّل` | `onnxruntime_extensions.tools.pre_post_processing.pre_post_processor.PrePostProcessor.run` | دالة |
| `ونكسرونتيم_يكستينسيونس_تولس_بر_بوست_بروسيسينج_ستيب_ديبوج` | `onnxruntime_extensions.tools.pre_post_processing.step.Debug` | دالة |
| `ونكسرونتيم_يكستينسيونس_تولس_بر_بوست_بروسيسينج_ستيب_ستيب` | `onnxruntime_extensions.tools.pre_post_processing.step.Step` | دالة |
| `ونكسرونتيم_يكستينسيونس_تولس_بر_بوست_بروسيسينج_ستيب_ستيب_ابلي` | `onnxruntime_extensions.tools.pre_post_processing.step.Step.apply` | دالة |
| `ونكسرونتيم_يكستينسيونس_تولس_بر_بوست_بروسيسينج_ستيب_ستيب_كونيكت` | `onnxruntime_extensions.tools.pre_post_processing.step.Step.connect` | دالة |
| `ونكسرونتيم_يكستينسيونس_تولس_بر_بوست_بروسيسينج_ستيبس_جينيرال_ارج_أقصى` | `onnxruntime_extensions.tools.pre_post_processing.steps.general.ArgMax` | دالة |
| `ونكسرونتيم_يكستينسيونس_تولس_بر_بوست_بروسيسينج_ستيبس_جينيرال_اعكس_اكسيس` | `onnxruntime_extensions.tools.pre_post_processing.steps.general.ReverseAxis` | دالة |
| `ونكسرونتيم_يكستينسيونس_تولس_بر_بوست_بروسيسينج_ستيبس_جينيرال_بدّل` | `onnxruntime_extensions.tools.pre_post_processing.steps.general.Transpose` | دالة |
| `ونكسرونتيم_يكستينسيونس_تولس_بر_بوست_بروسيسينج_ستيبس_جينيرال_سكويز` | `onnxruntime_extensions.tools.pre_post_processing.steps.general.Squeeze` | دالة |
| `ونكسرونتيم_يكستينسيونس_تولس_بر_بوست_بروسيسينج_ستيبس_جينيرال_سوفتماكس` | `onnxruntime_extensions.tools.pre_post_processing.steps.general.Softmax` | دالة |
| `ونكسرونتيم_يكستينسيونس_تولس_بر_بوست_بروسيسينج_ستيبس_جينيرال_قسّم` | `onnxruntime_extensions.tools.pre_post_processing.steps.general.Split` | دالة |
| `ونكسرونتيم_يكستينسيونس_تولس_بر_بوست_بروسيسينج_ستيبس_جينيرال_ونسكويز` | `onnxruntime_extensions.tools.pre_post_processing.steps.general.Unsqueeze` | دالة |
| `ونكسرونتيم_يكستينسيونس_تولس_بر_بوست_بروسيسينج_ستيبس_جينيرال_يدينتيتي` | `onnxruntime_extensions.tools.pre_post_processing.steps.general.Identity` | دالة |
| `ونكسرونتيم_يكستينسيونس_تولس_بر_بوست_بروسيسينج_ستيبس_فيسيون_Y_كب_كر_إلى_بيكسيلس` | `onnxruntime_extensions.tools.pre_post_processing.steps.vision.YCbCrToPixels` | دالة |
| `ونكسرونتيم_يكستينسيونس_تولس_بر_بوست_بروسيسينج_ستيبس_فيسيون_بيكسيلس_إلى_Y_كب_كر` | `onnxruntime_extensions.tools.pre_post_processing.steps.vision.PixelsToYCbCr` | دالة |
| `ونكسرونتيم_يكستينسيونس_تولس_بر_بوست_بروسيسينج_ستيبس_فيسيون_تشانيلس_آخر_إلى_تشانيلس_أول` | `onnxruntime_extensions.tools.pre_post_processing.steps.vision.ChannelsLastToChannelsFirst` | دالة |
| `ونكسرونتيم_يكستينسيونس_تولس_بر_بوست_بروسيسينج_ستيبس_فيسيون_دراو_باوندينج_بوكسيس` | `onnxruntime_extensions.tools.pre_post_processing.steps.vision.DrawBoundingBoxes` | دالة |
| `ونكسرونتيم_يكستينسيونس_تولس_بر_بوست_بروسيسينج_ستيبس_فيسيون_ريسيز` | `onnxruntime_extensions.tools.pre_post_processing.steps.vision.Resize` | دالة |
| `ونكسرونتيم_يكستينسيونس_تولس_بر_بوست_بروسيسينج_ستيبس_فيسيون_سكال_NMS_باوندينج_بوكسيس_اند_مفتاح_بوينتس` | `onnxruntime_extensions.tools.pre_post_processing.steps.vision.ScaleNMSBoundingBoxesAndKeyPoints` | دالة |
| `ونكسرونتيم_يكستينسيونس_تولس_بر_بوست_بروسيسينج_ستيبس_فيسيون_سيليكت_بيست_باوندينج_بوكسيس_حسب_NMS` | `onnxruntime_extensions.tools.pre_post_processing.steps.vision.SelectBestBoundingBoxesByNMS` | دالة |
| `ونكسرونتيم_يكستينسيونس_تولس_بر_بوست_بروسيسينج_ستيبس_فيسيون_سينتير_كروب` | `onnxruntime_extensions.tools.pre_post_processing.steps.vision.CenterCrop` | دالة |
| `ونكسرونتيم_يكستينسيونس_تولس_بر_بوست_بروسيسينج_ستيبس_فيسيون_عشري_إلى_يماج_بايتات` | `onnxruntime_extensions.tools.pre_post_processing.steps.vision.FloatToImageBytes` | دالة |
| `ونكسرونتيم_يكستينسيونس_تولس_بر_بوست_بروسيسينج_ستيبس_فيسيون_قسّم_اوت_بوكس_اند_سكور_ويث_كونف` | `onnxruntime_extensions.tools.pre_post_processing.steps.vision.SplitOutBoxAndScoreWithConf` | دالة |
| `ونكسرونتيم_يكستينسيونس_تولس_بر_بوست_بروسيسينج_ستيبس_فيسيون_كونفيرت_BGR_إلى_يماج` | `onnxruntime_extensions.tools.pre_post_processing.steps.vision.ConvertBGRToImage` | دالة |
| `ونكسرونتيم_يكستينسيونس_تولس_بر_بوست_بروسيسينج_ستيبس_فيسيون_كونفيرت_يماج_إلى_BGR` | `onnxruntime_extensions.tools.pre_post_processing.steps.vision.ConvertImageToBGR` | دالة |
| `ونكسرونتيم_يكستينسيونس_تولس_بر_بوست_بروسيسينج_ستيبس_فيسيون_ليتير_بوكس` | `onnxruntime_extensions.tools.pre_post_processing.steps.vision.LetterBox` | دالة |
| `ونكسرونتيم_يكستينسيونس_تولس_بر_بوست_بروسيسينج_ستيبس_فيسيون_نورماليز` | `onnxruntime_extensions.tools.pre_post_processing.steps.vision.Normalize` | دالة |
| `ونكسرونتيم_يكستينسيونس_تولس_بر_بوست_بروسيسينج_ستيبس_فيسيون_يماج_بايتات_إلى_عشري` | `onnxruntime_extensions.tools.pre_post_processing.steps.vision.ImageBytesToFloat` | دالة |
| `ونكسرونتيم_يكستينسيونس_تولس_بر_بوست_بروسيسينج_ستيبس_نلب_بيرت_توكينيزير` | `onnxruntime_extensions.tools.pre_post_processing.steps.nlp.BertTokenizer` | دالة |
| `ونكسرونتيم_يكستينسيونس_تولس_بر_بوست_بروسيسينج_ستيبس_نلب_بيرت_توكينيزير_QA_ديكودير` | `onnxruntime_extensions.tools.pre_post_processing.steps.nlp.BertTokenizerQADecoder` | دالة |
| `ونكسرونتيم_يكستينسيونس_تولس_بر_بوست_بروسيسينج_ستيبس_نلب_توكينيزير_بارام` | `onnxruntime_extensions.tools.pre_post_processing.steps.nlp.TokenizerParam` | دالة |
| `ونكسرونتيم_يكستينسيونس_تولس_بر_بوست_بروسيسينج_ستيبس_نلب_سينتينك_بيك_توكينيزير` | `onnxruntime_extensions.tools.pre_post_processing.steps.nlp.SentencePieceTokenizer` | دالة |
| `ونكسرونتيم_يكستينسيونس_تولس_بر_بوست_بروسيسينج_وتيلس_IO_ينتري_قيمة_بريسيرفير` | `onnxruntime_extensions.tools.pre_post_processing.utils.IOEntryValuePreserver` | دالة |
| `ونكسرونتيم_يكستينسيونس_تولس_بر_بوست_بروسيسينج_وتيلس_إنشاء_كوستوم_وب_تشيكير_كونتيكست` | `onnxruntime_extensions.tools.pre_post_processing.utils.create_custom_op_checker_context` | دالة |
| `ونكسرونتيم_يكستينسيونس_تولس_بر_بوست_بروسيسينج_وتيلس_إنشاء_ناميد_قيمة` | `onnxruntime_extensions.tools.pre_post_processing.utils.create_named_value` | دالة |
| `ونكسرونتيم_يكستينسيونس_تولس_بر_بوست_بروسيسينج_وتيلس_سانيتيز_اوتبوت_ناميس` | `onnxruntime_extensions.tools.pre_post_processing.utils.sanitize_output_names` | دالة |
| `ونكسرونتيم_يكستينسيونس_تولس_بر_بوست_بروسيسينج_وتيلس_يو_طبّق_ينتري` | `onnxruntime_extensions.tools.pre_post_processing.utils.IoMapEntry` | دالة |
| `ونكسرونتيم_يكستينسيونس_كفت_بيتشوان_2_كونفيرتير` | `onnxruntime_extensions.cvt.Baichuan2Converter` | دالة |
| `ونكسرونتيم_يكستينسيونس_كفت_بيتشوان_2_كونفيرتير_بر_توكينيزير` | `onnxruntime_extensions.cvt.Baichuan2Converter.pre_tokenizer` | دالة |
| `ونكسرونتيم_يكستينسيونس_كفت_بيتشوان_2_كونفيرتير_ديكودير` | `onnxruntime_extensions.cvt.Baichuan2Converter.decoder` | دالة |
| `ونكسرونتيم_يكستينسيونس_كفت_بيتشوان_2_كونفيرتير_فوكاب` | `onnxruntime_extensions.cvt.Baichuan2Converter.vocab` | دالة |
| `ونكسرونتيم_يكستينسيونس_كفت_بيتشوان_2_كونفيرتير_نورماليزير` | `onnxruntime_extensions.cvt.Baichuan2Converter.normalizer` | دالة |
| `ونكسرونتيم_يكستينسيونس_كفت_بيتشوان_2_كونفيرتير_ونك_يد` | `onnxruntime_extensions.cvt.Baichuan2Converter.unk_id` | دالة |
| `ونكسرونتيم_يكستينسيونس_كفت_تشات_جلم_كونفيرتير` | `onnxruntime_extensions.cvt.ChatGlmConverter` | دالة |
| `ونكسرونتيم_يكستينسيونس_كفت_تشات_جلم_كونفيرتير_بر_توكينيزير` | `onnxruntime_extensions.cvt.ChatGlmConverter.pre_tokenizer` | دالة |
| `ونكسرونتيم_يكستينسيونس_كفت_تشات_جلم_كونفيرتير_نورماليزير` | `onnxruntime_extensions.cvt.ChatGlmConverter.normalizer` | دالة |
| `ونكسرونتيم_يكستينسيونس_كفت_جين_بروسيسينج_موديلس` | `onnxruntime_extensions.cvt.gen_processing_models` | دالة |
| `ونكسرونتيم_يكستينسيونس_كفت_دونلود_توكينيزير` | `onnxruntime_extensions.cvt.download_tokenizer` | دالة |
| `ونكسرونتيم_يكستينسيونس_كفت_فاليدات_توكينيزير` | `onnxruntime_extensions.cvt.validate_tokenizer` | دالة |
| `ونكسرونتيم_يكستينسيونس_كفت_كونفيرت_توكينيزير` | `onnxruntime_extensions.cvt.convert_tokenizer` | دالة |
| `ونكسرونتيم_يكستينسيونس_كمد_ORT_يكست_كوماندس` | `onnxruntime_extensions.cmd.ORTExtCommands` | دالة |
| `ونكسرونتيم_يكستينسيونس_كمد_ORT_يكست_كوماندس_سيلفتشيك` | `onnxruntime_extensions.cmd.ORTExtCommands.selfcheck` | دالة |
| `ونكسرونتيم_يكستينسيونس_كمد_ORT_يكست_كوماندس_شغّل` | `onnxruntime_extensions.cmd.ORTExtCommands.run` | دالة |
| `ونكسرونتيم_يكستينسيونس_كمد_مين` | `onnxruntime_extensions.cmd.main` | دالة |
| `ونكسرونتيم_يكستينسيونس_وتيل_احذف_ونوسيد_كونستانتس` | `onnxruntime_extensions.util.remove_unused_constants` | دالة |
| `ونكسرونتيم_يكستينسيونس_وتيل_احذف_ونوسيد_ينيتياليزيرس` | `onnxruntime_extensions.util.remove_unused_initializers` | دالة |
| `ونكسرونتيم_يكستينسيونس_وتيل_اقرأ_ملف` | `onnxruntime_extensions.util.read_file` | دالة |
| `ونكسرونتيم_يكستينسيونس_وتيل_جلب_تيست_بيانات_ملف` | `onnxruntime_extensions.util.get_test_data_file` | دالة |
| `ونكسرونتيم_يكستينسيونس_وتيل_كويك_ميرج` | `onnxruntime_extensions.util.quick_merge` | دالة |
| `ونكسرونتيم_يكستينسيونس_وتيل_ميل_فيلتيربانك` | `onnxruntime_extensions.util.mel_filterbank` | دالة |
