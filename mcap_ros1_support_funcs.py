"""مولّد تلقائياً — مكتبة mcap_ros1_support لـ APL.

مكتبة mcap_ros1 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mcap_ros1، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MCAP_ROS1_SUPPORT_FUNCS = {
    "مكاب_روس_1_ديكودير_ديكودير": "mcap_ros1.decoder.Decoder",
    "مكاب_روس_1_ديكودير_ديكودير_ديكود": "mcap_ros1.decoder.Decoder.decode",
    "مكاب_روس_1_ديكودير_ديكودير_فاكتوري": "mcap_ros1.decoder.DecoderFactory",
    "مكاب_روس_1_ديكودير_ديكودير_فاكتوري_ديكودير_فور": "mcap_ros1.decoder.DecoderFactory.decoder_for",
    "مكاب_روس_1_ديكودير_مكاب_ROS_1_ديكود_خطأ": "mcap_ros1.decoder.McapROS1DecodeError",
    "مكاب_روس_1_ريدير_اقرأ_روس_1_ميساجيس": "mcap_ros1.reader.read_ros1_messages",
    "مكاب_روس_1_ريدير_مكاب_ROS_1_ميساج": "mcap_ros1.reader.McapROS1Message",
    "مكاب_روس_1_وريتير_وريتير": "mcap_ros1.writer.Writer",
    "مكاب_روس_1_وريتير_وريتير_أضف_اتاتشمينت": "mcap_ros1.writer.Writer.add_attachment",
    "مكاب_روس_1_وريتير_وريتير_أضف_ميتاداتا": "mcap_ros1.writer.Writer.add_metadata",
    "مكاب_روس_1_وريتير_وريتير_اكتب_ميساج": "mcap_ros1.writer.Writer.write_message",
    "مكاب_روس_1_وريتير_وريتير_فينيش": "mcap_ros1.writer.Writer.finish",
}

MCAP_ROS1_SUPPORT_CONSTS = {
    "مكاب_روس_1_وريتير_MCAP_ليبراري_يدينتيفير": "mcap_ros1.writer.MCAP_LIBRARY_IDENTIFIER",
}

IMPORT_MODULES = ['mcap_ros1', 'mcap_ros1.decoder', 'mcap_ros1.reader', 'mcap_ros1.writer']
IMPORT_CHECK = r"(?<![\w.])(?:mcap_ros1)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MCAP_ROS1_SUPPORT_HELP = [
    "# mcap_ros1_support - مكتبة mcap_ros1 للغة APL",
]

_MCAP_ROS1_SUPPORT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mcap_ros1_support_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MCAP_ROS1_SUPPORT_CONSTS:
        return MCAP_ROS1_SUPPORT_CONSTS[word]
    if word in MCAP_ROS1_SUPPORT_FUNCS:
        return MCAP_ROS1_SUPPORT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MCAP_ROS1_SUPPORT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MCAP_ROS1_SUPPORT_TOKEN.sub(_mcap_ros1_support_replace, text)
