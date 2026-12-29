Last updated: 2026-12-05

# مكتبة pipupgrade للغة APL

مكتبة pipupgrade للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pipupgrade`.

## التثبيت

```
عمار مكتبة تحميل pipupgrade
```

أو من داخل مشروعك:

```apl
استورد pipupgrade
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pipupgrade`، فلازم تكون متسطبة:

```
pip install pipupgrade
```

## الكلمات اللي بتضيفها

**40 عنصراً عربياً** (الدوال: 26، الثوابت: 14).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيبوبجراد_استثناء_بيبوبجراد_خطأ` | `pipupgrade.exception.PipupgradeError` | دالة |
| `بيبوبجراد_استثناء_ديبيندينسي_نوت_فاوند_خطأ` | `pipupgrade.exception.DependencyNotFoundError` | دالة |
| `بيبوبجراد_جلب_فيرسيون_نص` | `pipupgrade.get_version_str` | دالة |
| `بيبوبجراد_ذاكرة_مؤقتة_ذاكرة_مؤقتة` | `pipupgrade.cache.Cache` | دالة |
| `بيبوبجراد_ذاكرة_مؤقتة_ذاكرة_مؤقتة_إنشاء` | `pipupgrade.cache.Cache.create` | دالة |
| `بيبوبجراد_سيمفير_بارس` | `pipupgrade.semver.parse` | دالة |
| `بيبوبجراد_سيمفير_فرق` | `pipupgrade.semver.difference` | دالة |
| `بيبوبجراد_سيمفير_فيرسيون` | `pipupgrade.semver.Version` | دالة |
| `بيبوبجراد_كلي_كوماند` | `pipupgrade.cli.command` | دالة |
| `بيبوبجراد_كوماندس_إلى_بارامس` | `pipupgrade.commands.to_params` | دالة |
| `بيبوبجراد_كوماندس_هيلبير_بيب_وبجراد` | `pipupgrade.commands.helper.pip_upgrade` | دالة |
| `بيبوبجراد_كوماندس_هيلبير_جلب_ريجيستري_فروم_بيب` | `pipupgrade.commands.helper.get_registry_from_pip` | دالة |
| `بيبوبجراد_كوماندس_هيلبير_جلب_ريجيستري_فروم_ريكويريمينتس` | `pipupgrade.commands.helper.get_registry_from_requirements` | دالة |
| `بيبوبجراد_كوماندس_هيلبير_حدّث_بيب` | `pipupgrade.commands.helper.update_pip` | دالة |
| `بيبوبجراد_كوماندس_هيلبير_حدّث_بيبفيل` | `pipupgrade.commands.helper.update_pipfile` | دالة |
| `بيبوبجراد_كوماندس_هيلبير_حدّث_ريجيستري` | `pipupgrade.commands.helper.update_registry` | دالة |
| `بيبوبجراد_كوماندس_وتيل_جمّع_كوماندس` | `pipupgrade.commands.util.group_commands` | دالة |
| `بيبوبجراد_كوماندس_وتيل_كلي_فورمات` | `pipupgrade.commands.util.cli_format` | دالة |
| `بيبوبجراد_كوماندس_يمبورت_ور_ريس` | `pipupgrade.commands.import_or_raise` | دالة |
| `بيبوبجراد_موديل_باكاج_إلى_تاريخ_ووقت` | `pipupgrade.model.package.to_datetime` | دالة |
| `بيبوبجراد_موديل_باكاج_باكاج` | `pipupgrade.model.package.Package` | دالة |
| `بيبوبجراد_موديل_باكاج_باكاج_إلى_قاموس` | `pipupgrade.model.package.Package.to_dict` | دالة |
| `بيبوبجراد_موديل_بروجيكت_بروجيكت` | `pipupgrade.model.project.Project` | دالة |
| `بيبوبجراد_موديل_بروجيكت_بروجيكت_فروم_مسار` | `pipupgrade.model.project.Project.from_path` | دالة |
| `بيبوبجراد_موديل_بروجيكت_جلب_ينكلوديد_ريكويريمينتس` | `pipupgrade.model.project.get_included_requirements` | دالة |
| `بيبوبجراد_موديل_ريجيستري_ريجيستري` | `pipupgrade.model.registry.Registry` | دالة |
| `بيبوبجراد_إعداد_NAME` | `pipupgrade.config.NAME` | ثابت |
| `بيبوبجراد_كلي_BOLD` | `pipupgrade.cli.BOLD` | ثابت |
| `بيبوبجراد_كلي_CLEAR` | `pipupgrade.cli.CLEAR` | ثابت |
| `بيبوبجراد_كلي_CYAN` | `pipupgrade.cli.CYAN` | ثابت |
| `بيبوبجراد_كلي_EX_OK` | `pipupgrade.cli.EX_OK` | ثابت |
| `بيبوبجراد_كلي_GRAY` | `pipupgrade.cli.GRAY` | ثابت |
| `بيبوبجراد_كلي_GREEN` | `pipupgrade.cli.GREEN` | ثابت |
| `بيبوبجراد_كلي_RED` | `pipupgrade.cli.RED` | ثابت |
| `بيبوبجراد_كلي_ورانج` | `pipupgrade.cli.ORANGE` | ثابت |
| `بيبوبجراد_كلي_يلو` | `pipupgrade.cli.YELLOW` | ثابت |
| `بيبوبجراد_كوماندس_NAME` | `pipupgrade.commands.NAME` | ثابت |
| `بيبوبجراد_موديل_باكاج_NAME` | `pipupgrade.model.package.NAME` | ثابت |
| `بيبوبجراد_موديل_بروجيكت_NAME` | `pipupgrade.model.project.NAME` | ثابت |
| `بيبوبجراد_موديل_ريجيستري_NAME` | `pipupgrade.model.registry.NAME` | ثابت |
