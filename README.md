Last updated: 2026-12-05

# مكتبة yagmail للغة APL

مكتبة yagmail للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `yagmail`.

## التثبيت

```
عمار مكتبة تحميل yagmail
```

أو من داخل مشروعك:

```apl
استورد yagmail
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `yagmail`، فلازم تكون متسطبة:

```
pip install yagmail
```

## الكلمات اللي بتضيفها

**85 عنصراً عربياً** (الدوال: 60، الثوابت: 25).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ياجميل_اسينك_كور_يو_اسينك_كلينت` | `yagmail.async_core.aio.AsyncClient` | دالة |
| `ياجميل_اسينك_كور_يو_اسينك_كلينت_أغلق` | `yagmail.async_core.aio.AsyncClient.close` | دالة |
| `ياجميل_اسينك_كور_يو_اسينك_كلينت_اكلوس` | `yagmail.async_core.aio.AsyncClient.aclose` | دالة |
| `ياجميل_اسينك_كور_يو_اسينك_كلينت_سيند` | `yagmail.async_core.aio.AsyncClient.send` | دالة |
| `ياجميل_اسينك_كور_يو_اسينك_كلينت_سيند_ونسينت` | `yagmail.async_core.aio.AsyncClient.send_unsent` | دالة |
| `ياجميل_اسينك_كور_يو_اسينك_كلينت_لوجين` | `yagmail.async_core.aio.AsyncClient.login` | دالة |
| `ياجميل_اسينك_كور_يو_راو_اسينك_SMTP` | `yagmail.async_core.aio.RawAsyncSMTP` | دالة |
| `ياجميل_اسينك_كور_يو_راو_اسينك_SMTP_أغلق` | `yagmail.async_core.aio.RawAsyncSMTP.close` | دالة |
| `ياجميل_اسينك_كور_يو_راو_اسينك_SMTP_اقرأ_ريسبونس` | `yagmail.async_core.aio.RawAsyncSMTP.read_response` | دالة |
| `ياجميل_اسينك_كور_يو_راو_اسينك_SMTP_ستارتلس` | `yagmail.async_core.aio.RawAsyncSMTP.starttls` | دالة |
| `ياجميل_اسينك_كور_يو_راو_اسينك_SMTP_سيندميل` | `yagmail.async_core.aio.RawAsyncSMTP.sendmail` | دالة |
| `ياجميل_اسينك_كور_يو_راو_اسينك_SMTP_كونيكت` | `yagmail.async_core.aio.RawAsyncSMTP.connect` | دالة |
| `ياجميل_اسينك_كور_يو_راو_اسينك_SMTP_كويت` | `yagmail.async_core.aio.RawAsyncSMTP.quit` | دالة |
| `ياجميل_اسينك_كور_يو_راو_اسينك_SMTP_لوجين` | `yagmail.async_core.aio.RawAsyncSMTP.login` | دالة |
| `ياجميل_اسينك_كور_يو_راو_اسينك_SMTP_لوجين_وث_2` | `yagmail.async_core.aio.RawAsyncSMTP.login_oauth2` | دالة |
| `ياجميل_اسينك_كور_يو_راو_اسينك_SMTP_يهلو` | `yagmail.async_core.aio.RawAsyncSMTP.ehlo` | دالة |
| `ياجميل_اسينك_كور_يو_وبجراد_إلى_تلس` | `yagmail.async_core.aio.upgrade_to_tls` | دالة |
| `ياجميل_باسورد_ريجيستير` | `yagmail.password.register` | دالة |
| `ياجميل_باسورد_هاندل_باسورد` | `yagmail.password.handle_password` | دالة |
| `ياجميل_خطأ_ياج_ادريس_خطأ` | `yagmail.error.YagAddressError` | دالة |
| `ياجميل_خطأ_ياج_كونيكتيون_كلوسيد` | `yagmail.error.YagConnectionClosed` | دالة |
| `ياجميل_خطأ_ياج_ينفاليد_يميل_ادريس` | `yagmail.error.YagInvalidEmailAddress` | دالة |
| `ياجميل_دكيم_DKIM` | `yagmail.dkim.DKIM` | دالة |
| `ياجميل_دكيم_أضف_دكيم_سيج_إلى_ميساج` | `yagmail.dkim.add_dkim_sig_to_message` | دالة |
| `ياجميل_سجل_جلب_لوجير` | `yagmail.log.get_logger` | دالة |
| `ياجميل_سيندير_كلينت` | `yagmail.sender.Client` | دالة |
| `ياجميل_سيندير_كلينت_أغلق` | `yagmail.sender.Client.close` | دالة |
| `ياجميل_سيندير_كلينت_بريبار_سيند` | `yagmail.sender.Client.prepare_send` | دالة |
| `ياجميل_سيندير_كلينت_جلب_وث_نص` | `yagmail.sender.Client.get_oauth_string` | دالة |
| `ياجميل_سيندير_كلينت_سيند` | `yagmail.sender.Client.send` | دالة |
| `ياجميل_سيندير_كلينت_سيند_ونسينت` | `yagmail.sender.Client.send_unsent` | دالة |
| `ياجميل_سيندير_كلينت_ضبط_تسجيل` | `yagmail.sender.Client.set_logging` | دالة |
| `ياجميل_سيندير_كلينت_فيدباك` | `yagmail.sender.Client.feedback` | دالة |
| `ياجميل_سيندير_كلينت_لوجين` | `yagmail.sender.Client.login` | دالة |
| `ياجميل_سيندير_كلينت_هاندل_باسورد` | `yagmail.sender.Client.handle_password` | دالة |
| `ياجميل_فاليدات_فاليدات_يميل_ويث_ريجيكس` | `yagmail.validate.validate_email_with_regex` | دالة |
| `ياجميل_ميساج_بريبار_كونتينتس` | `yagmail.message.prepare_contents` | دالة |
| `ياجميل_ميساج_بريبار_ميساج` | `yagmail.message.prepare_message` | دالة |
| `ياجميل_ميساج_جلب_ميم_وبجيكت` | `yagmail.message.get_mime_object` | دالة |
| `ياجميل_ميساج_دت_كونفيرتير` | `yagmail.message.dt_converter` | دالة |
| `ياجميل_ميساج_سيرياليز_وبجيكت` | `yagmail.message.serialize_object` | دالة |
| `ياجميل_هيديرس_أضف_ريسيبينتس_هيديرس` | `yagmail.headers.add_recipients_headers` | دالة |
| `ياجميل_هيديرس_أضف_سوبجيكت` | `yagmail.headers.add_subject` | دالة |
| `ياجميل_هيديرس_أضف_ميساج_يد` | `yagmail.headers.add_message_id` | دالة |
| `ياجميل_هيديرس_ريسولف_ادريسيس` | `yagmail.headers.resolve_addresses` | دالة |
| `ياجميل_هيديرس_ماك_ادر_الياس_تارجيت` | `yagmail.headers.make_addr_alias_target` | دالة |
| `ياجميل_هيديرس_ماك_ادر_الياس_وسير` | `yagmail.headers.make_addr_alias_user` | دالة |
| `ياجميل_وتيلس_جد_وسير_هوم_مسار` | `yagmail.utils.find_user_home_path` | دالة |
| `ياجميل_وتيلس_راو` | `yagmail.utils.raw` | دالة |
| `ياجميل_وتيلس_ينلين` | `yagmail.utils.inline` | دالة |
| `ياجميل_وث_2_استدعاء_اوثوريز_توكينس` | `yagmail.oauth2.call_authorize_tokens` | دالة |
| `ياجميل_وث_2_استدعاء_ريفريش_توكين` | `yagmail.oauth2.call_refresh_token` | دالة |
| `ياجميل_وث_2_جلب_اوثوريزاتيون` | `yagmail.oauth2.get_authorization` | دالة |
| `ياجميل_وث_2_جلب_وث_2_معلومات` | `yagmail.oauth2.get_oauth2_info` | دالة |
| `ياجميل_وث_2_جلب_وث_نص` | `yagmail.oauth2.get_oauth_string` | دالة |
| `ياجميل_وث_2_جينيرات_بيرميسيون_ورل` | `yagmail.oauth2.generate_permission_url` | دالة |
| `ياجميل_وث_2_جينيرات_وث_2_نص` | `yagmail.oauth2.generate_oauth2_string` | دالة |
| `ياجميل_وث_2_ريفريش_اوثوريزاتيون` | `yagmail.oauth2.refresh_authorization` | دالة |
| `ياجميل_وث_2_كوماند_إلى_ورل` | `yagmail.oauth2.command_to_url` | دالة |
| `ياجميل_وث_2_ورل_فورمات_بارامس` | `yagmail.oauth2.url_format_params` | دالة |
| `ياجميل_فاليدات_ADDR_SPEC` | `yagmail.validate.ADDR_SPEC` | ثابت |
| `ياجميل_فاليدات_ATEXT` | `yagmail.validate.ATEXT` | ثابت |
| `ياجميل_فاليدات_ATOM` | `yagmail.validate.ATOM` | ثابت |
| `ياجميل_فاليدات_CFWS` | `yagmail.validate.CFWS` | ثابت |
| `ياجميل_فاليدات_CRLF` | `yagmail.validate.CRLF` | ثابت |
| `ياجميل_فاليدات_CTEXT` | `yagmail.validate.CTEXT` | ثابت |
| `ياجميل_فاليدات_DOT_ATOM` | `yagmail.validate.DOT_ATOM` | ثابت |
| `ياجميل_فاليدات_DOT_ATOM_TEXT` | `yagmail.validate.DOT_ATOM_TEXT` | ثابت |
| `ياجميل_فاليدات_DTEXT` | `yagmail.validate.DTEXT` | ثابت |
| `ياجميل_فاليدات_FWS` | `yagmail.validate.FWS` | ثابت |
| `ياجميل_فاليدات_LOCAL_PART` | `yagmail.validate.LOCAL_PART` | ثابت |
| `ياجميل_فاليدات_NO_WS_CTL` | `yagmail.validate.NO_WS_CTL` | ثابت |
| `ياجميل_فاليدات_QTEXT` | `yagmail.validate.QTEXT` | ثابت |
| `ياجميل_فاليدات_VALID_ادريس_ريجيكسب` | `yagmail.validate.VALID_ADDRESS_REGEXP` | ثابت |
| `ياجميل_فاليدات_WSP` | `yagmail.validate.WSP` | ثابت |
| `ياجميل_فاليدات_دكونتينت` | `yagmail.validate.DCONTENT` | ثابت |
| `ياجميل_فاليدات_دومين` | `yagmail.validate.DOMAIN` | ثابت |
| `ياجميل_فاليدات_دومين_ليتيرال` | `yagmail.validate.DOMAIN_LITERAL` | ثابت |
| `ياجميل_فاليدات_قكونتينت` | `yagmail.validate.QCONTENT` | ثابت |
| `ياجميل_فاليدات_كوتيد_PAIR` | `yagmail.validate.QUOTED_PAIR` | ثابت |
| `ياجميل_فاليدات_كوتيد_نص` | `yagmail.validate.QUOTED_STRING` | ثابت |
| `ياجميل_فاليدات_كومينت` | `yagmail.validate.COMMENT` | ثابت |
| `ياجميل_فاليدات_كونتينت` | `yagmail.validate.CCONTENT` | ثابت |
| `ياجميل_وث_2_جوجل_اكاونتس_BASE_URL` | `yagmail.oauth2.GOOGLE_ACCOUNTS_BASE_URL` | ثابت |
| `ياجميل_وث_2_ريديريكت_URI` | `yagmail.oauth2.REDIRECT_URI` | ثابت |
