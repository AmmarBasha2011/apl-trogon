"""مولّد تلقائياً — مكتبة trogon لـ APL.

مكتبة trogon للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية trogon، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TROGON_FUNCS = {
    "تروجون_تروجون_تروجون": "trogon.trogon.Trogon",
    "تروجون_تروجون_تروجون_اكتيون_شو_كوماند_معلومات": "trogon.trogon.Trogon.action_show_command_info",
    "تروجون_تروجون_تروجون_اكتيون_فوكوس_كوماند_تري": "trogon.trogon.Trogon.action_focus_command_tree",
    "تروجون_تروجون_تروجون_اكتيون_فيسيت": "trogon.trogon.Trogon.action_visit",
    "تروجون_تروجون_تروجون_جلب_افتراضي_سكرين": "trogon.trogon.Trogon.get_default_screen",
    "تروجون_تروجون_تروجون_حدّث_كوماند_إلى_شغّل": "trogon.trogon.Trogon.update_command_to_run",
    "تروجون_تروجون_تروجون_شغّل": "trogon.trogon.Trogon.run",
    "تروجون_تروجون_تروجون_عند_بوتون_بريسيد": "trogon.trogon.Trogon.on_button_pressed",
    "تروجون_تروجون_توي": "trogon.trogon.tui",
    "تروجون_تروجون_كوماند_بويلدير": "trogon.trogon.CommandBuilder",
    "تروجون_تروجون_كوماند_بويلدير_اكتيون_أغلق_اند_شغّل": "trogon.trogon.CommandBuilder.action_close_and_run",
    "تروجون_تروجون_كوماند_بويلدير_اكتيون_اباوت": "trogon.trogon.CommandBuilder.action_about",
    "تروجون_تروجون_كوماند_بويلدير_حدّث_كوماند_بيانات": "trogon.trogon.CommandBuilder.update_command_data",
    "تروجون_تروجون_كوماند_بويلدير_سيليكتيد_كوماند_تشانجيد": "trogon.trogon.CommandBuilder.selected_command_changed",
    "تروجون_تروجون_كوماند_بويلدير_كومبوس": "trogon.trogon.CommandBuilder.compose",
    "تروجون_تيبير_ينيت_توي": "trogon.typer.init_tui",
    "تروجون_ديتيكت_شغّل_نص_جلب_وريج_ارجف": "trogon.detect_run_string.get_orig_argv",
    "تروجون_ديتيكت_شغّل_نص_ديتيكت_شغّل_نص": "trogon.detect_run_string.detect_run_string",
    "تروجون_شغّل_كوماند_وسير_ارجومينت_بيانات": "trogon.run_command.UserArgumentData",
    "تروجون_شغّل_كوماند_وسير_خيار_بيانات": "trogon.run_command.UserOptionData",
    "تروجون_شغّل_كوماند_وسير_كوماند_بيانات": "trogon.run_command.UserCommandData",
    "تروجون_شغّل_كوماند_وسير_كوماند_بيانات_إلى_كلي_ارجس": "trogon.run_command.UserCommandData.to_cli_args",
    "تروجون_شغّل_كوماند_وسير_كوماند_بيانات_إلى_كلي_نص": "trogon.run_command.UserCommandData.to_cli_string",
    "تروجون_ويدجيتس_اباوت_اباوت_ديالوج": "trogon.widgets.about.AboutDialog",
    "تروجون_ويدجيتس_اباوت_نص_ديالوج": "trogon.widgets.about.TextDialog",
    "تروجون_ويدجيتس_اباوت_نص_ديالوج_عند_بوتون_بريسيد": "trogon.widgets.about.TextDialog.on_button_pressed",
    "تروجون_ويدجيتس_اباوت_نص_ديالوج_عند_ماونت": "trogon.widgets.about.TextDialog.on_mount",
    "تروجون_ويدجيتس_اباوت_نص_ديالوج_كومبوس": "trogon.widgets.about.TextDialog.compose",
    "تروجون_ويدجيتس_باراميتير_كونترولس_باراميتير_كونترولس": "trogon.widgets.parameter_controls.ParameterControls",
    "تروجون_ويدجيتس_باراميتير_كونترولس_باراميتير_كونترولس_أضف_انوثير_ويدجيت_جمّع": "trogon.widgets.parameter_controls.ParameterControls.add_another_widget_group",
    "تروجون_ويدجيتس_باراميتير_كونترولس_باراميتير_كونترولس_ابلي_صفّي": "trogon.widgets.parameter_controls.ParameterControls.apply_filter",
    "تروجون_ويدجيتس_باراميتير_كونترولس_باراميتير_كونترولس_جلب_قيم": "trogon.widgets.parameter_controls.ParameterControls.get_values",
    "تروجون_ويدجيتس_باراميتير_كونترولس_باراميتير_كونترولس_جلب_كونترول_ميثود": "trogon.widgets.parameter_controls.ParameterControls.get_control_method",
    "تروجون_ويدجيتس_باراميتير_كونترولس_باراميتير_كونترولس_فوكوس": "trogon.widgets.parameter_controls.ParameterControls.focus",
    "تروجون_ويدجيتس_باراميتير_كونترولس_باراميتير_كونترولس_كومبوس": "trogon.widgets.parameter_controls.ParameterControls.compose",
    "تروجون_ويدجيتس_باراميتير_كونترولس_باراميتير_كونترولس_ماك_تشويك_كونترول": "trogon.widgets.parameter_controls.ParameterControls.make_choice_control",
    "تروجون_ويدجيتس_باراميتير_كونترولس_باراميتير_كونترولس_ماك_تشيكبوكس_كونترول": "trogon.widgets.parameter_controls.ParameterControls.make_checkbox_control",
    "تروجون_ويدجيتس_باراميتير_كونترولس_باراميتير_كونترولس_ماك_نص_كونترول": "trogon.widgets.parameter_controls.ParameterControls.make_text_control",
    "تروجون_ويدجيتس_باراميتير_كونترولس_باراميتير_كونترولس_ماك_ويدجيت_جمّع": "trogon.widgets.parameter_controls.ParameterControls.make_widget_group",
    "تروجون_ويدجيتس_باراميتير_كونترولس_قيمة_نوت_سوبليد": "trogon.widgets.parameter_controls.ValueNotSupplied",
    "تروجون_ويدجيتس_باراميتير_كونترولس_كونترول_جراوبس_كونتينير": "trogon.widgets.parameter_controls.ControlGroupsContainer",
    "تروجون_ويدجيتس_باراميتير_كونترولس_كونترول_جمّع": "trogon.widgets.parameter_controls.ControlGroup",
    "تروجون_ويدجيتس_فورم_فورم_كونترول_ميتا": "trogon.widgets.form.FormControlMeta",
    "تروجون_ويدجيتس_فورم_كوماند_فورم": "trogon.widgets.form.CommandForm",
    "تروجون_ويدجيتس_فورم_كوماند_فورم_ابلي_صفّي": "trogon.widgets.form.CommandForm.apply_filter",
    "تروجون_ويدجيتس_فورم_كوماند_فورم_عند_تشيكبوكس_تشانجيد": "trogon.widgets.form.CommandForm.on_checkbox_changed",
    "تروجون_ويدجيتس_فورم_كوماند_فورم_عند_سيليكت_تشانجيد": "trogon.widgets.form.CommandForm.on_select_changed",
    "تروجون_ويدجيتس_فورم_كوماند_فورم_عند_ماونت": "trogon.widgets.form.CommandForm.on_mount",
    "تروجون_ويدجيتس_فورم_كوماند_فورم_عند_مولتيبل_تشويك_تشانجيد": "trogon.widgets.form.CommandForm.on_multiple_choice_changed",
    "تروجون_ويدجيتس_فورم_كوماند_فورم_عند_ينبوت_تشانجيد": "trogon.widgets.form.CommandForm.on_input_changed",
    "تروجون_ويدجيتس_فورم_كوماند_فورم_فوكوس": "trogon.widgets.form.CommandForm.focus",
    "تروجون_ويدجيتس_فورم_كوماند_فورم_كومبوس": "trogon.widgets.form.CommandForm.compose",
    "تروجون_ويدجيتس_كوماند_تري_كوماند_تري": "trogon.widgets.command_tree.CommandTree",
    "تروجون_ويدجيتس_كوماند_تري_كوماند_تري_ريندير_لابيل": "trogon.widgets.command_tree.CommandTree.render_label",
    "تروجون_ويدجيتس_كوماند_تري_كوماند_تري_عند_ماونت": "trogon.widgets.command_tree.CommandTree.on_mount",
    "تروجون_ويدجيتس_كوماند_معلومات_كوماند_معلومات": "trogon.widgets.command_info.CommandInfo",
    "تروجون_ويدجيتس_كوماند_معلومات_كوماند_معلومات_اكتيون_أغلق_مودال": "trogon.widgets.command_info.CommandInfo.action_close_modal",
    "تروجون_ويدجيتس_كوماند_معلومات_كوماند_معلومات_سويتش_كونتينت": "trogon.widgets.command_info.CommandInfo.switch_content",
    "تروجون_ويدجيتس_كوماند_معلومات_كوماند_معلومات_كومبوس": "trogon.widgets.command_info.CommandInfo.compose",
    "تروجون_ويدجيتس_كوماند_معلومات_كوماند_ميتاداتا": "trogon.widgets.command_info.CommandMetadata",
    "تروجون_ويدجيتس_كوماند_معلومات_كوماند_ميتاداتا_عند_ماونت": "trogon.widgets.command_info.CommandMetadata.on_mount",
    "تروجون_ويدجيتس_مولتيبل_تشويك_مولتيبل_تشويك": "trogon.widgets.multiple_choice.MultipleChoice",
    "تروجون_ويدجيتس_مولتيبل_تشويك_مولتيبل_تشويك_اكتيون_التالي_بوتون": "trogon.widgets.multiple_choice.MultipleChoice.action_next_button",
    "تروجون_ويدجيتس_مولتيبل_تشويك_مولتيبل_تشويك_اكتيون_بريفياوس_بوتون": "trogon.widgets.multiple_choice.MultipleChoice.action_previous_button",
    "تروجون_ويدجيتس_مولتيبل_تشويك_مولتيبل_تشويك_تشيكبوكس_توجليد": "trogon.widgets.multiple_choice.MultipleChoice.checkbox_toggled",
    "تروجون_ويدجيتس_مولتيبل_تشويك_مولتيبل_تشويك_سيليكت_حسب_لابيل": "trogon.widgets.multiple_choice.MultipleChoice.select_by_label",
    "تروجون_ويدجيتس_مولتيبل_تشويك_مولتيبل_تشويك_كومبوس": "trogon.widgets.multiple_choice.MultipleChoice.compose",
    "تروجون_ويدجيتس_مولتيبل_تشويك_نون_فوكوسابل_فيرتيكال_سكرول": "trogon.widgets.multiple_choice.NonFocusableVerticalScroll",
    "تروجون_ينتروسبيكت_ارجومينت_ستشيما": "trogon.introspect.ArgumentSchema",
    "تروجون_ينتروسبيكت_جينيرات_فريد_يد": "trogon.introspect.generate_unique_id",
    "تروجون_ينتروسبيكت_خيار_ستشيما": "trogon.introspect.OptionSchema",
    "تروجون_ينتروسبيكت_كوماند_ستشيما": "trogon.introspect.CommandSchema",
    "تروجون_ينتروسبيكت_مولتي_قيمة_بارام_بيانات": "trogon.introspect.MultiValueParamData",
    "تروجون_ينتروسبيكت_مولتي_قيمة_بارام_بيانات_بروسيس_كلي_خيار": "trogon.introspect.MultiValueParamData.process_cli_option",
    "تروجون_ينتروسبيكت_ينتروسبيكت_كليك_اب": "trogon.introspect.introspect_click_app",
}

TROGON_CONSTS = {
    "تروجون_كونستانتس_APP_TITLE": "trogon.constants.APP_TITLE",
    "تروجون_كونستانتس_باكاج_NAME": "trogon.constants.PACKAGE_NAME",
    "تروجون_كونستانتس_تيكستوال_URL": "trogon.constants.TEXTUAL_URL",
    "تروجون_كونستانتس_ورجانيزاتيون_NAME": "trogon.constants.ORGANIZATION_NAME",
    "تروجون_ويدجيتس_اباوت_اباوت_ديالوج_افتراضي_CSS": "trogon.widgets.about.AboutDialog.DEFAULT_CSS",
    "تروجون_ويدجيتس_اباوت_نص_ديالوج_افتراضي_CSS": "trogon.widgets.about.TextDialog.DEFAULT_CSS",
    "تروجون_ويدجيتس_فورم_كوماند_فورم_افتراضي_CSS": "trogon.widgets.form.CommandForm.DEFAULT_CSS",
    "تروجون_ويدجيتس_مولتيبل_تشويك_مولتيبل_تشويك_افتراضي_CSS": "trogon.widgets.multiple_choice.MultipleChoice.DEFAULT_CSS",
}

IMPORT_MODULES = ['trogon', 'trogon.constants', 'trogon.detect_run_string', 'trogon.introspect', 'trogon.run_command', 'trogon.trogon', 'trogon.typer', 'trogon.widgets.about', 'trogon.widgets.command_info', 'trogon.widgets.command_tree', 'trogon.widgets.form', 'trogon.widgets.multiple_choice', 'trogon.widgets.parameter_controls']
IMPORT_CHECK = r"(?<![\w.])(?:trogon)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TROGON_HELP = [
    "# trogon - مكتبة trogon للغة APL",
]

_TROGON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _trogon_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TROGON_CONSTS:
        return TROGON_CONSTS[word]
    if word in TROGON_FUNCS:
        return TROGON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TROGON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TROGON_TOKEN.sub(_trogon_replace, text)
