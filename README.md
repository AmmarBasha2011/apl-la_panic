# مكتبة la_panic للغة APL

مكتبة la_panic للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `la_panic`.

## التثبيت

```
عمار مكتبة تحميل la_panic
```

أو من داخل مشروعك:

```apl
استورد la_panic
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `la_panic`، فلازم تكون متسطبة:

```
pip install la-panic
```

## الكلمات اللي بتضيفها

**76 عنصراً عربياً** (الدوال: 76، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `لا_بانيك_بانيك_بارسير_ادريسيس_ادريس_سيمبول_مابير_ادريس_سيمبول_مابير` | `la_panic.panic_parser.addresses.address_symbol_mapper.AddressSymbolMapper` | دالة |
| `لا_بانيك_بانيك_بارسير_ادريسيس_ادريس_سيمبول_مابير_ادريس_سيمبول_مابير_ادريس_اسم` | `la_panic.panic_parser.addresses.address_symbol_mapper.AddressSymbolMapper.address_name` | دالة |
| `لا_بانيك_بانيك_بارسير_ادريسيس_ادريس_سيمبول_مابير_ادريس_سيمبول_مابير_بارس` | `la_panic.panic_parser.addresses.address_symbol_mapper.AddressSymbolMapper.parse` | دالة |
| `لا_بانيك_بانيك_بارسير_ادريسيس_ادريس_فورماتير_ريفورمات_ريجيستير_قيمة_إلى_فيت` | `la_panic.panic_parser.addresses.address_formater.reformat_register_value_to_fit` | دالة |
| `لا_بانيك_بانيك_بارسير_ادريسيس_لا_ادريس_لا_ادريس` | `la_panic.panic_parser.addresses.la_address.LaAddress` | دالة |
| `لا_بانيك_بانيك_بارسير_ادريسيس_لا_ادريس_وسير_ديفينيد_ادريس_ماناجير` | `la_panic.panic_parser.addresses.la_address.UserDefinedAddressManager` | دالة |
| `لا_بانيك_بانيك_بارسير_استثناء_لا_بانيك_استثناء` | `la_panic.panic_parser.exception.LaPanicException` | دالة |
| `لا_بانيك_بانيك_بارسير_باكتراك_استدعاء_ستاك_ليفيل` | `la_panic.panic_parser.backtrace.CallStackLevel` | دالة |
| `لا_بانيك_بانيك_بارسير_باكتراك_باكتراك` | `la_panic.panic_parser.backtrace.Backtrace` | دالة |
| `لا_بانيك_بانيك_بارسير_باكتراك_باكتراك_جسون` | `la_panic.panic_parser.backtrace.Backtrace.json` | دالة |
| `لا_بانيك_بانيك_بارسير_بانيك_بارسير_بارس_بانيك` | `la_panic.panic_parser.panic_parser.parse_panic` | دالة |
| `لا_بانيك_بانيك_بارسير_بانيك_سبيسيفيك_كيرنيل_سبيسيفيك_أساس_كيرنيل_سبيسيفيك_أساس` | `la_panic.panic_parser.panic_specific.kernel_specific_base.KernelSpecificBase` | دالة |
| `لا_بانيك_بانيك_بارسير_بانيك_سبيسيفيك_كيرنيل_سبيسيفيك_أساس_كيرنيل_سبيسيفيك_أساس_بارس_كوريس_حالة` | `la_panic.panic_parser.panic_specific.kernel_specific_base.KernelSpecificBase.parse_cores_state` | دالة |
| `لا_بانيك_بانيك_بارسير_بانيك_سبيسيفيك_كيرنيل_سبيسيفيك_أساس_كيرنيل_سبيسيفيك_أساس_كور_ريتيريد_ينستروكتيون` | `la_panic.panic_parser.panic_specific.kernel_specific_base.KernelSpecificBase.core_retired_instruction` | دالة |
| `لا_بانيك_بانيك_بارسير_بانيك_سبيسيفيك_كيرنيل_سبيسيفيك_أساس_كيرنيل_سبيسيفيك_بانيك` | `la_panic.panic_parser.panic_specific.kernel_specific_base.KernelSpecificPanic` | دالة |
| `لا_بانيك_بانيك_بارسير_بانيك_سبيسيفيك_كيرنيل_سبيسيفيك_أساس_كيرنيل_سبيسيفيك_بانيك_بارس_اديتيونال_معلومات` | `la_panic.panic_parser.panic_specific.kernel_specific_base.KernelSpecificPanic.parse_additional_info` | دالة |
| `لا_بانيك_بانيك_بارسير_بانيك_سبيسيفيك_كيرنيل_فورك_ريسيت_بانيك_كيرنيل_فورك_ريسيت_اديتيونال_معلومات` | `la_panic.panic_parser.panic_specific.kernel_force_reset_panic.KernelForceResetAdditionalInfo` | دالة |
| `لا_بانيك_بانيك_بارسير_بانيك_سبيسيفيك_كيرنيل_فورك_ريسيت_بانيك_كيرنيل_فورك_ريسيت_اديتيونال_معلومات_بارس_اديتيونال_معلومات` | `la_panic.panic_parser.panic_specific.kernel_force_reset_panic.KernelForceResetAdditionalInfo.parse_additional_info` | دالة |
| `لا_بانيك_بانيك_بارسير_بانيك_سبيسيفيك_كيرنيل_فورك_ريسيت_بانيك_كيرنيل_فورك_ريسيت_اديتيونال_معلومات_كيكستس_ين_باكتراك` | `la_panic.panic_parser.panic_specific.kernel_force_reset_panic.KernelForceResetAdditionalInfo.kexts_in_backtrace` | دالة |
| `لا_بانيك_بانيك_بارسير_بانيك_سبيسيفيك_كيرنيل_فول_بانيك_كيرنيل_فول_بانيك_اديتيونال_معلومات` | `la_panic.panic_parser.panic_specific.kernel_full_panic.KernelFullPanicAdditionalInfo` | دالة |
| `لا_بانيك_بانيك_بارسير_بانيك_سبيسيفيك_كيرنيل_فول_بانيك_كيرنيل_فول_بانيك_اديتيونال_معلومات_بارس_اديتيونال_معلومات` | `la_panic.panic_parser.panic_specific.kernel_full_panic.KernelFullPanicAdditionalInfo.parse_additional_info` | دالة |
| `لا_بانيك_بانيك_بارسير_بروسيس_قائمة_بروسيس` | `la_panic.panic_parser.process_list.Process` | دالة |
| `لا_بانيك_بانيك_بارسير_بروسيس_قائمة_بروسيس_قائمة` | `la_panic.panic_parser.process_list.ProcessList` | دالة |
| `لا_بانيك_بانيك_بارسير_بروسيس_قائمة_ثريد` | `la_panic.panic_parser.process_list.Thread` | دالة |
| `لا_بانيك_بانيك_بارسير_بروسيس_قائمة_ثريد_حالة` | `la_panic.panic_parser.process_list.ThreadState` | دالة |
| `لا_بانيك_بانيك_بارسير_بوج_نوع_بوج_نوع` | `la_panic.panic_parser.bug_type.BugType` | دالة |
| `لا_بانيك_بانيك_بارسير_زون_زون_معلومات` | `la_panic.panic_parser.zone.ZoneInfo` | دالة |
| `لا_بانيك_بانيك_بارسير_زون_زون_معلومات_هيكس_مدى` | `la_panic.panic_parser.zone.ZoneInfoHexRange` | دالة |
| `لا_بانيك_بانيك_بارسير_سليديرس_كيرنيل_سليديرس` | `la_panic.panic_parser.sliders.KernelSliders` | دالة |
| `لا_بانيك_بانيك_بارسير_سليديرس_كيرنيل_سليديرس_جسون` | `la_panic.panic_parser.sliders.KernelSliders.json` | دالة |
| `لا_بانيك_بانيك_بارسير_سوكد_كونتينير_SOCD_كونتينير` | `la_panic.panic_parser.socd_container.SOCDContainer` | دالة |
| `لا_بانيك_بانيك_بارسير_سيستيم_سيستيم_ماناجير_سيستيم_ديبيندينسي` | `la_panic.panic_parser.system.system_manager.SystemDependency` | دالة |
| `لا_بانيك_بانيك_بارسير_سيستيم_سيستيم_ماناجير_سيستيم_ماناجير` | `la_panic.panic_parser.system.system_manager.SystemManager` | دالة |
| `لا_بانيك_بانيك_بارسير_سيستيم_سيستيم_ماناجير_سيستيم_ماناجير_كيرنيل_ذاكرة_مؤقتة_باسيد_ادريس` | `la_panic.panic_parser.system.system_manager.SystemManager.kernel_cache_based_address` | دالة |
| `لا_بانيك_بانيك_بارسير_فيرسيونس_كيرنيل_بانيك_فيرسيونس` | `la_panic.panic_parser.versions.KernelPanicVersions` | دالة |
| `لا_بانيك_بانيك_بارسير_فيرسيونس_كيرنيل_فيرسيون` | `la_panic.panic_parser.versions.KernelVersion` | دالة |
| `لا_بانيك_بانيك_بارسير_فيرسيونس_ميتاداتا_IOS_فيرسيون` | `la_panic.panic_parser.versions.MetadataIOSVersion` | دالة |
| `لا_بانيك_بانيك_بارسير_كور_حالة_كراشيد_كور_حالة_كراشيد_كور_حالة` | `la_panic.panic_parser.core_state.crashed_core_state.CrashedCoreState` | دالة |
| `لا_بانيك_بانيك_بارسير_كور_حالة_كور_حالة_كور_حالة` | `la_panic.panic_parser.core_state.core_state.CoreState` | دالة |
| `لا_بانيك_بانيك_بارسير_كور_حالة_كور_حالة_كور_معلومات` | `la_panic.panic_parser.core_state.core_state.CoreInfo` | دالة |
| `لا_بانيك_بانيك_بارسير_كور_حالة_كور_حالة_كور_معلومات_جسون` | `la_panic.panic_parser.core_state.core_state.CoreInfo.json` | دالة |
| `لا_بانيك_بانيك_بارسير_كور_حالة_مجرد_كور_حالة_مجرد_كور_حالة` | `la_panic.panic_parser.core_state.abstract_core_state.AbstractCoreState` | دالة |
| `لا_بانيك_بانيك_بارسير_كور_حالة_مجرد_كور_حالة_مجرد_كور_حالة_ريجيستيرس` | `la_panic.panic_parser.core_state.abstract_core_state.AbstractCoreState.registers` | دالة |
| `لا_بانيك_بانيك_بارسير_كيرنيل_بانيك_فول_نوع_كيرنيل_بانيك_فول_نوع` | `la_panic.panic_parser.kernel_panic_full_type.KernelPanicFullType` | دالة |
| `لا_بانيك_بانيك_بارسير_كيرنيل_بانيك_فول_نوع_كيرنيل_بانيك_فول_نوع_بارس_كيرنيل_بانيك_اديتيونال_معلومات` | `la_panic.panic_parser.kernel_panic_full_type.KernelPanicFullType.parse_kernel_panic_additional_info` | دالة |
| `لا_بانيك_بانيك_بارسير_كيرنيل_بانيك_كيرنيل_بانيك` | `la_panic.panic_parser.kernel_panic.KernelPanic` | دالة |
| `لا_بانيك_بانيك_بارسير_كيرنيل_بانيك_كيرنيل_بانيك_جسون` | `la_panic.panic_parser.kernel_panic.KernelPanic.json` | دالة |
| `لا_بانيك_بانيك_بارسير_كيرنيل_بانيك_كيرنيل_بانيك_ميتاداتا` | `la_panic.panic_parser.kernel_panic.KernelPanicMetadata` | دالة |
| `لا_بانيك_بانيك_بارسير_كيرنيل_بانيك_ونسوبورتيد_بوج_نوع_استثناء` | `la_panic.panic_parser.kernel_panic.UnsupportedBugTypeException` | دالة |
| `لا_بانيك_بانيك_بارسير_كيرنيل_بانيك_يكستينديد_كيرنيل_بانيك` | `la_panic.panic_parser.kernel_panic.ExtendedKernelPanic` | دالة |
| `لا_بانيك_بانيك_بارسير_كيرنيل_بانيك_يكستينديد_كيرنيل_بانيك_إنشاء_اديتيونال_معلومات` | `la_panic.panic_parser.kernel_panic.ExtendedKernelPanic.create_additional_info` | دالة |
| `لا_بانيك_بانيك_بارسير_كيكست_كيكست_معلومات` | `la_panic.panic_parser.kext.KextInfo` | دالة |
| `لا_بانيك_بانيك_بارسير_كيكست_كيكست_ين_باكتراك_ديبيندينسيس` | `la_panic.panic_parser.kext.KextInBacktraceDependencies` | دالة |
| `لا_بانيك_بانيك_بارسير_كيكست_لوديد_كيكست_معلومات` | `la_panic.panic_parser.kext.LoadedKextInfo` | دالة |
| `لا_بانيك_بانيك_بارسير_كيكست_لوديد_كيكست_معلومات_جسون` | `la_panic.panic_parser.kext.LoadedKextInfo.json` | دالة |
| `لا_بانيك_بانيك_بارسير_ميموري_ستاتوس_باجيس_معلومات` | `la_panic.panic_parser.memory_status.PagesInfo` | دالة |
| `لا_بانيك_بانيك_بارسير_ميموري_ستاتوس_ميموري_ستاتوس` | `la_panic.panic_parser.memory_status.MemoryStatus` | دالة |
| `لا_بانيك_بيانات_ستروكتور_راو_كراش_ستاك_راو_كراش_ستاك` | `la_panic.data_structure.raw_crash_stack.RawCrashStack` | دالة |
| `لا_بانيك_بيانات_ستروكتور_راو_كراش_ستاك_راو_كراش_ستاك_اسحب` | `la_panic.data_structure.raw_crash_stack.RawCrashStack.pop` | دالة |
| `لا_بانيك_بيانات_ستروكتور_راو_كراش_ستاك_راو_كراش_ستاك_اسحب_قيمة_فروم_مفتاح_قيمة_زوج` | `la_panic.data_structure.raw_crash_stack.RawCrashStack.pop_value_from_key_value_pair` | دالة |
| `لا_بانيك_بيانات_ستروكتور_راو_كراش_ستاك_راو_كراش_ستاك_اسحب_هيكس_قيمة_فروم_مفتاح_قيمة_زوج` | `la_panic.data_structure.raw_crash_stack.RawCrashStack.pop_hex_value_from_key_value_pair` | دالة |
| `لا_بانيك_بيانات_ستروكتور_راو_كراش_ستاك_راو_كراش_ستاك_اسحب_واحد` | `la_panic.data_structure.raw_crash_stack.RawCrashStack.pop_one` | دالة |
| `لا_بانيك_بيانات_ستروكتور_راو_كراش_ستاك_راو_كراش_ستاك_اسحب_ونتيل_سطر_كونتينينج` | `la_panic.data_structure.raw_crash_stack.RawCrashStack.pop_until_line_containing` | دالة |
| `لا_بانيك_بيانات_ستروكتور_راو_كراش_ستاك_راو_كراش_ستاك_توب` | `la_panic.data_structure.raw_crash_stack.RawCrashStack.top` | دالة |
| `لا_بانيك_بيانات_ستروكتور_راو_كراش_ستاك_راو_كراش_ستاك_سيرتش_أول_ابيرانك` | `la_panic.data_structure.raw_crash_stack.RawCrashStack.search_first_appearance` | دالة |
| `لا_بانيك_بيانات_ستروكتور_راو_كراش_ستاك_راو_كراش_ستاك_قيمة_ين_فهرس` | `la_panic.data_structure.raw_crash_stack.RawCrashStack.value_in_index` | دالة |
| `لا_بانيك_بيانات_ستروكتور_راو_كراش_ستاك_ريتشيد_نهاية_من_ستاك` | `la_panic.data_structure.raw_crash_stack.ReachedEndOfStack` | دالة |
| `لا_بانيك_بيانات_ستروكتور_راو_كراش_ستاك_قيمة_نوت_يكسيست_ين_ستاك` | `la_panic.data_structure.raw_crash_stack.ValueNotExistInStack` | دالة |
| `لا_بانيك_بيانات_ستروكتور_راو_كراش_ستاك_يمبتي_راو_كراش_ستاك` | `la_panic.data_structure.raw_crash_stack.EmptyRawCrashStack` | دالة |
| `لا_بانيك_وتيليتيس_ابل_تاريخ_وقت_ابل_تاريخ_وقت` | `la_panic.utilities.apple_date_time.AppleDateTime` | دالة |
| `لا_بانيك_وتيليتيس_ابل_تاريخ_وقت_ابل_تاريخ_وقت_تاريخ_ووقت` | `la_panic.utilities.apple_date_time.AppleDateTime.datetime` | دالة |
| `لا_بانيك_وتيليتيس_ديسيجن_باتيرن_سينجليتون_سينجليتون` | `la_panic.utilities.design_pattern.singleton.Singleton` | دالة |
| `لا_بانيك_وتيليتيس_ديسيجن_باتيرن_يتيريتابل_ويث_آخر_وبجيكت_سيجنال_سيجنال_آخر` | `la_panic.utilities.design_pattern.iteretable_with_last_object_signal.signal_last` | دالة |
| `لا_بانيك_وتيليتيس_ديفيك_أنواع_ي_فون_موديل` | `la_panic.utilities.device_types.iPhoneModel` | دالة |
| `لا_بانيك_وتيليتيس_ديفيك_أنواع_ي_فون_موديلس` | `la_panic.utilities.device_types.iPhoneModels` | دالة |
| `لا_بانيك_وتيليتيس_ديفيك_أنواع_ي_فون_موديلس_جلب_موديل` | `la_panic.utilities.device_types.iPhoneModels.get_model` | دالة |
