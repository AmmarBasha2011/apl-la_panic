"""مولّد تلقائياً — مكتبة la_panic لـ APL.

مكتبة la_panic للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية la_panic، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LA_PANIC_FUNCS = {
    "لا_بانيك_بانيك_بارسير_ادريسيس_ادريس_سيمبول_مابير_ادريس_سيمبول_مابير": "la_panic.panic_parser.addresses.address_symbol_mapper.AddressSymbolMapper",
    "لا_بانيك_بانيك_بارسير_ادريسيس_ادريس_سيمبول_مابير_ادريس_سيمبول_مابير_ادريس_اسم": "la_panic.panic_parser.addresses.address_symbol_mapper.AddressSymbolMapper.address_name",
    "لا_بانيك_بانيك_بارسير_ادريسيس_ادريس_سيمبول_مابير_ادريس_سيمبول_مابير_بارس": "la_panic.panic_parser.addresses.address_symbol_mapper.AddressSymbolMapper.parse",
    "لا_بانيك_بانيك_بارسير_ادريسيس_ادريس_فورماتير_ريفورمات_ريجيستير_قيمة_إلى_فيت": "la_panic.panic_parser.addresses.address_formater.reformat_register_value_to_fit",
    "لا_بانيك_بانيك_بارسير_ادريسيس_لا_ادريس_لا_ادريس": "la_panic.panic_parser.addresses.la_address.LaAddress",
    "لا_بانيك_بانيك_بارسير_ادريسيس_لا_ادريس_وسير_ديفينيد_ادريس_ماناجير": "la_panic.panic_parser.addresses.la_address.UserDefinedAddressManager",
    "لا_بانيك_بانيك_بارسير_استثناء_لا_بانيك_استثناء": "la_panic.panic_parser.exception.LaPanicException",
    "لا_بانيك_بانيك_بارسير_باكتراك_استدعاء_ستاك_ليفيل": "la_panic.panic_parser.backtrace.CallStackLevel",
    "لا_بانيك_بانيك_بارسير_باكتراك_باكتراك": "la_panic.panic_parser.backtrace.Backtrace",
    "لا_بانيك_بانيك_بارسير_باكتراك_باكتراك_جسون": "la_panic.panic_parser.backtrace.Backtrace.json",
    "لا_بانيك_بانيك_بارسير_بانيك_بارسير_بارس_بانيك": "la_panic.panic_parser.panic_parser.parse_panic",
    "لا_بانيك_بانيك_بارسير_بانيك_سبيسيفيك_كيرنيل_سبيسيفيك_أساس_كيرنيل_سبيسيفيك_أساس": "la_panic.panic_parser.panic_specific.kernel_specific_base.KernelSpecificBase",
    "لا_بانيك_بانيك_بارسير_بانيك_سبيسيفيك_كيرنيل_سبيسيفيك_أساس_كيرنيل_سبيسيفيك_أساس_بارس_كوريس_حالة": "la_panic.panic_parser.panic_specific.kernel_specific_base.KernelSpecificBase.parse_cores_state",
    "لا_بانيك_بانيك_بارسير_بانيك_سبيسيفيك_كيرنيل_سبيسيفيك_أساس_كيرنيل_سبيسيفيك_أساس_كور_ريتيريد_ينستروكتيون": "la_panic.panic_parser.panic_specific.kernel_specific_base.KernelSpecificBase.core_retired_instruction",
    "لا_بانيك_بانيك_بارسير_بانيك_سبيسيفيك_كيرنيل_سبيسيفيك_أساس_كيرنيل_سبيسيفيك_بانيك": "la_panic.panic_parser.panic_specific.kernel_specific_base.KernelSpecificPanic",
    "لا_بانيك_بانيك_بارسير_بانيك_سبيسيفيك_كيرنيل_سبيسيفيك_أساس_كيرنيل_سبيسيفيك_بانيك_بارس_اديتيونال_معلومات": "la_panic.panic_parser.panic_specific.kernel_specific_base.KernelSpecificPanic.parse_additional_info",
    "لا_بانيك_بانيك_بارسير_بانيك_سبيسيفيك_كيرنيل_فورك_ريسيت_بانيك_كيرنيل_فورك_ريسيت_اديتيونال_معلومات": "la_panic.panic_parser.panic_specific.kernel_force_reset_panic.KernelForceResetAdditionalInfo",
    "لا_بانيك_بانيك_بارسير_بانيك_سبيسيفيك_كيرنيل_فورك_ريسيت_بانيك_كيرنيل_فورك_ريسيت_اديتيونال_معلومات_بارس_اديتيونال_معلومات": "la_panic.panic_parser.panic_specific.kernel_force_reset_panic.KernelForceResetAdditionalInfo.parse_additional_info",
    "لا_بانيك_بانيك_بارسير_بانيك_سبيسيفيك_كيرنيل_فورك_ريسيت_بانيك_كيرنيل_فورك_ريسيت_اديتيونال_معلومات_كيكستس_ين_باكتراك": "la_panic.panic_parser.panic_specific.kernel_force_reset_panic.KernelForceResetAdditionalInfo.kexts_in_backtrace",
    "لا_بانيك_بانيك_بارسير_بانيك_سبيسيفيك_كيرنيل_فول_بانيك_كيرنيل_فول_بانيك_اديتيونال_معلومات": "la_panic.panic_parser.panic_specific.kernel_full_panic.KernelFullPanicAdditionalInfo",
    "لا_بانيك_بانيك_بارسير_بانيك_سبيسيفيك_كيرنيل_فول_بانيك_كيرنيل_فول_بانيك_اديتيونال_معلومات_بارس_اديتيونال_معلومات": "la_panic.panic_parser.panic_specific.kernel_full_panic.KernelFullPanicAdditionalInfo.parse_additional_info",
    "لا_بانيك_بانيك_بارسير_بروسيس_قائمة_بروسيس": "la_panic.panic_parser.process_list.Process",
    "لا_بانيك_بانيك_بارسير_بروسيس_قائمة_بروسيس_قائمة": "la_panic.panic_parser.process_list.ProcessList",
    "لا_بانيك_بانيك_بارسير_بروسيس_قائمة_ثريد": "la_panic.panic_parser.process_list.Thread",
    "لا_بانيك_بانيك_بارسير_بروسيس_قائمة_ثريد_حالة": "la_panic.panic_parser.process_list.ThreadState",
    "لا_بانيك_بانيك_بارسير_بوج_نوع_بوج_نوع": "la_panic.panic_parser.bug_type.BugType",
    "لا_بانيك_بانيك_بارسير_زون_زون_معلومات": "la_panic.panic_parser.zone.ZoneInfo",
    "لا_بانيك_بانيك_بارسير_زون_زون_معلومات_هيكس_مدى": "la_panic.panic_parser.zone.ZoneInfoHexRange",
    "لا_بانيك_بانيك_بارسير_سليديرس_كيرنيل_سليديرس": "la_panic.panic_parser.sliders.KernelSliders",
    "لا_بانيك_بانيك_بارسير_سليديرس_كيرنيل_سليديرس_جسون": "la_panic.panic_parser.sliders.KernelSliders.json",
    "لا_بانيك_بانيك_بارسير_سوكد_كونتينير_SOCD_كونتينير": "la_panic.panic_parser.socd_container.SOCDContainer",
    "لا_بانيك_بانيك_بارسير_سيستيم_سيستيم_ماناجير_سيستيم_ديبيندينسي": "la_panic.panic_parser.system.system_manager.SystemDependency",
    "لا_بانيك_بانيك_بارسير_سيستيم_سيستيم_ماناجير_سيستيم_ماناجير": "la_panic.panic_parser.system.system_manager.SystemManager",
    "لا_بانيك_بانيك_بارسير_سيستيم_سيستيم_ماناجير_سيستيم_ماناجير_كيرنيل_ذاكرة_مؤقتة_باسيد_ادريس": "la_panic.panic_parser.system.system_manager.SystemManager.kernel_cache_based_address",
    "لا_بانيك_بانيك_بارسير_فيرسيونس_كيرنيل_بانيك_فيرسيونس": "la_panic.panic_parser.versions.KernelPanicVersions",
    "لا_بانيك_بانيك_بارسير_فيرسيونس_كيرنيل_فيرسيون": "la_panic.panic_parser.versions.KernelVersion",
    "لا_بانيك_بانيك_بارسير_فيرسيونس_ميتاداتا_IOS_فيرسيون": "la_panic.panic_parser.versions.MetadataIOSVersion",
    "لا_بانيك_بانيك_بارسير_كور_حالة_كراشيد_كور_حالة_كراشيد_كور_حالة": "la_panic.panic_parser.core_state.crashed_core_state.CrashedCoreState",
    "لا_بانيك_بانيك_بارسير_كور_حالة_كور_حالة_كور_حالة": "la_panic.panic_parser.core_state.core_state.CoreState",
    "لا_بانيك_بانيك_بارسير_كور_حالة_كور_حالة_كور_معلومات": "la_panic.panic_parser.core_state.core_state.CoreInfo",
    "لا_بانيك_بانيك_بارسير_كور_حالة_كور_حالة_كور_معلومات_جسون": "la_panic.panic_parser.core_state.core_state.CoreInfo.json",
    "لا_بانيك_بانيك_بارسير_كور_حالة_مجرد_كور_حالة_مجرد_كور_حالة": "la_panic.panic_parser.core_state.abstract_core_state.AbstractCoreState",
    "لا_بانيك_بانيك_بارسير_كور_حالة_مجرد_كور_حالة_مجرد_كور_حالة_ريجيستيرس": "la_panic.panic_parser.core_state.abstract_core_state.AbstractCoreState.registers",
    "لا_بانيك_بانيك_بارسير_كيرنيل_بانيك_فول_نوع_كيرنيل_بانيك_فول_نوع": "la_panic.panic_parser.kernel_panic_full_type.KernelPanicFullType",
    "لا_بانيك_بانيك_بارسير_كيرنيل_بانيك_فول_نوع_كيرنيل_بانيك_فول_نوع_بارس_كيرنيل_بانيك_اديتيونال_معلومات": "la_panic.panic_parser.kernel_panic_full_type.KernelPanicFullType.parse_kernel_panic_additional_info",
    "لا_بانيك_بانيك_بارسير_كيرنيل_بانيك_كيرنيل_بانيك": "la_panic.panic_parser.kernel_panic.KernelPanic",
    "لا_بانيك_بانيك_بارسير_كيرنيل_بانيك_كيرنيل_بانيك_جسون": "la_panic.panic_parser.kernel_panic.KernelPanic.json",
    "لا_بانيك_بانيك_بارسير_كيرنيل_بانيك_كيرنيل_بانيك_ميتاداتا": "la_panic.panic_parser.kernel_panic.KernelPanicMetadata",
    "لا_بانيك_بانيك_بارسير_كيرنيل_بانيك_ونسوبورتيد_بوج_نوع_استثناء": "la_panic.panic_parser.kernel_panic.UnsupportedBugTypeException",
    "لا_بانيك_بانيك_بارسير_كيرنيل_بانيك_يكستينديد_كيرنيل_بانيك": "la_panic.panic_parser.kernel_panic.ExtendedKernelPanic",
    "لا_بانيك_بانيك_بارسير_كيرنيل_بانيك_يكستينديد_كيرنيل_بانيك_إنشاء_اديتيونال_معلومات": "la_panic.panic_parser.kernel_panic.ExtendedKernelPanic.create_additional_info",
    "لا_بانيك_بانيك_بارسير_كيكست_كيكست_معلومات": "la_panic.panic_parser.kext.KextInfo",
    "لا_بانيك_بانيك_بارسير_كيكست_كيكست_ين_باكتراك_ديبيندينسيس": "la_panic.panic_parser.kext.KextInBacktraceDependencies",
    "لا_بانيك_بانيك_بارسير_كيكست_لوديد_كيكست_معلومات": "la_panic.panic_parser.kext.LoadedKextInfo",
    "لا_بانيك_بانيك_بارسير_كيكست_لوديد_كيكست_معلومات_جسون": "la_panic.panic_parser.kext.LoadedKextInfo.json",
    "لا_بانيك_بانيك_بارسير_ميموري_ستاتوس_باجيس_معلومات": "la_panic.panic_parser.memory_status.PagesInfo",
    "لا_بانيك_بانيك_بارسير_ميموري_ستاتوس_ميموري_ستاتوس": "la_panic.panic_parser.memory_status.MemoryStatus",
    "لا_بانيك_بيانات_ستروكتور_راو_كراش_ستاك_راو_كراش_ستاك": "la_panic.data_structure.raw_crash_stack.RawCrashStack",
    "لا_بانيك_بيانات_ستروكتور_راو_كراش_ستاك_راو_كراش_ستاك_اسحب": "la_panic.data_structure.raw_crash_stack.RawCrashStack.pop",
    "لا_بانيك_بيانات_ستروكتور_راو_كراش_ستاك_راو_كراش_ستاك_اسحب_قيمة_فروم_مفتاح_قيمة_زوج": "la_panic.data_structure.raw_crash_stack.RawCrashStack.pop_value_from_key_value_pair",
    "لا_بانيك_بيانات_ستروكتور_راو_كراش_ستاك_راو_كراش_ستاك_اسحب_هيكس_قيمة_فروم_مفتاح_قيمة_زوج": "la_panic.data_structure.raw_crash_stack.RawCrashStack.pop_hex_value_from_key_value_pair",
    "لا_بانيك_بيانات_ستروكتور_راو_كراش_ستاك_راو_كراش_ستاك_اسحب_واحد": "la_panic.data_structure.raw_crash_stack.RawCrashStack.pop_one",
    "لا_بانيك_بيانات_ستروكتور_راو_كراش_ستاك_راو_كراش_ستاك_اسحب_ونتيل_سطر_كونتينينج": "la_panic.data_structure.raw_crash_stack.RawCrashStack.pop_until_line_containing",
    "لا_بانيك_بيانات_ستروكتور_راو_كراش_ستاك_راو_كراش_ستاك_توب": "la_panic.data_structure.raw_crash_stack.RawCrashStack.top",
    "لا_بانيك_بيانات_ستروكتور_راو_كراش_ستاك_راو_كراش_ستاك_سيرتش_أول_ابيرانك": "la_panic.data_structure.raw_crash_stack.RawCrashStack.search_first_appearance",
    "لا_بانيك_بيانات_ستروكتور_راو_كراش_ستاك_راو_كراش_ستاك_قيمة_ين_فهرس": "la_panic.data_structure.raw_crash_stack.RawCrashStack.value_in_index",
    "لا_بانيك_بيانات_ستروكتور_راو_كراش_ستاك_ريتشيد_نهاية_من_ستاك": "la_panic.data_structure.raw_crash_stack.ReachedEndOfStack",
    "لا_بانيك_بيانات_ستروكتور_راو_كراش_ستاك_قيمة_نوت_يكسيست_ين_ستاك": "la_panic.data_structure.raw_crash_stack.ValueNotExistInStack",
    "لا_بانيك_بيانات_ستروكتور_راو_كراش_ستاك_يمبتي_راو_كراش_ستاك": "la_panic.data_structure.raw_crash_stack.EmptyRawCrashStack",
    "لا_بانيك_وتيليتيس_ابل_تاريخ_وقت_ابل_تاريخ_وقت": "la_panic.utilities.apple_date_time.AppleDateTime",
    "لا_بانيك_وتيليتيس_ابل_تاريخ_وقت_ابل_تاريخ_وقت_تاريخ_ووقت": "la_panic.utilities.apple_date_time.AppleDateTime.datetime",
    "لا_بانيك_وتيليتيس_ديسيجن_باتيرن_سينجليتون_سينجليتون": "la_panic.utilities.design_pattern.singleton.Singleton",
    "لا_بانيك_وتيليتيس_ديسيجن_باتيرن_يتيريتابل_ويث_آخر_وبجيكت_سيجنال_سيجنال_آخر": "la_panic.utilities.design_pattern.iteretable_with_last_object_signal.signal_last",
    "لا_بانيك_وتيليتيس_ديفيك_أنواع_ي_فون_موديل": "la_panic.utilities.device_types.iPhoneModel",
    "لا_بانيك_وتيليتيس_ديفيك_أنواع_ي_فون_موديلس": "la_panic.utilities.device_types.iPhoneModels",
    "لا_بانيك_وتيليتيس_ديفيك_أنواع_ي_فون_موديلس_جلب_موديل": "la_panic.utilities.device_types.iPhoneModels.get_model",
}

LA_PANIC_CONSTS = {
}

IMPORT_MODULES = ['la_panic', 'la_panic.data_structure.raw_crash_stack', 'la_panic.panic_parser.addresses.address_formater', 'la_panic.panic_parser.addresses.address_symbol_mapper', 'la_panic.panic_parser.addresses.la_address', 'la_panic.panic_parser.backtrace', 'la_panic.panic_parser.bug_type', 'la_panic.panic_parser.core_state.abstract_core_state', 'la_panic.panic_parser.core_state.core_state', 'la_panic.panic_parser.core_state.crashed_core_state', 'la_panic.panic_parser.exception', 'la_panic.panic_parser.kernel_panic', 'la_panic.panic_parser.kernel_panic_full_type', 'la_panic.panic_parser.kext', 'la_panic.panic_parser.memory_status', 'la_panic.panic_parser.panic_parser', 'la_panic.panic_parser.panic_specific.kernel_force_reset_panic', 'la_panic.panic_parser.panic_specific.kernel_full_panic', 'la_panic.panic_parser.panic_specific.kernel_specific_base', 'la_panic.panic_parser.process_list', 'la_panic.panic_parser.sliders', 'la_panic.panic_parser.socd_container', 'la_panic.panic_parser.system.system_manager', 'la_panic.panic_parser.versions', 'la_panic.panic_parser.zone', 'la_panic.utilities.apple_date_time', 'la_panic.utilities.design_pattern.iteretable_with_last_object_signal', 'la_panic.utilities.design_pattern.singleton', 'la_panic.utilities.device_types']
IMPORT_CHECK = r"(?<![\w.])(?:la_panic)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LA_PANIC_HELP = [
    "# la_panic - مكتبة la_panic للغة APL",
]

_LA_PANIC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _la_panic_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LA_PANIC_CONSTS:
        return LA_PANIC_CONSTS[word]
    if word in LA_PANIC_FUNCS:
        return LA_PANIC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LA_PANIC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LA_PANIC_TOKEN.sub(_la_panic_replace, text)
