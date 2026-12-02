"""مولّد تلقائياً — مكتبة ipywidgets لـ APL.

عناصر تفاعلية للدفاتر.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ipywidgets، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

IPYWIDGETS_FUNCS = {
    "آي_بي_ويدجتس_حمّل_يبيثون_يكستينسيون": "ipywidgets.load_ipython_extension",
    "آي_بي_ويدجتس_ريجيستير_كوم_تارجيت": "ipywidgets.register_comm_target",
    "آي_بي_ويدجتس_كوم_إنشاء_كوم": "ipywidgets.comm.create_comm",
    "آي_بي_ويدجتس_كوم_جلب_كوم_ماناجير": "ipywidgets.comm.get_comm_manager",
    "آي_بي_ويدجتس_كوم_ريكويريس_يبيكيرنيل_شيم": "ipywidgets.comm.requires_ipykernel_shim",
    "آي_بي_ويدجتس_ويدجيتس_تريت_أنواع_C_بيت_ميموري_عرض": "ipywidgets.widgets.trait_types.CByteMemoryView",
    "آي_بي_ويدجتس_ويدجيتس_تريت_أنواع_C_بيت_ميموري_عرض_فاليدات": "ipywidgets.widgets.trait_types.CByteMemoryView.validate",
    "آي_بي_ويدجتس_ويدجيتس_تريت_أنواع_بايتات_فروم_جسون": "ipywidgets.widgets.trait_types.bytes_from_json",
    "آي_بي_ويدجتس_ويدجيتس_تريت_أنواع_بيت_ميموري_عرض": "ipywidgets.widgets.trait_types.ByteMemoryView",
    "آي_بي_ويدجتس_ويدجيتس_تريت_أنواع_بيت_ميموري_عرض_افتراضي_قيمة_ريبر": "ipywidgets.widgets.trait_types.ByteMemoryView.default_value_repr",
    "آي_بي_ويدجتس_ويدجيتس_تريت_أنواع_بيت_ميموري_عرض_فاليدات": "ipywidgets.widgets.trait_types.ByteMemoryView.validate",
    "آي_بي_ويدجتس_ويدجيتس_تريت_أنواع_تاريخ": "ipywidgets.widgets.trait_types.Date",
    "آي_بي_ويدجتس_ويدجيتس_تريت_أنواع_تاريخ_إلى_جسون": "ipywidgets.widgets.trait_types.date_to_json",
    "آي_بي_ويدجتس_ويدجيتس_تريت_أنواع_تاريخ_فروم_جسون": "ipywidgets.widgets.trait_types.date_from_json",
    "آي_بي_ويدجتس_ويدجيتس_تريت_أنواع_تاريخ_ووقت": "ipywidgets.widgets.trait_types.Datetime",
    "آي_بي_ويدجتس_ويدجيتس_تريت_أنواع_تاريخ_ووقت_إلى_جسون": "ipywidgets.widgets.trait_types.datetime_to_json",
    "آي_بي_ويدجتس_ويدجيتس_تريت_أنواع_تاريخ_ووقت_فروم_جسون": "ipywidgets.widgets.trait_types.datetime_from_json",
    "آي_بي_ويدجتس_ويدجيتس_تريت_أنواع_تيبيد_صف": "ipywidgets.widgets.trait_types.TypedTuple",
    "آي_بي_ويدجتس_ويدجيتس_تريت_أنواع_رقم_فورمات": "ipywidgets.widgets.trait_types.NumberFormat",
    "آي_بي_ويدجتس_ويدجيتس_تريت_أنواع_رقم_فورمات_فاليدات": "ipywidgets.widgets.trait_types.NumberFormat.validate",
    "آي_بي_ويدجتس_ويدجيتس_تريت_أنواع_كولور": "ipywidgets.widgets.trait_types.Color",
    "آي_بي_ويدجتس_ويدجيتس_تريت_أنواع_كولور_فاليدات": "ipywidgets.widgets.trait_types.Color.validate",
    "آي_بي_ويدجتس_ويدجيتس_تريت_أنواع_نيف_إلى_جسون": "ipywidgets.widgets.trait_types.naive_to_json",
    "آي_بي_ويدجتس_ويدجيتس_تريت_أنواع_نيف_فروم_جسون": "ipywidgets.widgets.trait_types.naive_from_json",
    "آي_بي_ويدجتس_ويدجيتس_تريت_أنواع_وقت": "ipywidgets.widgets.trait_types.Time",
    "آي_بي_ويدجتس_ويدجيتس_تريت_أنواع_وقت_إلى_جسون": "ipywidgets.widgets.trait_types.time_to_json",
    "آي_بي_ويدجتس_ويدجيتس_تريت_أنواع_وقت_فروم_جسون": "ipywidgets.widgets.trait_types.time_from_json",
    "آي_بي_ويدجتس_ويدجيتس_تريت_أنواع_ينستانك_قاموس": "ipywidgets.widgets.trait_types.InstanceDict",
    "آي_بي_ويدجتس_ويدجيتس_تريت_أنواع_ينستانك_قاموس_فاليدات": "ipywidgets.widgets.trait_types.InstanceDict.validate",
    "آي_بي_ويدجتس_ويدجيتس_تريت_أنواع_ينستانك_قاموس_ماك_ديناميك_افتراضي": "ipywidgets.widgets.trait_types.InstanceDict.make_dynamic_default",
    "آي_بي_ويدجتس_ويدجيتس_دوكوتيلس_دوك_سوبست": "ipywidgets.widgets.docutils.doc_subst",
    "آي_بي_ويدجتس_ويدجيتس_دومويدجيت_DOM_ويدجيت": "ipywidgets.widgets.domwidget.DOMWidget",
    "آي_بي_ويدجتس_ويدجيتس_دومويدجيت_DOM_ويدجيت_أضف_كلاس": "ipywidgets.widgets.domwidget.DOMWidget.add_class",
    "آي_بي_ويدجتس_ويدجيتس_دومويدجيت_DOM_ويدجيت_احذف_كلاس": "ipywidgets.widgets.domwidget.DOMWidget.remove_class",
    "آي_بي_ويدجتس_ويدجيتس_دومويدجيت_DOM_ويدجيت_بلور": "ipywidgets.widgets.domwidget.DOMWidget.blur",
    "آي_بي_ويدجتس_ويدجيتس_دومويدجيت_DOM_ويدجيت_فوكوس": "ipywidgets.widgets.domwidget.DOMWidget.focus",
    "آي_بي_ويدجتس_ويدجيتس_فالويويدجيت_قيمة_ويدجيت": "ipywidgets.widgets.valuewidget.ValueWidget",
    "آي_بي_ويدجتس_ويدجيتس_فالويويدجيت_قيمة_ويدجيت_جلب_ينتيراكت_قيمة": "ipywidgets.widgets.valuewidget.ValueWidget.get_interact_value",
    "آي_بي_ويدجتس_ويدجيتس_وتيلس_ديبريكاتيون": "ipywidgets.widgets.utils.deprecation",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_اوتبوت_اوتبوت": "ipywidgets.widgets.widget_output.Output",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_اوتبوت_اوتبوت_ألحق_ديسبلي_بيانات": "ipywidgets.widgets.widget_output.Output.append_display_data",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_اوتبوت_اوتبوت_ألحق_ستداوت": "ipywidgets.widgets.widget_output.Output.append_stdout",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_اوتبوت_اوتبوت_ألحق_ستدير": "ipywidgets.widgets.widget_output.Output.append_stderr",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_اوتبوت_اوتبوت_امسح_اوتبوت": "ipywidgets.widgets.widget_output.Output.clear_output",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_اوتبوت_اوتبوت_كابتور": "ipywidgets.widgets.widget_output.Output.capture",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_بوتون_بوتون": "ipywidgets.widgets.widget_button.Button",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_بوتون_بوتون_ستيل": "ipywidgets.widgets.widget_button.ButtonStyle",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_بوتون_بوتون_عند_كليك": "ipywidgets.widgets.widget_button.Button.on_click",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_بوتون_بوتون_كليك": "ipywidgets.widgets.widget_button.Button.click",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_بوكس_H_بوكس": "ipywidgets.widgets.widget_box.HBox",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_بوكس_V_بوكس": "ipywidgets.widgets.widget_box.VBox",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_بوكس_بوكس": "ipywidgets.widgets.widget_box.Box",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_بوكس_جريد_بوكس": "ipywidgets.widgets.widget_box.GridBox",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_تاجسينبوت_أرقام_ينبوت_أساس": "ipywidgets.widgets.widget_tagsinput.NumbersInputBase",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_تاجسينبوت_تاجس_ينبوت": "ipywidgets.widgets.widget_tagsinput.TagsInput",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_تاجسينبوت_تاجس_ينبوت_أساس": "ipywidgets.widgets.widget_tagsinput.TagsInputBase",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_تاجسينبوت_فلوتس_ينبوت": "ipywidgets.widgets.widget_tagsinput.FloatsInput",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_تاجسينبوت_كولورس_ينبوت": "ipywidgets.widgets.widget_tagsinput.ColorsInput",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_تاجسينبوت_ينتس_ينبوت": "ipywidgets.widgets.widget_tagsinput.IntsInput",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_تاريخ_تاريخ_بيكير": "ipywidgets.widgets.widget_date.DatePicker",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_تاريخ_ووقت_تاريخ_ووقت_بيكير": "ipywidgets.widgets.widget_datetime.DatetimePicker",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_تاريخ_ووقت_نيف_تاريخ_ووقت_بيكير": "ipywidgets.widgets.widget_datetime.NaiveDatetimePicker",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_تسجيل_يملك_تريتس": "ipywidgets.widgets.widget.LoggingHasTraits",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_تيمبلاتيس_اب_لياوت": "ipywidgets.widgets.widget_templates.AppLayout",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_تيمبلاتيس_تو_حسب_تو_لياوت": "ipywidgets.widgets.widget_templates.TwoByTwoLayout",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_تيمبلاتيس_جريدسبيك_لياوت": "ipywidgets.widgets.widget_templates.GridspecLayout",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_تيمبلاتيس_لياوت_بروبيرتيس": "ipywidgets.widgets.widget_templates.LayoutProperties",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_ديسكريبتيون_ديسكريبتيون_ستيل": "ipywidgets.widgets.widget_description.DescriptionStyle",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_ديسكريبتيون_ديسكريبتيون_ويدجيت": "ipywidgets.widgets.widget_description.DescriptionWidget",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_رد_نداء_ديسباتشير": "ipywidgets.widgets.widget.CallbackDispatcher",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_رد_نداء_ديسباتشير_ريجيستير_رد_نداء": "ipywidgets.widgets.widget.CallbackDispatcher.register_callback",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_ريجيستير": "ipywidgets.widgets.widget.register",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_ستيل_ستيل": "ipywidgets.widgets.widget_style.Style",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_سيليكتيون_توجل_بوتونس": "ipywidgets.widgets.widget_selection.ToggleButtons",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_سيليكتيون_توجل_بوتونس_ستيل": "ipywidgets.widgets.widget_selection.ToggleButtonsStyle",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_سيليكتيون_دروبدون": "ipywidgets.widgets.widget_selection.Dropdown",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_سيليكتيون_راديو_بوتونس": "ipywidgets.widgets.widget_selection.RadioButtons",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_سيليكتيون_سيليكت": "ipywidgets.widgets.widget_selection.Select",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_سيليكتيون_سيليكت_مولتيبل": "ipywidgets.widgets.widget_selection.SelectMultiple",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_سيليكتيون_سيليكتيون_سليدير": "ipywidgets.widgets.widget_selection.SelectionSlider",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_سيليكتيون_سيليكتيون_مدى_سليدير": "ipywidgets.widgets.widget_selection.SelectionRangeSlider",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_سيليكتيون_فيندفالوي": "ipywidgets.widgets.widget_selection.findvalue",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_سيليكتيونكونتينير_اكورديون": "ipywidgets.widgets.widget_selectioncontainer.Accordion",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_سيليكتيونكونتينير_تاب": "ipywidgets.widgets.widget_selectioncontainer.Tab",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_سيليكتيونكونتينير_حشو": "ipywidgets.widgets.widget_selectioncontainer.pad",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_سيليكتيونكونتينير_ستاك": "ipywidgets.widgets.widget_selectioncontainer.Stack",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_صحيح_باونديد_صحيح_نص": "ipywidgets.widgets.widget_int.BoundedIntText",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_صحيح_بروجريس_ستيل": "ipywidgets.widgets.widget_int.ProgressStyle",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_صحيح_بلي": "ipywidgets.widgets.widget_int.Play",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_صحيح_سليدير_ستيل": "ipywidgets.widgets.widget_int.SliderStyle",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_صحيح_صحيح_بروجريس": "ipywidgets.widgets.widget_int.IntProgress",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_صحيح_صحيح_سليدير": "ipywidgets.widgets.widget_int.IntSlider",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_صحيح_صحيح_مدى_سليدير": "ipywidgets.widgets.widget_int.IntRangeSlider",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_صحيح_صحيح_نص": "ipywidgets.widgets.widget_int.IntText",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_عشري_باونديد_عشري_نص": "ipywidgets.widgets.widget_float.BoundedFloatText",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_عشري_عشري_بروجريس": "ipywidgets.widgets.widget_float.FloatProgress",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_عشري_عشري_سجل_سليدير": "ipywidgets.widgets.widget_float.FloatLogSlider",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_عشري_عشري_سليدير": "ipywidgets.widgets.widget_float.FloatSlider",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_عشري_عشري_مدى_سليدير": "ipywidgets.widgets.widget_float.FloatRangeSlider",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_عشري_عشري_نص": "ipywidgets.widgets.widget_float.FloatText",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_كور_كور_ويدجيت": "ipywidgets.widgets.widget_core.CoreWidget",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_كولور_كولور_بيكير": "ipywidgets.widgets.widget_color.ColorPicker",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_كونترولير_اكسيس": "ipywidgets.widgets.widget_controller.Axis",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_كونترولير_بوتون": "ipywidgets.widgets.widget_controller.Button",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_كونترولير_كونترولير": "ipywidgets.widgets.widget_controller.Controller",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_لياوت_لياوت": "ipywidgets.widgets.widget_layout.Layout",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_لياوت_لياوت_تريت_نوع": "ipywidgets.widgets.widget_layout.LayoutTraitType",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_لياوت_لياوت_تريت_نوع_فاليدات": "ipywidgets.widgets.widget_layout.LayoutTraitType.validate",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_لينك_جسدلينك": "ipywidgets.widgets.widget_link.jsdlink",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_لينك_جسلينك": "ipywidgets.widgets.widget_link.jslink",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_لينك_ديريكتيونال_لينك": "ipywidgets.widgets.widget_link.DirectionalLink",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_لينك_لينك": "ipywidgets.widgets.widget_link.Link",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_لينك_لينك_ونلينك": "ipywidgets.widgets.widget_link.Link.unlink",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_لينك_ويدجيت_تريت_صف": "ipywidgets.widgets.widget_link.WidgetTraitTuple",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_لينك_ويدجيت_تريت_صف_فاليدات_يليمينتس": "ipywidgets.widgets.widget_link.WidgetTraitTuple.validate_elements",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_منطقي_تشيكبوكس": "ipywidgets.widgets.widget_bool.Checkbox",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_منطقي_تشيكبوكس_ستيل": "ipywidgets.widgets.widget_bool.CheckboxStyle",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_منطقي_توجل_بوتون": "ipywidgets.widgets.widget_bool.ToggleButton",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_منطقي_توجل_بوتون_ستيل": "ipywidgets.widgets.widget_bool.ToggleButtonStyle",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_منطقي_فاليد": "ipywidgets.widgets.widget_bool.Valid",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_ميديا_اوديو": "ipywidgets.widgets.widget_media.Audio",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_ميديا_اوديو_فروم_ملف": "ipywidgets.widgets.widget_media.Audio.from_file",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_ميديا_فيديو": "ipywidgets.widgets.widget_media.Video",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_ميديا_فيديو_فروم_ملف": "ipywidgets.widgets.widget_media.Video.from_file",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_ميديا_يماج": "ipywidgets.widgets.widget_media.Image",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_ميديا_يماج_فروم_ملف": "ipywidgets.widgets.widget_media.Image.from_file",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_نص_HTML": "ipywidgets.widgets.widget_string.HTML",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_نص_HTML_ستيل": "ipywidgets.widgets.widget_string.HTMLStyle",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_نص_HTML_ماث": "ipywidgets.widgets.widget_string.HTMLMath",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_نص_HTML_ماث_ستيل": "ipywidgets.widgets.widget_string.HTMLMathStyle",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_نص_باسورد": "ipywidgets.widgets.widget_string.Password",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_نص_تيكستاري": "ipywidgets.widgets.widget_string.Textarea",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_نص_كومبوبوكس": "ipywidgets.widgets.widget_string.Combobox",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_نص_لابيل": "ipywidgets.widgets.widget_string.Label",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_نص_لابيل_ستيل": "ipywidgets.widgets.widget_string.LabelStyle",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_نص_نص": "ipywidgets.widgets.widget_string.Text",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_نص_نص_ستيل": "ipywidgets.widgets.widget_string.TextStyle",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_نص_نص_عند_سوبميت": "ipywidgets.widgets.widget_string.Text.on_submit",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_وبلود_ملف_وبلود": "ipywidgets.widgets.widget_upload.FileUpload",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_وقت_وقت_بيكير": "ipywidgets.widgets.widget_time.TimePicker",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_ويدجيت": "ipywidgets.widgets.widget.Widget",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_ويدجيت_أضف_تريتس": "ipywidgets.widgets.widget.Widget.add_traits",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_ويدجيت_أغلق": "ipywidgets.widgets.widget.Widget.close",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_ويدجيت_أغلق_كل": "ipywidgets.widgets.widget.Widget.close_all",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_ويدجيت_افتح": "ipywidgets.widgets.widget.Widget.open",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_ويدجيت_جلب_حالة": "ipywidgets.widgets.widget.Widget.get_state",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_ويدجيت_جلب_عرض_سبيك": "ipywidgets.widgets.widget.Widget.get_view_spec",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_ويدجيت_جلب_ماناجير_حالة": "ipywidgets.widgets.widget.Widget.get_manager_state",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_ويدجيت_ريجيستري": "ipywidgets.widgets.widget.WidgetRegistry",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_ويدجيت_ريجيستري_جلب": "ipywidgets.widgets.widget.WidgetRegistry.get",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_ويدجيت_ريجيستري_ريجيستير": "ipywidgets.widgets.widget.WidgetRegistry.register",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_ويدجيت_ريجيستري_عناصر": "ipywidgets.widgets.widget.WidgetRegistry.items",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_ويدجيت_سيند": "ipywidgets.widgets.widget.Widget.send",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_ويدجيت_سيند_حالة": "ipywidgets.widgets.widget.Widget.send_state",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_ويدجيت_ضبط_حالة": "ipywidgets.widgets.widget.Widget.set_state",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_ويدجيت_عند_مسج": "ipywidgets.widgets.widget.Widget.on_msg",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_ويدجيت_عند_ويدجيت_كونستروكتيد": "ipywidgets.widgets.widget.Widget.on_widget_constructed",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_ويدجيت_نوتيفي_تشانج": "ipywidgets.widgets.widget.Widget.notify_change",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_ويدجيت_هاندل_كوم_وبينيد": "ipywidgets.widgets.widget.Widget.handle_comm_opened",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_ويدجيت_هاندل_كونترول_كوم_وبينيد": "ipywidgets.widgets.widget.Widget.handle_control_comm_opened",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_ويدجيت_هولد_تزامن": "ipywidgets.widgets.widget.Widget.hold_sync",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_ويدجيت_ويدجيت_أنواع": "ipywidgets.widgets.widget.Widget.widget_types",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_ويدجيت_ويدجيتس": "ipywidgets.widgets.widget.Widget.widgets",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_ينفسيت": "ipywidgets.widgets.widget.envset",
    "آي_بي_ويدجتس_ويدجيتس_ينتيراكتيون_ثابت": "ipywidgets.widgets.interaction.fixed",
    "آي_بي_ويدجتس_ويدجيتس_ينتيراكتيون_ثابت_جلب_ينتيراكت_قيمة": "ipywidgets.widgets.interaction.fixed.get_interact_value",
    "آي_بي_ويدجتس_ويدجيتس_ينتيراكتيون_شو_ينلين_ماتبلوتليب_بلوتس": "ipywidgets.widgets.interaction.show_inline_matplotlib_plots",
    "آي_بي_ويدجتس_ويدجيتس_ينتيراكتيون_ينتيراكتيف": "ipywidgets.widgets.interaction.interactive",
    "آي_بي_ويدجتس_ويدجيتس_ينتيراكتيون_ينتيراكتيف_اوتبوت": "ipywidgets.widgets.interaction.interactive_output",
    "آي_بي_ويدجتس_ويدجيتس_ينتيراكتيون_ينتيراكتيف_جد_ابريفياتيونس": "ipywidgets.widgets.interaction.interactive.find_abbreviations",
    "آي_بي_ويدجتس_ويدجيتس_ينتيراكتيون_ينتيراكتيف_حدّث": "ipywidgets.widgets.interaction.interactive.update",
    "آي_بي_ويدجتس_ويدجيتس_ينتيراكتيون_ينتيراكتيف_سيجناتور": "ipywidgets.widgets.interaction.interactive.signature",
    "آي_بي_ويدجتس_ويدجيتس_ينتيراكتيون_ينتيراكتيف_فاكتوري": "ipywidgets.widgets.interaction.interactive.factory",
    "آي_بي_ويدجتس_ويدجيتس_ينتيراكتيون_ينتيراكتيف_ويدجيت_فروم_ابريف": "ipywidgets.widgets.interaction.interactive.widget_from_abbrev",
    "آي_بي_ويدجتس_ويدجيتس_ينتيراكتيون_ينتيراكتيف_ويدجيت_فروم_انوتاتيون": "ipywidgets.widgets.interaction.interactive.widget_from_annotation",
    "آي_بي_ويدجتس_ويدجيتس_ينتيراكتيون_ينتيراكتيف_ويدجيت_فروم_سينجل_قيمة": "ipywidgets.widgets.interaction.interactive.widget_from_single_value",
    "آي_بي_ويدجتس_ويدجيتس_ينتيراكتيون_ينتيراكتيف_ويدجيت_فروم_صف": "ipywidgets.widgets.interaction.interactive.widget_from_tuple",
    "آي_بي_ويدجتس_ويدجيتس_ينتيراكتيون_ينتيراكتيف_ويدجيت_فروم_يتيرابل": "ipywidgets.widgets.interaction.interactive.widget_from_iterable",
    "آي_بي_ويدجتس_ويدجيتس_ينتيراكتيون_ينتيراكتيف_ويدجيتس_فروم_ابريفياتيونس": "ipywidgets.widgets.interaction.interactive.widgets_from_abbreviations",
    "آي_بي_ويدجتس_يمبيد_أضف_ريسولفيد_لينكس": "ipywidgets.embed.add_resolved_links",
    "آي_بي_ويدجتس_يمبيد_ديبيندينسي_حالة": "ipywidgets.embed.dependency_state",
    "آي_بي_ويدجتس_يمبيد_يسكاب_سكريبت": "ipywidgets.embed.escape_script",
    "آي_بي_ويدجتس_يمبيد_يمبيد_بيانات": "ipywidgets.embed.embed_data",
    "آي_بي_ويدجتس_يمبيد_يمبيد_سنيبيت": "ipywidgets.embed.embed_snippet",
    "آي_بي_ويدجتس_يمبيد_يمبيد_مينيمال_هتمل": "ipywidgets.embed.embed_minimal_html",
}

IPYWIDGETS_CONSTS = {
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_بروتوكول_فيرسيون_MAJOR": "ipywidgets.widgets.widget.PROTOCOL_VERSION_MAJOR",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_تريتليتس_FILE": "ipywidgets.widgets.widget.TRAITLETS_FILE",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_جوبيتير_ويدجيتس_ECHO": "ipywidgets.widgets.widget.JUPYTER_WIDGETS_ECHO",
    "آي_بي_ويدجتس_ويدجيتس_ويدجيت_كونترول_بروتوكول_فيرسيون_MAJOR": "ipywidgets.widgets.widget.CONTROL_PROTOCOL_VERSION_MAJOR",
    "آي_بي_ويدجتس_يمبيد_افتراضي_EMBED_ريكويريجس_URL": "ipywidgets.embed.DEFAULT_EMBED_REQUIREJS_URL",
    "آي_بي_ويدجتس_يمبيد_افتراضي_EMBED_سكريبت_URL": "ipywidgets.embed.DEFAULT_EMBED_SCRIPT_URL",
}

IMPORT_MODULES = ['ipywidgets', 'ipywidgets.comm', 'ipywidgets.embed', 'ipywidgets.widgets.docutils', 'ipywidgets.widgets.domwidget', 'ipywidgets.widgets.interaction', 'ipywidgets.widgets.trait_types', 'ipywidgets.widgets.utils', 'ipywidgets.widgets.valuewidget', 'ipywidgets.widgets.widget', 'ipywidgets.widgets.widget_bool', 'ipywidgets.widgets.widget_box', 'ipywidgets.widgets.widget_button', 'ipywidgets.widgets.widget_color', 'ipywidgets.widgets.widget_controller', 'ipywidgets.widgets.widget_core', 'ipywidgets.widgets.widget_date', 'ipywidgets.widgets.widget_datetime', 'ipywidgets.widgets.widget_description', 'ipywidgets.widgets.widget_float', 'ipywidgets.widgets.widget_int', 'ipywidgets.widgets.widget_layout', 'ipywidgets.widgets.widget_link', 'ipywidgets.widgets.widget_media', 'ipywidgets.widgets.widget_output', 'ipywidgets.widgets.widget_selection', 'ipywidgets.widgets.widget_selectioncontainer', 'ipywidgets.widgets.widget_string', 'ipywidgets.widgets.widget_style', 'ipywidgets.widgets.widget_tagsinput', 'ipywidgets.widgets.widget_templates', 'ipywidgets.widgets.widget_time', 'ipywidgets.widgets.widget_upload']
IMPORT_CHECK = r"(?<![\w.])(?:ipywidgets)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

IPYWIDGETS_HELP = [
    "# ipywidgets - عناصر تفاعلية للدفاتر",
]

_IPYWIDGETS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ipywidgets_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in IPYWIDGETS_CONSTS:
        return IPYWIDGETS_CONSTS[word]
    if word in IPYWIDGETS_FUNCS:
        return IPYWIDGETS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def IPYWIDGETS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _IPYWIDGETS_TOKEN.sub(_ipywidgets_replace, text)
