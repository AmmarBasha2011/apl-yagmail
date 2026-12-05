"""مولّد تلقائياً — مكتبة yagmail لـ APL.

مكتبة yagmail للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية yagmail، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

YAGMAIL_FUNCS = {
    "ياجميل_اسينك_كور_يو_اسينك_كلينت": "yagmail.async_core.aio.AsyncClient",
    "ياجميل_اسينك_كور_يو_اسينك_كلينت_أغلق": "yagmail.async_core.aio.AsyncClient.close",
    "ياجميل_اسينك_كور_يو_اسينك_كلينت_اكلوس": "yagmail.async_core.aio.AsyncClient.aclose",
    "ياجميل_اسينك_كور_يو_اسينك_كلينت_سيند": "yagmail.async_core.aio.AsyncClient.send",
    "ياجميل_اسينك_كور_يو_اسينك_كلينت_سيند_ونسينت": "yagmail.async_core.aio.AsyncClient.send_unsent",
    "ياجميل_اسينك_كور_يو_اسينك_كلينت_لوجين": "yagmail.async_core.aio.AsyncClient.login",
    "ياجميل_اسينك_كور_يو_راو_اسينك_SMTP": "yagmail.async_core.aio.RawAsyncSMTP",
    "ياجميل_اسينك_كور_يو_راو_اسينك_SMTP_أغلق": "yagmail.async_core.aio.RawAsyncSMTP.close",
    "ياجميل_اسينك_كور_يو_راو_اسينك_SMTP_اقرأ_ريسبونس": "yagmail.async_core.aio.RawAsyncSMTP.read_response",
    "ياجميل_اسينك_كور_يو_راو_اسينك_SMTP_ستارتلس": "yagmail.async_core.aio.RawAsyncSMTP.starttls",
    "ياجميل_اسينك_كور_يو_راو_اسينك_SMTP_سيندميل": "yagmail.async_core.aio.RawAsyncSMTP.sendmail",
    "ياجميل_اسينك_كور_يو_راو_اسينك_SMTP_كونيكت": "yagmail.async_core.aio.RawAsyncSMTP.connect",
    "ياجميل_اسينك_كور_يو_راو_اسينك_SMTP_كويت": "yagmail.async_core.aio.RawAsyncSMTP.quit",
    "ياجميل_اسينك_كور_يو_راو_اسينك_SMTP_لوجين": "yagmail.async_core.aio.RawAsyncSMTP.login",
    "ياجميل_اسينك_كور_يو_راو_اسينك_SMTP_لوجين_وث_2": "yagmail.async_core.aio.RawAsyncSMTP.login_oauth2",
    "ياجميل_اسينك_كور_يو_راو_اسينك_SMTP_يهلو": "yagmail.async_core.aio.RawAsyncSMTP.ehlo",
    "ياجميل_اسينك_كور_يو_وبجراد_إلى_تلس": "yagmail.async_core.aio.upgrade_to_tls",
    "ياجميل_باسورد_ريجيستير": "yagmail.password.register",
    "ياجميل_باسورد_هاندل_باسورد": "yagmail.password.handle_password",
    "ياجميل_خطأ_ياج_ادريس_خطأ": "yagmail.error.YagAddressError",
    "ياجميل_خطأ_ياج_كونيكتيون_كلوسيد": "yagmail.error.YagConnectionClosed",
    "ياجميل_خطأ_ياج_ينفاليد_يميل_ادريس": "yagmail.error.YagInvalidEmailAddress",
    "ياجميل_دكيم_DKIM": "yagmail.dkim.DKIM",
    "ياجميل_دكيم_أضف_دكيم_سيج_إلى_ميساج": "yagmail.dkim.add_dkim_sig_to_message",
    "ياجميل_سجل_جلب_لوجير": "yagmail.log.get_logger",
    "ياجميل_سيندير_كلينت": "yagmail.sender.Client",
    "ياجميل_سيندير_كلينت_أغلق": "yagmail.sender.Client.close",
    "ياجميل_سيندير_كلينت_بريبار_سيند": "yagmail.sender.Client.prepare_send",
    "ياجميل_سيندير_كلينت_جلب_وث_نص": "yagmail.sender.Client.get_oauth_string",
    "ياجميل_سيندير_كلينت_سيند": "yagmail.sender.Client.send",
    "ياجميل_سيندير_كلينت_سيند_ونسينت": "yagmail.sender.Client.send_unsent",
    "ياجميل_سيندير_كلينت_ضبط_تسجيل": "yagmail.sender.Client.set_logging",
    "ياجميل_سيندير_كلينت_فيدباك": "yagmail.sender.Client.feedback",
    "ياجميل_سيندير_كلينت_لوجين": "yagmail.sender.Client.login",
    "ياجميل_سيندير_كلينت_هاندل_باسورد": "yagmail.sender.Client.handle_password",
    "ياجميل_فاليدات_فاليدات_يميل_ويث_ريجيكس": "yagmail.validate.validate_email_with_regex",
    "ياجميل_ميساج_بريبار_كونتينتس": "yagmail.message.prepare_contents",
    "ياجميل_ميساج_بريبار_ميساج": "yagmail.message.prepare_message",
    "ياجميل_ميساج_جلب_ميم_وبجيكت": "yagmail.message.get_mime_object",
    "ياجميل_ميساج_دت_كونفيرتير": "yagmail.message.dt_converter",
    "ياجميل_ميساج_سيرياليز_وبجيكت": "yagmail.message.serialize_object",
    "ياجميل_هيديرس_أضف_ريسيبينتس_هيديرس": "yagmail.headers.add_recipients_headers",
    "ياجميل_هيديرس_أضف_سوبجيكت": "yagmail.headers.add_subject",
    "ياجميل_هيديرس_أضف_ميساج_يد": "yagmail.headers.add_message_id",
    "ياجميل_هيديرس_ريسولف_ادريسيس": "yagmail.headers.resolve_addresses",
    "ياجميل_هيديرس_ماك_ادر_الياس_تارجيت": "yagmail.headers.make_addr_alias_target",
    "ياجميل_هيديرس_ماك_ادر_الياس_وسير": "yagmail.headers.make_addr_alias_user",
    "ياجميل_وتيلس_جد_وسير_هوم_مسار": "yagmail.utils.find_user_home_path",
    "ياجميل_وتيلس_راو": "yagmail.utils.raw",
    "ياجميل_وتيلس_ينلين": "yagmail.utils.inline",
    "ياجميل_وث_2_استدعاء_اوثوريز_توكينس": "yagmail.oauth2.call_authorize_tokens",
    "ياجميل_وث_2_استدعاء_ريفريش_توكين": "yagmail.oauth2.call_refresh_token",
    "ياجميل_وث_2_جلب_اوثوريزاتيون": "yagmail.oauth2.get_authorization",
    "ياجميل_وث_2_جلب_وث_2_معلومات": "yagmail.oauth2.get_oauth2_info",
    "ياجميل_وث_2_جلب_وث_نص": "yagmail.oauth2.get_oauth_string",
    "ياجميل_وث_2_جينيرات_بيرميسيون_ورل": "yagmail.oauth2.generate_permission_url",
    "ياجميل_وث_2_جينيرات_وث_2_نص": "yagmail.oauth2.generate_oauth2_string",
    "ياجميل_وث_2_ريفريش_اوثوريزاتيون": "yagmail.oauth2.refresh_authorization",
    "ياجميل_وث_2_كوماند_إلى_ورل": "yagmail.oauth2.command_to_url",
    "ياجميل_وث_2_ورل_فورمات_بارامس": "yagmail.oauth2.url_format_params",
}

YAGMAIL_CONSTS = {
    "ياجميل_فاليدات_ADDR_SPEC": "yagmail.validate.ADDR_SPEC",
    "ياجميل_فاليدات_ATEXT": "yagmail.validate.ATEXT",
    "ياجميل_فاليدات_ATOM": "yagmail.validate.ATOM",
    "ياجميل_فاليدات_CFWS": "yagmail.validate.CFWS",
    "ياجميل_فاليدات_CRLF": "yagmail.validate.CRLF",
    "ياجميل_فاليدات_CTEXT": "yagmail.validate.CTEXT",
    "ياجميل_فاليدات_DOT_ATOM": "yagmail.validate.DOT_ATOM",
    "ياجميل_فاليدات_DOT_ATOM_TEXT": "yagmail.validate.DOT_ATOM_TEXT",
    "ياجميل_فاليدات_DTEXT": "yagmail.validate.DTEXT",
    "ياجميل_فاليدات_FWS": "yagmail.validate.FWS",
    "ياجميل_فاليدات_LOCAL_PART": "yagmail.validate.LOCAL_PART",
    "ياجميل_فاليدات_NO_WS_CTL": "yagmail.validate.NO_WS_CTL",
    "ياجميل_فاليدات_QTEXT": "yagmail.validate.QTEXT",
    "ياجميل_فاليدات_VALID_ادريس_ريجيكسب": "yagmail.validate.VALID_ADDRESS_REGEXP",
    "ياجميل_فاليدات_WSP": "yagmail.validate.WSP",
    "ياجميل_فاليدات_دكونتينت": "yagmail.validate.DCONTENT",
    "ياجميل_فاليدات_دومين": "yagmail.validate.DOMAIN",
    "ياجميل_فاليدات_دومين_ليتيرال": "yagmail.validate.DOMAIN_LITERAL",
    "ياجميل_فاليدات_قكونتينت": "yagmail.validate.QCONTENT",
    "ياجميل_فاليدات_كوتيد_PAIR": "yagmail.validate.QUOTED_PAIR",
    "ياجميل_فاليدات_كوتيد_نص": "yagmail.validate.QUOTED_STRING",
    "ياجميل_فاليدات_كومينت": "yagmail.validate.COMMENT",
    "ياجميل_فاليدات_كونتينت": "yagmail.validate.CCONTENT",
    "ياجميل_وث_2_جوجل_اكاونتس_BASE_URL": "yagmail.oauth2.GOOGLE_ACCOUNTS_BASE_URL",
    "ياجميل_وث_2_ريديريكت_URI": "yagmail.oauth2.REDIRECT_URI",
}

IMPORT_MODULES = ['yagmail', 'yagmail.async_core.aio', 'yagmail.dkim', 'yagmail.error', 'yagmail.headers', 'yagmail.log', 'yagmail.message', 'yagmail.oauth2', 'yagmail.password', 'yagmail.sender', 'yagmail.utils', 'yagmail.validate']
IMPORT_CHECK = r"(?<![\w.])(?:yagmail)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

YAGMAIL_HELP = [
    "# yagmail - مكتبة yagmail للغة APL",
]

_YAGMAIL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _yagmail_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in YAGMAIL_CONSTS:
        return YAGMAIL_CONSTS[word]
    if word in YAGMAIL_FUNCS:
        return YAGMAIL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def YAGMAIL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _YAGMAIL_TOKEN.sub(_yagmail_replace, text)
