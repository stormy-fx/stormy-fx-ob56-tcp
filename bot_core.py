# ═══════════════════════════════════════════════════════════════════════════
#  bot_core.py — STORMY FX | ULTRA PREMIUM TCP BOT
#  OWNER     : STORMY FX
#  DEVELOPER : STORMY FX
#  © 2026 STORMY FX — All rights reserved
# ═══════════════════════════════════════════════════════════════════════════

import asyncio, random, json, os, time, math, pickle, re, sys
import aiohttp
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad

from xC4 import *
from xP import JoinSq, OpenCh, MsqSq, ExitSq, PrOtO
from byte import Encrypt_ID, encrypt_api
try:
    from Pb2 import DEcwHisPErMsG_pb2, sQ_pb2
except ImportError:
    import DEcwHisPErMsG_pb2, sQ_pb2

import urllib3
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# ═══════════════════════════════════════════════════════════════════════════
#  BRANDING
# ═══════════════════════════════════════════════════════════════════════════
OWNER     = "STORMY FX"
DEVELOPER = "STORMY FX"
BRAND     = "STORMY FX"

# Premium color palette
COL_GOLD   = "FFD700"
COL_CYAN   = "00FFFF"
COL_GREEN  = "00FF00"
COL_RED    = "FF0000"
COL_WHITE  = "FFFFFF"
COL_MAG    = "FF69B4"
COL_PURPLE = "9370DB"
COL_BLUE   = "00BFFF"
COL_ORANGE = "FF8C00"
COL_SILVER = "C0C0C0"
COL_PINK   = "FF1493"


def get_random_color():
    return random.choice([
        "[FF0000]", "[00FF00]", "[0000FF]", "[FFFF00]",
        "[FF00FF]", "[00FFFF]", "[FF66CC]", "[FFD700]", "[FFFFFF]",
        "[FFA500]", "[800080]", "[00FF7F]", "[FF1493]",
        "[1E90FF]", "[ADFF2F]", "[DC143C]", "[4B0082]",
        "[7FFF00]", "[FF4500]", "[2E8B57]", "[00BFFF]",
        "[BA55D3]", "[FF69B4]", "[40E0D0]", "[7B68EE]",
        "[8B0000]", "[006400]", "[00008B]", "[2F4F4F]",
        "[191970]", "[800000]", "[008080]", "[ADD8E6]",
        "[90EE90]", "[FFB6C1]", "[E6E6FA]", "[FFFACD]",
        "[F0FFF0]", "[FFE4E1]", "[D8BFD8]", "[39FF14]",
        "[FE019A]", "[00F5FF]", "[BF00FF]", "[FF3131]",
        "[CCFF00]", "[FF10F0]", "[00FFEF]", "[C71585]",
        "[E0115F]", "[B57EDC]", "[FFBF00]", "[DE3163]",
        "[9FE2BF]", "[6495ED]", "[CCCCFF]", "[F4A460]",
        "[FA8072]", "[20B2AA]", "[87CEEB]", "[9370DB]",
        "[FF7F50]", "[6A5ACD]", "[3CB371]", "[A52A2A]",
        "[5F9EA0]", "[D2691E]", "[FF8C00]", "[9932CC]",
        "[8FBC8F]", "[E9967A]", "[00CED1]", "[9400D3]",
        "[FF00FF]", "[66CDAA]", "[000080]", "[BDB76B]",
        "[FFDEAD]", "[FAFAD2]", "[E0FFFF]", "[F5F5DC]",
        "[FF6347]", "[4682B4]", "[EE82EE]", "[9ACD32]",
        "[FFCC00]", "[FF3399]", "[33CCFF]", "[66FF66]",
        "[CC33FF]", "[FF6666]", "[00CC99]", "[3399FF]"
    ])


h1_color = get_random_color()
h2_color = get_random_color()
h3_color = get_random_color()
h4_color = get_random_color()

# ═══════════════════════════════════════════════════════════════════════════
#  GLOBALS
# ═══════════════════════════════════════════════════════════════════════════
SPAM_TARGETS_FILE = "spam_targets.json"
online_writer = None
whisper_writer = None
spam_running = False
SPAM_INTERVAL = 0.5
bot_uid = None
ToKen = None
region = None

# ═══════════════════════════════════════════════════════════════════════════
#  ADMIN CONFIG — Owner + Developer
# ═══════════════════════════════════════════════════════════════════════════
ADMIN_LIST = [
    ("3432603589", "male"),    # OWNER — STORMY FX (personal account)
    ("8598374078", "male"),    # BOT 1
    ("8598383599", "male"),    # BOT 2
    ("8598383777", "male"),    # BOT 3
]
ADMIN_UIDS = {u: g for u, g in ADMIN_LIST if u}
admin_uid = next(iter(ADMIN_UIDS), "8598374078")


def is_admin_uid(check_uid):
    if bot_uid is not None and str(check_uid) == str(bot_uid):
        return True
    return str(check_uid) in ADMIN_UIDS


def admin_honorific(check_uid):
    gender = ADMIN_UIDS.get(str(check_uid), "male")
    return "Ma'am" if gender == "female" else "Sir"


pending_ghost_future = None
ghost_team_id = None
ghost_squad_code = None

spm_tasks = {}
ban_task = None
ban_running = False
ban_targets = set()
evo_cycle_running = False
evo_cycle_task = None
freeze_running = False
freeze_task = None
fast_spam_running = False
fast_spam_task = None
custom_spam_running = False
custom_spam_task = None
msg_spam_running = False
msg_spam_task = None
mg_spam_task = None
reject_spam_running = False
reject_spam_task = None
emote_hijack = True
bot_enabled = True

BOT_UID_FOR_HI = None
BOT_PW_FOR_HI  = None

BLOCK_EMOTE_UID = admin_uid
CACHE_FILE      = "status_cache.pkl"
CACHE_TIMEOUT   = 30

_clan_msg_key = None
_clan_msg_iv = None
_clan_msg_bot_uid = None
_clan_msg_clan_id = None
_clan_message_task = None

BADGE_VALUES = {"s1": 1048576, "s2": 32768, "s3": 2048, "s4": 64, "s5": 262144}
BADGE_REQUESTS = 5
PACKET_DELAY_ULTRA_FAST = 0.1

EVO_IDS = [
    909000063, 909000075, 909040010, 909000081, 909039011,
    909045001, 909038012, 909042008, 909051003, 909035012,
    909000098, 909033002, 909037011, 909049010, 909041005,
    909038010, 909033001, 909035007, 909000090, 909000085,
    909000068, 909056007, 909056011, 909056012, 909056013,
    909056014, 909056015
]

# ═══════════════════════════════════════════════════════════════════════════
#  EMOTE SYSTEMS
# ═══════════════════════════════════════════════════════════════════════════
GENERAL_EMOTES_MAP = {}
EMOTE_MAP          = {}
NAME_TO_EMOTE_ID   = {}
EMOTE_MENU         = {}

try:
    with open("emotes.json", "r", encoding="utf-8") as _f:
        _raw = json.load(_f)
    for _num, _info in _raw.items():
        _id   = int(_info["id"])
        _name = str(_info.get("name", f"emote_{_num}"))
        GENERAL_EMOTES_MAP[str(_num)] = _id
        EMOTE_MAP[int(_num)]          = _id
        EMOTE_MENU[str(_num)]         = _name
        _n = _name.lower().strip()
        if _n and not _n.startswith("emote_") and _n not in NAME_TO_EMOTE_ID:
            NAME_TO_EMOTE_ID[_n] = _id
    print(f"[OK] Loaded {len(GENERAL_EMOTES_MAP)} emotes")
    print(f"[OK] Built {len(NAME_TO_EMOTE_ID)} name->emote mappings")
except Exception as _e:
    print(f"[ERROR] emotes.json load error: {_e}")

try:
    with open("emote_menu.json", "r", encoding="utf-8") as _f:
        EMOTE_MENU = json.load(_f)
except Exception:
    EMOTE_MENU = {}

NAME_EMOTES = {
    "ak": 909000063, "scar": 909000068, "mp40": 909000075,
    "m1014": 909000081, "xm8": 909000085, "famas": 909000090,
    "ump": 909000098, "m1887": 909035007, "woodpecker": 909042008,
    "groza": 909041005, "m4a1": 909033001, "thompson": 909038010,
    "g18": 909038012, "parafal": 909045001, "p90": 909049010,
    "m60": 909051003, "fist": 909037011, "ring": 909050009,
    "heart": 909038004, "love": 909000010, "dance": 909000027,
    "hello": 909000001, "hi": 909000001, "money": 909000129,
    "lol": 909000002, "sad": 909038005, "angry": 909000014,
    "chicken": 909000006, "dab": 909000005, "selfie": 909000040,
    "shower": 909051004, "flower": 909051002, "petals": 909051013,
}
NUMBER_EMOTES = GENERAL_EMOTES_MAP


def get_menu_page(page=1, per_page=5):
    try:
        items = sorted(EMOTE_MENU.items(), key=lambda x: int(x[0]))
    except Exception:
        items = list(EMOTE_MENU.items())

    total_items = len(items)
    if total_items == 0:
        return f"[B][C][{COL_RED}]Emote menu is empty."

    total_pages = max(1, math.ceil(total_items / per_page))
    try:
        page = int(page)
    except Exception:
        page = 1
    page = max(1, min(page, total_pages))

    start = (page - 1) * per_page
    end   = start + per_page

    text  = f"[B][C][{COL_GOLD}]EMOTE MENU {page}/{total_pages}\n"
    text += f"[C][{COL_WHITE}]------------------------\n"
    for num, name in items[start:end]:
        text += f"[C][{COL_WHITE}]{num} -> [{COL_CYAN}]{name}\n"
    text += f"[C][{COL_WHITE}]------------------------\n"

    nav = []
    if page > 1:
        nav.append(f"[{COL_GREEN}]/menu {page-1} <<")
    if page < total_pages:
        nav.append(f"[{COL_GREEN}]/menu {page+1} >>")
    if nav:
        text += f"[C]{'  '.join(nav)}\n"
    return text


# ═══════════════════════════════════════════════════════════════════════════
#  HELPERS
# ═══════════════════════════════════════════════════════════════════════════
def load_spam_targets():
    if os.path.exists(SPAM_TARGETS_FILE):
        with open(SPAM_TARGETS_FILE, "r", encoding="utf-8-sig") as f:
            return set(json.load(f))
    return set()


def save_spam_targets():
    with open(SPAM_TARGETS_FILE, "w") as f:
        json.dump(list(spam_targets), f)


spam_targets = load_spam_targets()


def get_random_avatar():
    return random.choice([
        902050001, 902050002, 902050003, 902039016, 902050004,
        902047011, 902047010, 902049015, 902050006, 902049020
    ])


def get_random_sticker():
    pack_id, start, end = random.choice([
        ("1200000001", 1, 24), ("1200000004", 1, 15), ("1200000002", 1, 13),
    ])
    return f"[1={pack_id}-{random.randint(start, end)}]"


def xMsGFixinG(n):
    return ' '.join(str(n)[i:i + 3] for i in range(0, len(str(n)), 3))


def fix_num(number):
    fixed, count = "", 0
    for char in str(number):
        if char.isdigit():
            count += 1
        fixed += char
        if count == 3:
            fixed += "[c]"
            count = 0
    return fixed


def fixnum(num):
    return "[C]" + "[C]".join(str(num)) + "[C]"


def dec_to_hex(decimal):
    hex_str = hex(decimal)[2:]
    return hex_str.upper() if len(hex_str) % 2 == 0 else '0' + hex_str.upper()


async def encrypt_packet(packet_hex, key, iv):
    cipher = AES.new(key, AES.MODE_CBC, iv)
    return cipher.encrypt(pad(bytes.fromhex(packet_hex), AES.block_size)).hex()


async def nmnmmmmn(packet_hex, key, iv):
    return await encrypt_packet(packet_hex, key, iv)


# ═══════════════════════════════════════════════════════════════════════════
#  AUTH TOKEN BUILDERS
# ═══════════════════════════════════════════════════════════════════════════
def _ob56_suffix(region):
    reg = str(region or 'BD').upper()
    return '19' if reg in ('ID', 'BD') else '14' if reg == 'IND' else '15'


def _to_bytes_key(v):
    if isinstance(v, str):
        try:
            return bytes.fromhex(v)
        except Exception:
            return v.encode()
    return v


def build_ob56_online_auth(account_uid, token, kts, key, iv, region='BD'):
    K, V = _to_bytes_key(key), _to_bytes_key(iv)
    enc_token = AES.new(K, AES.MODE_CBC, V).encrypt(pad(token.encode("utf-8"), 16))
    uid_hex = f"{int(account_uid):016x}"
    ts_hex = f"{int(kts):08x}"
    enc_len = f"{len(enc_token):08x}"
    pkt = bytes.fromhex(f"73{_ob56_suffix(region)}{uid_hex}{ts_hex}00000000{ts_hex}{enc_len}{enc_token.hex()}")
    return pkt, enc_token


def create_auth_token_chat(account_id, jwt_token, timestamp, key, iv, region='BD'):
    try:
        K, V = _to_bytes_key(key), _to_bytes_key(iv)
        ct = AES.new(K, AES.MODE_CBC, V).encrypt(pad(jwt_token.encode('utf-8'), AES.block_size))
        uid_hex = f"{int(account_id):016x}"
        ts_hex = f"{int(timestamp):08x}"
        len_hex = f"{len(ct):08x}"
        return f"92{_ob56_suffix(region)}{uid_hex}{ts_hex}{len_hex}{ct.hex()}"
    except Exception as e:
        print(f"[AUTH TOKEN ERROR] {e}")
        return None


async def _keepalive_loop(writer, reg, interval):
    ka = bytes.fromhex('02' + _ob56_suffix(reg))
    try:
        while True:
            if writer is None or writer.is_closing():
                return
            writer.write(ka)
            await writer.drain()
            await asyncio.sleep(interval)
    except asyncio.CancelledError:
        return
    except Exception:
        return


async def cHTypE(H):
    if not H:
        return 'Squid'
    elif H == 1:
        return 'CLan'
    elif H == 2:
        return 'PrivaTe'


async def DecodeWhisperMessage(hex_packet):
    proto = DEcwHisPErMsG_pb2.DecodeWhisper()
    proto.ParseFromString(bytes.fromhex(hex_packet))
    return proto


async def GeTSQDaTa(D):
    try:
        return D['5']['data']['1']['data'], D['5']['data']['17']['data'], D['5']['data']['31']['data']
    except KeyError:
        return None, None, None


async def get_colorful_message(message_text, message_number):
    color = COL_RED if message_number % 2 else COL_WHITE
    return f"[C][B][{color}]{message_text}"


# ═══════════════════════════════════════════════════════════════════════════
#  PACKET BUILDERS
# ═══════════════════════════════════════════════════════════════════════════
async def NewClanChatPacket(message_text, key, iv, clan_id=3102281341):
    fields = {
        1: 16801068917, 2: 18, 4: 1,
        5: {
            1: 16801068917, 2: clan_id, 3: 1, 4: BRAND,
            5: 1785944381, 7: 6,
            9: {
                1: message_text, 4: 301, 8: BRAND, 13: '',
                14: {1: 16801068917},
                18: {1: 16801068917, 3: 1, 4: ''}
            },
            10: 'ar', 13: {2: 1, 3: 1}, 14: '',
            16: int(time.time() * 1000)
        }
    }
    return await GeneRaTePk((await CrEaTe_ProTo(fields)).hex(), '0515', key, iv)


async def AuthClan(clan_id, clan_compiled_data, key, iv):
    if isinstance(clan_compiled_data, str):
        try:
            clan_compiled_data = clan_compiled_data.encode('latin-1', errors='surrogateescape')
        except Exception:
            clan_compiled_data = clan_compiled_data.encode('utf-8', errors='surrogateescape')
    fields = {1: 3, 2: {1: int(clan_id), 2: 1, 4: clan_compiled_data}}
    return await GeneRaTePk((await CrEaTe_ProTo(fields)).hex(), '1201', key, iv)


async def SEndMsG(H, message, Uid, chat_id, key, iv):
    TypE = await cHTypE(H)
    if TypE == 'Squid':
        return await xSEndMsgsQ(message, chat_id, key, iv, region or "BD")
    elif TypE == 'CLan':
        try:
            return await xSEndMsg(message, 1, chat_id, chat_id, key, iv)
        except Exception as e:
            print(f"Guild old packet error, fallback: {e}")
            return await NewClanChatPacket(message, key, iv, chat_id)
    elif TypE == 'PrivaTe':
        return await xSEndMsg(message, 2, Uid, Uid, key, iv)


async def SEndPacKeT(OnLinE, ChaT, TypE, PacKeT):
    if TypE == 'ChaT' and ChaT:
        whisper_writer.write(PacKeT); await whisper_writer.drain()
    elif TypE == 'OnLine':
        online_writer.write(PacKeT); await online_writer.drain()


async def safe_send_message(chat_type, message, uid, chat_id, key, iv, max_retries=3):
    for attempt in range(max_retries):
        try:
            packet = await SEndMsG(chat_type, message, uid, chat_id, key, iv)
            if packet:
                await SEndPacKeT(whisper_writer, online_writer, 'ChaT', packet)
                return True
        except Exception as e:
            print(f"Send fail (attempt {attempt+1}): {e}")
            if attempt < max_retries - 1:
                await asyncio.sleep(0.5)
    return False


# ═══════════════════════════════════════════════════════════════════════════
#  WELCOME / CLAN MESSAGE
# ═══════════════════════════════════════════════════════════════════════════
HELP_DELAY = 0.15
WELCOME_DELAY = 1
WELCOME_COOLDOWN = 1800

WELCOME_TEXT = (
    f"[B][C][{COL_GOLD}]━ STORMY FX ━\n"
    f"[B][C][{COL_WHITE}]Welcome!\n"
    f"[B][C][{COL_CYAN}]/help — sab commands\n"
    f"[B][C][{COL_WHITE}]OWNER : {OWNER}"
)
WELCOMED = {}


async def send_welcome(chat_code, key, iv, delay=None):
    now = time.time()
    last = WELCOMED.get(chat_code)
    if last and now - last < WELCOME_COOLDOWN:
        return
    WELCOMED[chat_code] = now
    await asyncio.sleep(WELCOME_DELAY if delay is None else delay)
    await safe_send_message(0, WELCOME_TEXT, None, chat_code, key, iv)


CLAN_MSG_TEXT = (
    f"[B][C][{COL_GOLD}]━ STORMY FX ━\n"
    f"[B][C][{COL_WHITE}]Welcome!\n"
    f"[B][C][{COL_CYAN}]/help — sab commands\n"
    f"[B][C][{COL_WHITE}]OWNER : {OWNER}"
)


async def clan_message_loop():
    global _clan_msg_key, _clan_msg_iv, _clan_msg_bot_uid, _clan_msg_clan_id
    try:
        await asyncio.sleep(5)
        if _clan_msg_clan_id and _clan_msg_clan_id > 0 and _clan_msg_key and _clan_msg_iv:
            await safe_send_message(1, CLAN_MSG_TEXT, _clan_msg_bot_uid,
                                    _clan_msg_clan_id, _clan_msg_key, _clan_msg_iv)
            print(f"[CLAN] Startup message sent to clan {_clan_msg_clan_id}")
        while True:
            await asyncio.sleep(18000)
            if _clan_msg_clan_id and _clan_msg_clan_id > 0 and _clan_msg_key and _clan_msg_iv:
                await safe_send_message(1, CLAN_MSG_TEXT, _clan_msg_bot_uid,
                                        _clan_msg_clan_id, _clan_msg_key, _clan_msg_iv)
                print(f"[CLAN] 5-hour message sent to clan {_clan_msg_clan_id}")
    except asyncio.CancelledError:
        print("[CLAN] Message loop cancelled")
    except Exception as e:
        print(f"[CLAN] Message loop error: {e}")


# ═══════════════════════════════════════════════════════════════════════════
#  BANNER FUNCTIONS
# ═══════════════════════════════════════════════════════════════════════════
async def base_to_hex(number):
    hex_str = hex(number)[2:]
    if len(hex_str) % 2 != 0:
        hex_str = '0' + hex_str
    return hex_str.upper()


BRAND_BANNER = f"""   
.
.
.
[B][C][{COL_GREEN}]*** {BRAND} ***
[{COL_GREEN}]----------------------------
[B][C][{COL_GOLD}]WELCOME TO
[B][C][{COL_MAG}]{OWNER} X {DEVELOPER}
[{COL_CYAN}]----------------------------
[B][C][{COL_GREEN}]HAVE A NICE DAY
[{COL_WHITE}]----------------------------
[B][C][{COL_CYAN}]POWERED BY {BRAND}
[{COL_GOLD}]----------------------------
[B][C][{COL_GREEN}]OWNER     : {OWNER}
[B][C][{COL_CYAN}]DEVELOPER : {DEVELOPER}
[{COL_WHITE}]----------------------------
[B][C][{COL_MAG}]STAY AND HAVE FUN
[B][C][{COL_GREEN}]WITH THE GUILD
"""


async def DEVIL(client_id, key, iv):
    fields = {1: 5, 2: {1: int(client_id), 2: 1, 3: int(client_id), 4: BRAND_BANNER}}
    packet_hex = (await CrEaTe_ProTo(fields)).hex()
    encrypted_packet = await EnC_PacKeT(packet_hex, key, iv)
    header_length = len(encrypted_packet) // 2
    hl = await DecodE_HeX(header_length)
    if len(hl) == 2:
        final_packet = "0515000000" + hl + encrypted_packet
    elif len(hl) == 3:
        final_packet = "051500000" + hl + encrypted_packet
    elif len(hl) == 4:
        final_packet = "05150000" + hl + encrypted_packet
    elif len(hl) == 5:
        final_packet = "0515000" + hl + encrypted_packet
    else:
        final_packet = "0515000000" + hl + encrypted_packet
    return bytes.fromhex(final_packet)


async def DEVIL1(client_id, key, iv):
    fields = {1: int(client_id), 2: 5, 4: 50, 5: {1: int(client_id), 2: BRAND_BANNER}}
    packet_hex = (await CrEaTe_ProTo(fields)).hex()
    encrypted_packet = await EnC_PacKeT(packet_hex, key, iv)
    header_length = len(encrypted_packet) // 2
    hl = await DecodE_HeX(header_length)
    if len(hl) == 2:
        final_packet = "0515000000" + hl + encrypted_packet
    elif len(hl) == 3:
        final_packet = "051500000" + hl + encrypted_packet
    elif len(hl) == 4:
        final_packet = "05150000" + hl + encrypted_packet
    elif len(hl) == 5:
        final_packet = "0515000" + hl + encrypted_packet
    else:
        final_packet = "0515000000" + hl + encrypted_packet
    return bytes.fromhex(final_packet)


# ═══════════════════════════════════════════════════════════════════════════
#  BADGE COMMANDS
# ═══════════════════════════════════════════════════════════════════════════
async def request_join_with_badge(target_uid, badge_value, key, iv, region):
    fields = {
        1: 33,
        2: {
            1: int(target_uid), 2: region.upper(), 3: 1, 4: 1,
            5: bytes([1, 7, 9, 10, 11, 18, 25, 26, 32]),
            6: f"iG:[C][B][{COL_RED}] {BRAND}",
            7: 330, 8: 1000, 10: region.upper(),
            11: bytes([49, 97, 99, 52, 98, 56, 48, 101, 99, 102, 48, 52, 55, 56,
                       97, 52, 52, 50, 48, 51, 98, 102, 56, 102, 97, 99, 54, 49,
                       50, 48, 102, 53]),
            12: 1, 13: int(target_uid),
            14: {1: 2203434355, 2: 8,
                 3: "\u0010\u0015\b\n\u000b\u0013\f\u000f\u0011\u0004\u0007\u0002\u0003\r\u000e\u0012\u0001\u0005\u0006"},
            16: 1, 17: 1, 18: 312, 19: 46,
            23: bytes([16, 1, 24, 1]),
            24: int(get_random_avatar()),
            26: "", 28: "",
            31: {1: 1, 2: int(badge_value)},
            32: int(badge_value),
            34: {1: int(target_uid), 2: 8,
                 3: bytes([15, 6, 21, 8, 10, 11, 19, 12, 17, 4, 14, 20, 7, 2, 1, 5, 16, 3, 13, 18])}
        },
        10: "en", 13: {2: 1, 3: 1}
    }
    packet = (await CrEaTe_ProTo(fields)).hex()
    if region.lower() == "ind":
        packet_type = '0514'
    elif region.lower() == "bd":
        packet_type = "0519"
    else:
        packet_type = "0515"
    return await GeneRaTePk(packet, packet_type, key, iv)


async def handle_badge_command(cmd, inPuTMsG, uid, chat_id, key, iv, region, chat_type):
    parts = inPuTMsG.strip().split()
    if len(parts) < 2:
        await safe_send_message(chat_type,
                                f"[B][C][{COL_RED}]Usage: /{cmd} <uid>\nExample: /{cmd} 123456789\n",
                                uid, chat_id, key, iv)
        return
    target_uid = parts[1]
    badge_value = BADGE_VALUES.get(cmd, 1048576)
    if not target_uid.isdigit():
        await safe_send_message(chat_type,
                                f"[B][C][{COL_RED}]Please enter a valid player ID!\n",
                                uid, chat_id, key, iv)
        return
    total_requests = BADGE_REQUESTS
    packet_delay = PACKET_DELAY_ULTRA_FAST
    badge_names = {
        's1': 'Craftland Badge', 's2': 'New V-Badge', 's3': 'Moderator Badge',
        's4': 'Small V-Badge', 's5': 'Pro Badge'
    }
    badge_name = badge_names.get(cmd, 'Unknown Badge')
    await safe_send_message(
        chat_type,
        f"[B][C][{COL_BLUE}]{badge_name}\nTarget: {target_uid}\nRequests: {total_requests}\nSpeed: {packet_delay}s\n",
        uid, chat_id, key, iv
    )
    try:
        leave_packet = await ExiT(None, key, iv)
        await SEndPacKeT(whisper_writer, online_writer, 'OnLine', leave_packet)
        await asyncio.sleep(0.3)
        join_packet = await request_join_with_badge(target_uid, badge_value, key, iv, region)
        for i in range(total_requests):
            await SEndPacKeT(whisper_writer, online_writer, 'OnLine', join_packet)
            await asyncio.sleep(packet_delay)
        await safe_send_message(
            chat_type,
            f"[B][C][{COL_GREEN}]{badge_name} COMPLETE!\nTarget: {target_uid}\nSent: {total_requests} requests\n",
            uid, chat_id, key, iv
        )
    except Exception as e:
        await safe_send_message(chat_type,
                                f"[B][C][{COL_RED}]Error in /{cmd}: {str(e)}\n",
                                uid, chat_id, key, iv)


async def Room_Spam(Uid, Rm, Nm, K, V):
    badge_sequence = [1048576, 32768, 2048, 64, 262144]
    badge_index = 0
    for i in range(3000):
        try:
            current_badge_value = badge_sequence[badge_index % 5]
            fields = {
                1: 78,
                2: {
                    1: int(Rm), 2: f"iG:[C][B][{COL_RED}] {BRAND}", 3: {2: 1, 3: 1},
                    4: 330, 5: 6000, 6: 201,
                    10: int(get_random_avatar()), 11: int(Uid), 12: 1,
                    15: {1: 1, 2: current_badge_value}, 16: current_badge_value,
                    18: {1: 11481904755, 2: 8,
                         3: "\u0010\u0015\b\n\u000b\u0013\f\u000f\u0011\u0004\u0007\u0002\u0003\r\u000e\u0012\u0001\u0005\u0006"},
                    31: {1: 1, 2: current_badge_value}, 32: current_badge_value,
                    34: {1: int(Uid), 2: 8,
                         3: bytes([15, 6, 21, 8, 10, 11, 19, 12, 17, 4, 14, 20, 7, 2, 1, 5, 16, 3, 13, 18])}
                }
            }
            spam_packet = await GeneRaTePk((await CrEaTe_ProTo(fields)).hex(), '0e15', K, V)
            await SEndPacKeT(whisper_writer, online_writer, 'OnLine', spam_packet)
            badge_index += 1
            await asyncio.sleep(PACKET_DELAY_ULTRA_FAST)
        except Exception:
            await asyncio.sleep(0.1)
    return True


# ═══════════════════════════════════════════════════════════════════════════
#  MISC PACKETS
# ═══════════════════════════════════════════════════════════════════════════

def _sq_prefix():
    r = str(region or "IND").upper()
    if r == "IND":
        return "0514"
    if r == "BD":
        return "0519"
    return "0515"

async def JoinSq_original(code, K, V):
    skinz = {
        1: 4,
        2: {
            4: "\u0001\u0007\t\n\u000b\u0012\u0019 '",
            5: str(code), 6: 6, 8: 1,
            9: {
                1: "08FFF3BE903F27DF0203110111110000006B0003006800169194106F13CF106E4676251411010404dfe9e8b5ca3ca4f96a3119c00000004f03060301cacfa16d",
                2: 130,
                3: "tY_S\u0013\b\u0001M\u0002\u0000T\u0000\u0005\u000e\b\t\u0002\u0000\u0003U\u0003\u0001V\u000fR\u000e\tRQ\u0002\u0004\u0005US\u0003XS\u0005\u0001\u0002\u0011\u0001\u0002JuTAEN\u001e\u0002\u001c\u0002\u001f\u0013\b\u0003M\u001cDbz_Q@}p_QOgsC\u001dYVI\u0004UAAj_ga\u0004\u0012\u0000K\u001d\u0007_t\u0019b\bCx\u0002UeGat\u001fTTCBLER`\u0006\u0001\r\f\u0012\u0006\u0005N^^\u0002acH~r\u0004_\u0003RO|\u000bcd_@~`Rnqrgh\n\u0015\nL\\Nh\u0000~G\u000et\u0000eb]VQ\u0006t^F[ZIGxCdZD\u000b\u0011\u0002OA~LP@\u000fcSDyATQApaT^{|wa]\\\u0001E\u000f\u0013\nJfxve}\u0004J\u0003c{YL\u0007^^yDYQf\bhe\u0005_wg\r\u0010\u0007\bEHpX@||\u0002Z\\uTGyA\u0001JP\u0005t~VkTE\u0000J\\\u000b\u0013\nMr\u0018zTzK}qE]vnvwROuheYvwduvQ\r\u001a\u0005M\u0006z\u001dfXfzvHFc~dXUz}O\u001aB\u0005t\u0002i\u001co_\u0004\u0012\u0003\u0007J\u0006b\u0003\u000eqlfvbEstgu~wB\u0001v@`yI\u0002ZPx\f\u0014\u0003NR\u0002yBZvuD_cd\u0004q]lH]\u0007bD}pCe\t\u0004t\n",
                4: "w^_R", 6: 11, 7: "\u0014\u0004aqrg\u0015\u0013",
                8: "1.132.1", 9: 3, 10: 2,
                11: "036262535136784d584e38742b416456324b796f566c6537392f763672324d4773683377706379634f6b6b6f7447397934523930517432797246474c464c624c777a7747344d4d5257623146756d2b6556777a62597736743973492b787059612f55596e43465a59485235713348705830306c485a6f3632565145574e7145705866414c38734a754646575247386d376f5444566a4c484c576e714c52576f4e653236437a734c346a4144482b71694b55384d71476c5936546669544863716c487a345568463869396a365233366d49774b71746c36714f797568513854367945714b69742f45466d2b3636634b787649304f384d6c41385166454b6253467366477a2f30684e6a543873305369722f3962635a2f4679376c752f61632f366765704d415734566b442b36374f535756473665377a775a79312b797a42334b70632b7571782b577437414d39727761644439575765704570567849526d66654f5847627775787a68574b5664344c49586f415a364b387063647450627953575857455135706a542b653669365a2f6177444a3179356f774d5a534f64487262392b7877424a4d444f7848565a7a483372547a30314a316738517675466b656c3042433746473630683456427041494457487956684e794b4f5145507139467a4a6272686b316146306768766578512f6a2f484767426a5268675134645243372b477a5a687a2b77505967376454746f2b494d56363774642b54435653314234346b4148395a6d415872763758615941626477644e664f533170484875736b7336346f72463452534d3772656345417661484e61484854314c5545686e786a5a616d4d4f303d"
            },
            11: {1: "IDC4", 2: 281, 3: "ME"},
            13: "fr", 16: "7OR\u0019", 20: "\b\u0015", 27: "\bH\u0010\u0003"
        }
    }
    return await GeneRaTePk((await CrEaTe_ProTo(skinz)).hex(), _sq_prefix(), K, V)


async def STORMYFXAccepted(uid, code, K, V, region):
    fields = {
        1: 4,
        2: {
            1: int(uid), 3: int(uid), 8: 1,
            9: {
                1: "08FBA33CFF105FDD02030A01111100000003000100020000B687046B0D6D2083467625141101030175a63c900e748c3f6a311e04000000ff00040202cacfa16d",
                2: 197,
                3: "735154531406054a035305025a0e50560f5100040250020f5e0401520653000303505e0d520302501500064d705548424e1f051a001e12040a441d45677f5a56477574565e4f6274451d585849005a4f456d5b64670c1400496d017842740c670100040069536e72586c02016e657e566b524403081500044d0d515b637f757c19095c7c510b00417f565e5e066f5b584d6e02400a160e4d58496d0177400e750763605c575d0f7d5f475e5f4c407f4b60534b0b140549751e66407a4860726e44400e6103557e515c646f43577106077b60051b0f4b4e474e58457e4f615c01406000051e0361516e7b67614e040102540c1609004a0e40730f62517f446a135179507e706850547f7e7a67795553597c0a1206445b456640046265725c4d505d446d50737b7c42035970486370645e0b12034d506f5c7a1c554f574b0e765a0f0a7364505203477569456c6c420f0a1604014b647149136c186f795f5d78755e550e7842545e53747b08705f7f5d0a14004a08666b5a5b5f00045c7f5e584d72584262705f56055c61475564790515004b76514178587f52797a0f077a070953507d7f4d784f794f667b4256081b0e4a75627d4778417a06717574747c4c78557b4b7a0a697f0e714573600a",
                4: "{Y_R", 6: 13, 7: "1c6f017306741513",
                8: "2.126.22", 9: 2, 10: 1,
                11: "036262535136784d584e38742b416456324b796f566c6537392f763672324d4773683377706379634f6b6b6f7447397934523930517432797246474c464c624c777a7747344d4d5257623146756d2b6556777a62597736743973492b787059612f55596e43465a59485235713348705830306c485a6f3632565145574e7145705866414c38734a754646575247386d376f5444566a4c484c576e714c52576f4e653236437a734c346a4144482b71694b55384d71476c5936546669544863716c487a345568463869396a365233366d49774b71746c36714f797568513854367945714b69742f45466d2b3636634b787649304f384d6c41385166454b6253467366477a2f30684e6a543873305369722f3962635a2f4679376c752f61632f366765704d415734566b442b36374f535756473665377a775a79312b797a42334b70632b7571782b577437414d39727761644439575765704570567849526d66654f5847627775787a68574b5664344c49586f415a364b387063647450627953575857455135706a542b653669365a2f6177444a3179356f774d5a534f64487262392b7877424a4d444f7848565a7a483372547a30314a316738517675466b656c3042433746473630683456427041494457487956684e794b4f5145507139467a4a6272686b316146306768766578512f6a2f484767426a5268675134645243372b477a5a687a2b77505967376454746f2b494d56363774642b54435653314234346b4148395a6d415872763758615941626477644e664f533170484875736b7336346f72463452534d3772656345417661484e61484854314c5545686e786a5a616d4d4f303d"
            },
            10: str(code), 11: {1: "IDC3", 2: 84, 3: "BD"},
            13: "en", 16: "374f5219", 20: {1: 21},
            23: "a_1477547277882450725", 27: {1: 2, 2: 8}
        }
    }
    return await GeneRaTePk((await CrEaTe_ProTo(fields)).hex(), _sq_prefix(), K, V)


async def accept_squad_invite(group_id, joiner_account_id, invitee_type, key, iv, region="bd"):
    fields = {1: 38, 2: {1: int(group_id), 2: int(joiner_account_id), 8: int(invitee_type)}}
    pkt_type = '0514' if region.lower() == "ind" else ('0519' if region.lower() == "bd" else '0515')
    return await GeneRaTePk((await CrEaTe_ProTo(fields)).hex(), pkt_type, key, iv)


async def leave_channel_req(channel_id, channel_type, key, iv):
    fields = {1: 4, 2: {1: int(channel_id), 2: int(channel_type), 3: "en"}}
    return await GeneRaTePk((await CrEaTe_ProTo(fields)).hex(), '1215', key, iv)


async def SPamSqForSpm(Uid, K, V):
    same_value = random.choice([4096, 16384, 8192])
    fields = {
        1: 33,
        2: {
            1: int(Uid), 2: "ME", 3: 1, 4: 1,
            5: bytes([1, 7, 9, 10, 11, 18, 25, 26, 32]),
            6: f"TT:[C][B][{COL_RED}] {BRAND}",
            7: 330, 8: 1000, 10: "ME",
            11: bytes([49, 97, 99, 52, 98, 56, 48, 101, 99, 102, 48, 52, 55, 56,
                       97, 52, 52, 50, 48, 51, 98, 102, 56, 102, 97, 99, 54, 49,
                       50, 48, 102, 53]),
            12: 1, 13: int(Uid),
            14: {1: 2203434355, 2: 8,
                 3: "\u0010\u0015\b\n\u000b\u0013\f\u000f\u0011\u0004\u0007\u0002\u0003\r\u000e\u0012\u0001\u0005\u0006"},
            16: 1, 17: 1, 18: 312, 19: 46,
            23: bytes([16, 1, 24, 1]),
            24: await xBunnEr(), 26: "", 28: "",
            31: {1: 1, 2: same_value}, 32: same_value,
            34: {1: int(Uid), 2: 8,
                 3: bytes([15, 6, 21, 8, 10, 11, 19, 12, 17, 4, 14, 20, 7, 2, 1, 5, 16, 3, 13, 18])}
        },
        10: "en", 13: {2: 1, 3: 1}
    }
    return await GeneRaTePk((await CrEaTe_ProTo(fields)).hex(), _sq_prefix(), K, V)


async def GhostPakcet(player_id, nm, secret_code, key, iv):
    fields = {
        1: 61,
        2: {
            1: int(player_id),
            2: {1: int(player_id), 2: 1159,
                3: f"[b][c]{get_random_color()}{nm}",
                5: 12, 6: 999, 7: 1,
                8: {2: 1, 3: 1}, 9: 3},
            3: secret_code
        }
    }
    return await GeneRaTePk((await CrEaTe_ProTo(fields)).hex(), _sq_prefix(), key, iv)


async def xSKINZxLag(K, I):
    return await GeneRaTePk((await CrEaTe_ProTo({1: 15, 2: {1: 804266360, 2: 1}})).hex(), '0515', K, I)


async def xBaNchaTxSkInZ(uidd, K, V):
    return await GeneRaTePk(
        (await CrEaTe_ProTo({1: 3, 2: {1: int(uidd), 3: "fr", 4: "1750728024661459697_3qind8eeqs"}})).hex(),
        '1215', K, V)


async def create_lw5_packet1(key, iv):
    fields = {
        1: 1, 2: {
            2: "0b", 3: 43, 4: 1, 5: "en",
            8: {1: "IDC3", 2: 109, 3: "BD"},
            9: 1, 10: "01090a0b12192027", 11: 1, 13: 1,
            14: {
                1: "08FBA33CFF11B915020FEB099999000002BF000C02B3024798E574700E9B7471467625142200004375a63c900e748c3f6a311e04000000ff42002b09cacfa16d",
                2: 1023,
                3: "715c5f561b06054a03530500570555590f5100040250000255010e520653000303525306570c02501500064d72584347411f051a001e1206074f184a677f5a564775765b554a6d74451d58584902574440625b64670c14004b600a7d4d740c670100040264586b7d586c02016e657c5b60574b03081500044d60795258726206047f04600f405b18710347746242085f055442530a160e4d58496f0c7c4501750763605c575f02765a485e5f4c407f4b625e400e1b054973535b40655e5151566e6507797e6b47727a1c6e455762637d650708100a447e704c1e530200437a604b66065d595f58444c5a06095a6c44677a0c14040b4f705b7d75624374067840416d60067353017f5972506356014354680a12044950406940046265725c4f5d56416250737b7c42035b7d43667f645e0b12034d5262577f13554f574b0e76580201766b50520347756947616747000a1604014b6473441869176f795f5d78755c58057d4d545e53747b08725274580514004a08666b585654050b5c7f5e584d725a4f69755056055c61475566740e100f4b76514178587d5f727f00077a070953507f72467d40794f667b42560a16054f7a627d4778417a047c7e717b7c4c78557b4b7807627a01714573600a",
                4: "{Y_R", 6: 13, 7: "136601706b6f54001513",
                8: "2.126.20", 9: 2, 10: 1,
                11: "0362625351367a6e2f56386835416456324b796f566c576a3265735033734558335070623443526c656c47355732327673496e477a425a49677375684a664336766942532f4277526d3632374a624a724c562b586b664c516c6749424634615664544e34473869494c456e4c7643347754354670754e66444b7746367765466d675a2b2b36704d57694549677343415756457144554a454d737271515a306b544266635a45334959485661774d5332622b4f6b5a477a755171576e3645624c6a3932646c31307754614d55714e355556796742506f454572376651673249754332545a773333796c71493838627562512f6e425072353577785436617955544d63624d2b756d4542345a736c5165504d58725365737864622f30577967786849384a352f73484f685730494a49643450534b6d6a41734b315251495257634c35646355554b457a6d33334475735877384a5267483364412b66414b336433726a4241317954327451326c2f73584c6d4b4b6456707062624b4f3272694c384947382b634a3863506533314241456d517876744f495631323658394c4b35414c6a38533631526d6159617077676e4579724a5a7a624d4c596c3542554b6d7934473546334c6152454c4e6d726a684f557065462f39686f64356c526378623250777244566d455665715355764a456548644e375279344c707035563466392f6f6d3837426b5a6c6159364c5439396b5579554266434c5538647a4a2b43655a35784a44585064654a51686e46496945506e7a506d32334b637a2b512b384a51307a522b5a5a41762b694873454748516a536e61467862356a517a526c374f5a793241385731437263513d"
            },
            19: 329, 21: "374f5219", 24: {1: 21}, 27: "a_1477547277882450725"
        }
    }
    return await GeneRaTePk((await CrEaTe_ProTo(fields)).hex(), '0515', key, iv)


async def create_lw5_packet2(key, iv):
    return await GeneRaTePk(
        (await CrEaTe_ProTo({1: 17, 2: {1: 17165783357, 2: 1, 3: 4, 4: 6100, 5: b'\x1a', 8: 5, 13: 329}})).hex(),
        '0515', key, iv)


async def send_sticker_packet(target_uid, chat_id, key, iv, nickname=None):
    try:
        nickname = nickname or BRAND
        sticker_value = get_random_sticker()
        fields = {
            1: 1, 2: {
                1: int(target_uid), 2: int(chat_id), 5: int(time.time()),
                8: f'{{"StickerStr" : "{sticker_value}", "type":"Sticker"}}',
                9: {
                    1: f"[C][B][{COL_RED}]{nickname}", 2: get_random_avatar(), 4: 330, 5: 827001007,
                    8: BRAND, 10: 1, 11: 66, 12: 66, 13: {1: 2},
                    14: {1: 1158053040, 2: 8, 3: b"\x10\x15\x08\x0a\x0b\x15\x0c\x0f\x11\x04\x07\x02\x03\x0d\x0e\x12\x01\x05\x06"}
                },
                10: "en", 13: {2: 2, 3: 1}, 14: {}
            }
        }
        packet_hex = (await CrEaTe_ProTo(fields)).hex()
        encrypted = await encrypt_packet(packet_hex, key, iv)
        pl = len(encrypted) // 2
        hl = f"{pl:04x}"
        prefix = "121500" + ("0" * (6 - len(hl)))
        return bytes.fromhex(prefix + hl + encrypted)
    except Exception as e:
        print(f"Sticker error: {e}")
        return None


async def animation_packet(animation_id, key, iv):
    fields = {1: 88, 2: {1: {1: int(animation_id)}}}
    packet_hex = (await CrEaTe_ProTo(fields)).hex()
    encrypted = await encrypt_packet(packet_hex, key, iv)
    pl = len(encrypted) // 2
    hl = format(pl, 'x')
    final = "051500" + "0" * (6 - len(hl)) + hl + encrypted
    return bytes.fromhex(final)


async def Look_Changer(bundle_id, key, iv, look_type=1, region="bd"):
    fields = {1: 88, 2: {1: {1: bundle_id, 2: look_type}, 2: 2}}
    packet_hex = (await CrEaTe_ProTo(fields)).hex()
    encrypted = await encrypt_packet(packet_hex, key, iv)
    hl = await DecodE_HeX(len(encrypted) // 2)
    pt = "0514" if region.lower() == "ind" else ("0519" if region.lower() == "bd" else "0515")
    if len(hl) == 2:
        h = f"{pt}000000"
    elif len(hl) == 3:
        h = f"{pt}00000"
    elif len(hl) == 4:
        h = f"{pt}0000"
    elif len(hl) == 5:
        h = f"{pt}000"
    else:
        h = f"{pt}000000"
    return bytes.fromhex(h + hl + encrypted)


async def banecipher(target_uid, key, iv):
    banner_text = f".\n.\n.\n[b][{COL_RED}]{BRAND}[{COL_WHITE}]\n.\n.\n."
    fields = {1: 5, 2: {1: int(target_uid), 2: 1, 3: int(target_uid), 4: banner_text}}
    packet_hex = (await CrEaTe_ProTo(fields)).hex()
    encrypted = await encrypt_packet(packet_hex, key, iv)
    hl = await DecodE_HeX(len(encrypted) // 2)
    if len(hl) == 2:
        f = "0515000000"
    elif len(hl) == 3:
        f = "051500000"
    elif len(hl) == 4:
        f = "05150000"
    elif len(hl) == 5:
        f = "0515000"
    else:
        f = "0515000000"
    return bytes.fromhex(f + hl + encrypted)


async def banecipher1(target_uid, key, iv):
    gay_text = f".\n.\n.\n[b][{COL_RED}]{BRAND}[{COL_WHITE}]\n.\n.\n."
    fields = {1: int(target_uid), 2: 5, 4: 50, 5: {1: int(target_uid), 2: gay_text}}
    packet_hex = (await CrEaTe_ProTo(fields)).hex()
    encrypted = await encrypt_packet(packet_hex, key, iv)
    hl = await DecodE_HeX(len(encrypted) // 2)
    if len(hl) == 2:
        f = "0515000000"
    elif len(hl) == 3:
        f = "051500000"
    elif len(hl) == 4:
        f = "05150000"
    elif len(hl) == 5:
        f = "0515000"
    else:
        f = "0515000000"
    return bytes.fromhex(f + hl + encrypted)


async def convert_kyro_to_your_system(target_uid, chat_id, key, iv, nickname=None, title_id=None):
    try:
        nickname = nickname or BRAND
        if title_id is None:
            title_id = random.choice([
                905090075, 904990072, 904990069, 905190079, 904090014, 904090015,
                904090024, 904090025, 904090026, 904090027, 904990070, 904990071
            ])
        fields = {
            1: 1, 2: {
                1: int(target_uid), 2: int(chat_id), 5: int(time.time()),
                8: f'{{"TitleID":{title_id},"type":"Title"}}',
                9: {
                    1: f"[C][B][{COL_RED}]{nickname}", 2: get_random_avatar(), 4: 330, 5: 827001007,
                    8: BRAND, 10: 1, 11: 1, 13: {1: 2},
                    14: {1: 1158053040, 2: 8, 3: b"\x10\x15\x08\x0a\x0b\x15\x0c\x0f\x11\x04\x07\x02\x03\x0d\x0e\x12\x01\x05\x06"}
                },
                10: "en", 13: {2: 2, 3: 1}, 14: {}
            }
        }
        packet_hex = (await CrEaTe_ProTo(fields)).hex()
        encrypted = await encrypt_packet(packet_hex, key, iv)
        pl = len(encrypted) // 2
        hl = f"{pl:04x}"
        prefix = "121500" + ("0" * (6 - len(hl)))
        return bytes.fromhex(prefix + hl + encrypted)
    except Exception as e:
        print(f"Title error: {e}")
        return None


# ═══════════════════════════════════════════════════════════════════════════
#  LOOPS
# ═══════════════════════════════════════════════════════════════════════════
async def spm_loop(uid, key, iv, interval=0.5):
    _n = 0
    while True:
        try:
            if online_writer is not None:
                packet = await SPamSqForSpm(uid, key, iv)
                await SEndPacKeT(whisper_writer, online_writer, 'OnLine', packet)
                _n += 1
                if _n == 1 or _n % 20 == 0:
                    print(f"[SPM] sent x{_n} to {uid}")
            else:
                await asyncio.sleep(1)
        except asyncio.CancelledError:
            break
        except Exception as e:
            print(f"spm_loop error for {uid}: {e}")
        await asyncio.sleep(interval)


async def ban_loop(key, iv, interval=0.5):
    global ban_running, ban_targets
    ban_running = True
    while ban_running:
        if online_writer is not None and ban_targets:
            for uid in list(ban_targets):
                try:
                    ban_pkt = await xBaNchaTxSkInZ(uid, key, iv)
                    await SEndPacKeT(whisper_writer, online_writer, 'OnLine', ban_pkt)
                except Exception as e:
                    print(f"Ban error: {e}")
        await asyncio.sleep(interval)


async def evo_gun_cycle(uids, evo_ids_list, key, iv, region):
    global evo_cycle_running
    while evo_cycle_running:
        for emote_id in evo_ids_list:
            if not evo_cycle_running:
                break
            for uid_str in uids:
                try:
                    H = await Emote_k(int(uid_str), int(emote_id), key, iv, region)
                    await SEndPacKeT(whisper_writer, online_writer, 'OnLine', H)
                except Exception as e:
                    print(f"Emote error: {e}")
            if evo_cycle_running:
                for i in range(5):
                    if not evo_cycle_running:
                        break
                    await asyncio.sleep(1)
        if evo_cycle_running:
            await asyncio.sleep(2)


async def fast_emote_spam(uids, emote_id, key, iv, region):
    global fast_spam_running
    count = 0
    while fast_spam_running and count < 25:
        for uid in uids:
            try:
                H = await Emote_k(int(uid), int(emote_id), key, iv, region)
                await SEndPacKeT(whisper_writer, online_writer, 'OnLine', H)
            except Exception:
                pass
        count += 1
        await asyncio.sleep(0.1)


async def custom_emote_spam(uid, emote_id, times, key, iv, region):
    global custom_spam_running
    count = 0
    while custom_spam_running and count < times:
        try:
            H = await Emote_k(int(uid), int(emote_id), key, iv, region)
            await SEndPacKeT(whisper_writer, online_writer, 'OnLine', H)
            count += 1
            await asyncio.sleep(0.1)
        except Exception:
            break


async def reject_spam_loop(target_uid, key, iv):
    global reject_spam_running
    count = 0
    while reject_spam_running and count < 150:
        try:
            p1 = await banecipher1(target_uid, key, iv)
            p2 = await banecipher(target_uid, key, iv)
            await SEndPacKeT(whisper_writer, online_writer, 'OnLine', p1)
            await asyncio.sleep(0.1)
            await SEndPacKeT(whisper_writer, online_writer, 'OnLine', p2)
            count += 1
            await asyncio.sleep(0.2)
        except Exception as e:
            print(f"Reject error: {e}")
            break
    return count


async def msg_spam_loop(message_text, times, chat_id, key, iv, region):
    global msg_spam_running
    count = 0
    while msg_spam_running and count < times:
        try:
            colorful = await get_colorful_message(message_text, count + 1)
            msg_packet = await xSEndMsgsQQ(colorful, int(chat_id), key, iv)
            if msg_packet and whisper_writer:
                await SEndPacKeT(whisper_writer, online_writer, 'ChaT', msg_packet)
                count += 1
                await asyncio.sleep(0.1)
        except Exception as e:
            print(f"Msg error: {e}")
            break
    return count


async def xSEndMsgsQQ(Msg, id, K, V):
    fields = {
        1: id, 2: id, 4: Msg, 5: 1756580149, 7: 2, 8: 904990072,
        9: {
            1: f"{BRAND} - C4", 2: get_random_avatar(), 4: 330, 5: 1001000001,
            8: f"{BRAND} - C4", 10: 1, 11: 1, 13: {1: 2},
            14: {1: 1158053040, 2: 8,
                 3: "\u0010\u0015\b\n\u000b\u0015\f\u000f\u0011\u0004\u0007\u0002\u0003\r\u000e\u0012\u0001\u0005\u0006"}
        },
        10: "en", 13: {2: 2, 3: 1}
    }
    Pk = (await CrEaTe_ProTo(fields)).hex()
    Pk = "080112" + await EnC_Uid(len(Pk) // 2, Tp='Uid') + Pk
    return await GeneRaTePk(Pk, '1201', K, V)


async def send_wave_messages(message_text, repeats, chat_id, key, iv, region):
    global msg_spam_running
    count, total_cycles = 0, 0
    while msg_spam_running and total_cycles < repeats:
        try:
            for i in range(1, len(message_text) + 1):
                if not msg_spam_running:
                    break
                colorful = await get_colorful_message(message_text[:i], i)
                msg_packet = await xSEndMsgsQ(colorful, int(chat_id), key, iv)
                if msg_packet and whisper_writer:
                    await SEndPacKeT(whisper_writer, online_writer, 'ChaT', msg_packet)
                    count += 1
                    await asyncio.sleep(0.1)
            for i in range(len(message_text) - 1, 0, -1):
                if not msg_spam_running:
                    break
                colorful = await get_colorful_message(message_text[:i], i)
                msg_packet = await xSEndMsgsQQ(colorful, int(chat_id), key, iv)
                if msg_packet and whisper_writer:
                    await SEndPacKeT(whisper_writer, online_writer, 'ChaT', msg_packet)
                    count += 1
                    await asyncio.sleep(0.1)
            total_cycles += 1
        except Exception as e:
            print(f"Wave error: {e}")
            break
    return count, total_cycles


async def freeze_emote_spam(uid, key, iv, region, chat_type, chat_id, sender_uid):
    global freeze_running
    FREEZE_EMOTES = [909052010, 909052010, 909052010]
    cycles = 0
    while freeze_running and cycles < 10:
        for emote_id in FREEZE_EMOTES:
            if not freeze_running:
                break
            try:
                emote_packet = await Emote_k(int(uid), emote_id, key, iv, region)
                await SEndPacKeT(whisper_writer, online_writer, 'OnLine', emote_packet)
                await asyncio.sleep(0.1)
            except Exception:
                pass
        cycles += 1
        await asyncio.sleep(1)
    return cycles


# ═══════════════════════════════════════════════════════════════════════════
#  API + HELPERS
# ═══════════════════════════════════════════════════════════════════════════
def _friend_base():
    r = str(region or "IND").upper()
    if r in ("IND", "IN"):
        return "https://clientbp.freefireind.in"
    if r in ("BR", "US", "NA"):
        return "https://client.us.freefiremobile.com"
    return "https://clientbp.ppmainecoonghj.com"

def _friend_encrypt(payload_bytes):
    _k = b'4>!?DMF*4U+:T$.4'
    _i = b'tru1*eN!tIC.b}j~'
    return AES.new(_k, AES.MODE_CBC, _i).encrypt(pad(payload_bytes, AES.block_size))

def _friend_headers(token):
    srv = _friend_base()
    return {'authorization': f'Bearer {token}', 'host': srv.replace('https://', '').split('/')[0],
            'x-ga': 'v1 1', 'content-type': 'application/x-www-form-urlencoded',
            'accept-encoding': 'deflate, gzip', 'releaseversion': 'OB56',
            'user-agent': 'UnityPlayer/2018.4.12f1 (UnityWebRequest/1.0, libcurl/8.5.0-DEV)',
            'accept': '*/*', 'x-unity-version': '2018.4.12f1'}

async def send_friend_request(target_uid, token, region):
    try:
        proto = await CrEaTe_ProTo({1: int(bot_uid), 2: int(target_uid)})
        ep = _friend_encrypt(proto)
        url = _friend_base() + "/RequestAddingFriend"
        async with aiohttp.ClientSession() as session:
            async with session.post(url, headers=_friend_headers(token), data=ep, ssl=False) as r:
                body = (await r.text())[:100]
                return (True, "Friend request sent") if r.status == 200 else (False, f"Status: {r.status} {body}")
    except Exception as e:
        return False, f"Error: {str(e)}"


async def confirm_friend_request(target_uid, token, region):
    try:
        proto = await CrEaTe_ProTo({1: int(target_uid), 2: int(bot_uid)})
        ep = _friend_encrypt(proto)
        url = _friend_base() + "/ConfirmFriendRequest"
        async with aiohttp.ClientSession() as session:
            async with session.post(url, headers=_friend_headers(token), data=ep, ssl=False) as r:
                return r.status == 200
    except Exception:
        return False


async def _friend_auto_accept_loop():
    owner_uid = "3432603589"
    while True:
        await asyncio.sleep(15)
        try:
            if ToKen and bot_uid:
                ok = await confirm_friend_request(owner_uid, ToKen, region)
                if ok:
                    print(f"[FRIEND-ACCEPT] owner {owner_uid} accepted")
        except Exception:
            pass


async def remove_friend(target_uid, token, region):
    try:
        import RemoveFriend_Req_pb2 as RemoveFriend_Req_pb2
        msg = RemoveFriend_Req_pb2.RemoveFriend()
        msg.AuthorUid = int(bot_uid) if bot_uid else int(admin_uid)
        msg.TargetUid = int(target_uid)
        eb = _friend_encrypt(msg.SerializeToString())
        url = _friend_base() + "/RemoveFriend"
        async with aiohttp.ClientSession() as session:
            async with session.post(url, headers=_friend_headers(token), data=eb, ssl=False) as r:
                return (True, "Friend removed") if r.status == 200 else (False, f"Status: {r.status}")
    except Exception as e:
        return False, f"Error: {str(e)}"


async def check_banned(player_id):
    try:
        url = f"https://ff.garena.com/api/antihack/check_banned?lang=en&uid={player_id}"
        headers = {
            "User-Agent": "Mozilla/5.0 (Linux; Android 10)",
            "Accept": "application/json",
            "referer": "https://ff.garena.com/en/support/",
            "x-requested-with": "B6FksShzIgjfrYImLpTsadjS86sddhFH"
        }
        async with aiohttp.ClientSession() as session:
            async with session.get(url, headers=headers, ssl=False) as r:
                if r.status == 200:
                    return True, await r.json()
                return False, f"Failed: {r.status}"
    except Exception as e:
        return False, f"Error: {str(e)}"


async def get_player_info(player_id):
    try:
        url = f"https://nirob-x-info.vercel.app/info?uid={player_id}"
        async with aiohttp.ClientSession() as session:
            async with session.get(url, ssl=False) as r:
                if r.status == 200:
                    return True, await r.json()
                return False, f"Failed: {r.status}"
    except Exception as e:
        return False, f"Error: {str(e)}"


def format_player_info(data):
    basic = data.get("basicInfo", {})
    clan = data.get("clanBasicInfo", {})
    captain = data.get("captainBasicInfo", {})
    pet = data.get("petInfo", {})
    social = data.get("socialInfo", {})
    credit = data.get("creditScoreInfo", {})
    diamond = data.get("diamondCostRes", {})
    def x(v): return str(v) if v else "0"
    m1 = (f"[b][c]{get_random_color()} PLAYER INFO\n"
          f"[b][c][{COL_WHITE}]Name   : {captain.get('nickname', basic.get('nickname', 'Unknown'))}\n"
          f"[b][c][{COL_WHITE}]UID    : {x(captain.get('accountId', basic.get('accountId', '0')))}\n"
          f"[b][c][{COL_WHITE}]Likes  : {x(captain.get('liked', basic.get('liked', '0')))}\n"
          f"[b][c][{COL_WHITE}]Level  : {captain.get('level', basic.get('level', '0'))}\n"
          f"[b][c][{COL_WHITE}]Region : {captain.get('region', basic.get('region', 'Unknown'))}")
    m2 = (f"[b][c]{get_random_color()} GUILD INFO\n"
          f"[b][c][{COL_WHITE}]Guild   : {clan.get('clanName', 'No Guild')}\n"
          f"[b][c][{COL_WHITE}]Guild ID: {x(clan.get('clanId', '0'))}\n"
          f"[b][c][{COL_WHITE}]Leader  : {x(clan.get('captainId', 'Unknown'))}\n"
          f"[b][c][{COL_WHITE}]Members : {clan.get('memberNum', '0')}/{clan.get('capacity', '0')}\n"
          f"[b][c][{COL_WHITE}]Level   : {clan.get('clanLevel', '0')}")
    m3 = (f"[b][c]{get_random_color()} EXTRA INFO\n"
          f"[b][c][{COL_WHITE}]Pet     : {pet.get('name', 'N/A')} (Lv {pet.get('level', 'N/A')})\n"
          f"[b][c][{COL_WHITE}]Credit  : {credit.get('creditScore', 'N/A')}\n"
          f"[b][c][{COL_WHITE}]Diamond : {diamond.get('diamondCost', 'N/A')}\n"
          f"[b][c][{COL_WHITE}]Bio     : {social.get('signature', 'N/A')}")
    return m1, m2, m3


def format_check_result(data):
    try:
        return (f"[b][c]{get_random_color()} BAN CHECK\n"
                f"[b][c][{COL_WHITE}]Type   : {data.get('ban_type', 'Unknown')}\n"
                f"[b][c][{COL_WHITE}]Period : {data.get('ban_duration', 'Unknown')}")
    except Exception as e:
        return f"[b][c]Error: {str(e)}"


# ═══════════════════════════════════════════════════════════════════════════
#  STATUS CACHE + MIMIC
# ═══════════════════════════════════════════════════════════════════════════
async def createpacketinfo(uid, key, iv):
    try:
        ida = await EnC_Uid(uid, Tp='Uid')
        if len(ida) == 8:
            packet = f'080112080a04{ida}1005'
        elif len(ida) == 10:
            packet = f"080112090a05{ida}1005"
        else:
            packet = f"080112090A05{ida}1005"
        return await GeneRaTePk(packet, '0f15', key, iv)
    except Exception as e:
        print(f"createpacketinfo error: {e}")
        return None


def get_available_room(hex_packet):
    try:
        return json.dumps(PrOtO(hex_packet))
    except Exception as e:
        print(f"get_available_room error: {e}")
        return None


def get_player_status(packet):
    j = get_available_room(packet)
    if not j:
        return "OFFLINE"
    p = json.loads(j)
    try:
        data = p["5"]["data"]["1"]["data"]
        st = data["3"]["data"]
        if st == 1:
            return "SOLO"
        if st == 2:
            if "9" in data and "data" in data["9"]:
                gc = data["9"]["data"]
                mx = data["10"]["data"] + 1
                return f"INSQUAD ({gc}/{mx})"
            return "INSQUAD"
        if st in (3, 5):
            return "INGAME"
        if st == 4:
            return "IN ROOM"
        if st in (6, 7):
            return "IN SOCIAL ISLAND MODE"
        return "NOTFOUND"
    except Exception:
        return "OFFLINE"


def get_idroom_by_idplayer(packet):
    try:
        p = json.loads(get_available_room(packet))
        return p["5"]["data"]["1"]["data"]["15"]["data"]
    except Exception:
        return None


def get_leader(packet):
    try:
        p = json.loads(get_available_room(packet))
        return p["5"]["data"]["1"]["data"]["8"]["data"]
    except Exception:
        return None


def save_to_cache(player_id, data):
    cache = {}
    if os.path.exists(CACHE_FILE):
        try:
            with open(CACHE_FILE, "rb") as f:
                cache = pickle.load(f)
        except Exception:
            cache = {}
    data["saved_at"] = time.time()
    cache[str(player_id)] = data
    with open(CACHE_FILE, "wb") as f:
        pickle.dump(cache, f)


def load_from_cache(player_id):
    if not os.path.exists(CACHE_FILE):
        return None
    try:
        with open(CACHE_FILE, "rb") as f:
            cache = pickle.load(f)
    except Exception:
        return None
    key = str(player_id)
    if key in cache:
        if time.time() - cache[key].get("saved_at", 0) > CACHE_TIMEOUT:
            del cache[key]
            with open(CACHE_FILE, "wb") as f:
                pickle.dump(cache, f)
            return None
        return cache[key]
    return None


def clear_cache_entry(player_id):
    if os.path.exists(CACHE_FILE):
        try:
            with open(CACHE_FILE, "rb") as f:
                cache = pickle.load(f)
            cache.pop(str(player_id), None)
            with open(CACHE_FILE, "wb") as f:
                pickle.dump(cache, f)
        except Exception:
            pass


def debug_file_cache():
    if not os.path.exists(CACHE_FILE):
        print("Cache: file does not exist")
        return
    try:
        with open(CACHE_FILE, "rb") as f:
            cache = pickle.load(f)
        print(f"Cache: {len(cache)} entries")
        for k, v in cache.items():
            age = time.time() - v.get("saved_at", 0)
            print(f"  {k}: {v.get('status','?')} (age {age:.1f}s)")
    except Exception as e:
        print(f"Cache debug error: {e}")


# ═══════════════════════════════════════════════════════════════════════════
#  /mimic helpers
# ═══════════════════════════════════════════════════════════════════════════
async def extract_emote_info(data_hex, key, iv):
    try:
        packet_json = json.loads(await DeCode_PackEt(data_hex[10:]))
    except Exception:
        return None
    for extractor in (extract_type_21, extract_type_26,
                      extract_type_5, generic_extract):
        info = extractor(packet_json)
        if info and info.get("sender_uid"):
            return info
    return None


def extract_type_21(packet_json):
    if packet_json.get("1") == 21:
        try:
            nested = packet_json["2"]["data"]["5"]["data"]
            sender = nested.get("1", {}).get("data")
            emote = nested.get("3", {}).get("data")
            if sender and emote:
                return {"sender_uid": sender, "emote_id": emote,
                        "packet_type": 21, "confidence": "high"}
        except Exception:
            pass
    return None


def extract_type_26(packet_json):
    if packet_json.get("1") == 26:
        try:
            data = packet_json["2"]["data"]
            sender = data.get("1", {}).get("data")
            emote = data.get("2", {}).get("data")
            if sender and emote:
                return {"sender_uid": sender, "emote_id": emote,
                        "packet_type": 26, "confidence": "high"}
        except Exception:
            pass
    return None


def extract_type_5(packet_json):
    if packet_json.get("1") == 5:
        try:
            data = packet_json["2"]["data"]
            sender = data.get("1", {}).get("data")
            emote = data.get("4", {}).get("data") or 909051015
            if sender:
                return {"sender_uid": sender, "emote_id": emote,
                        "packet_type": 5, "confidence": "medium"}
        except Exception:
            pass
    return None


def generic_extract(packet_json):
    uid, emote_id = None, None
    def search(obj):
        nonlocal uid, emote_id
        if isinstance(obj, dict):
            for k, v in obj.items():
                if k == "data" and isinstance(v, (int, str)) and str(v).isdigit():
                    num = int(v)
                    if 1_000_000 < num < 99_999_999_999 and not uid:
                        uid = num
                    elif str(v).startswith("909") and len(str(v)) >= 9:
                        emote_id = num
                elif isinstance(v, dict):
                    search(v)
                elif isinstance(v, list):
                    for item in v:
                        search(item)
    search(packet_json)
    if uid:
        return {"sender_uid": uid, "emote_id": emote_id or 909051015,
                "packet_type": "generic", "confidence": "medium"}
    return None


# ═══════════════════════════════════════════════════════════════════════════
#  /hi + /check
# ═══════════════════════════════════════════════════════════════════════════
async def equip_hi_emote(sender_uid, chat_id, chat_type, key, iv, region_default="IND"):
    def first_n(s, n=15):
        if not s:
            return "None"
        s = str(s)
        return s[:n] + ("..." if len(s) > n else "")

    if not is_admin_uid(sender_uid):
        await safe_send_message(chat_type, f"[B][C][{COL_RED}]This command is admin-only.",
                                sender_uid, chat_id, key, iv)
        return

    if not BOT_UID_FOR_HI or not BOT_PW_FOR_HI:
        await safe_send_message(chat_type, f"[B][C][{COL_RED}]Bot credentials not loaded.",
                                sender_uid, chat_id, key, iv)
        return

    await safe_send_message(
        chat_type,
        (f"[B][C][{COL_GOLD}]STEP 1: Loading credentials\n"
         f"[{COL_WHITE}]UID      : [{COL_GOLD}]{first_n(BOT_UID_FOR_HI, 5)}...\n"
         f"[{COL_WHITE}]Password : [{COL_GOLD}]{first_n(BOT_PW_FOR_HI, 5)}..."),
        sender_uid, chat_id, key, iv
    )
    await asyncio.sleep(0.5)

    try:
        import core as login_engine
        result = await login_engine.do_login(BOT_UID_FOR_HI, BOT_PW_FOR_HI, region_default)
    except Exception as e:
        await safe_send_message(chat_type, f"[B][C][{COL_RED}]Login error: {str(e)[:100]}",
                                sender_uid, chat_id, key, iv)
        return

    if not result:
        await safe_send_message(chat_type, f"[B][C][{COL_RED}]Login failed.",
                                sender_uid, chat_id, key, iv)
        return

    jwt_token = result["token"]
    region_local = result.get("region", region_default) or region_default

    await safe_send_message(
        chat_type,
        (f"[B][C][{COL_GREEN}]STEP 2: Login successful\n"
         f"[{COL_WHITE}]Region : [{COL_GOLD}]{region_local}\n"
         f"[{COL_WHITE}]JWT    : [{COL_GOLD}]{first_n(jwt_token, 15)}..."),
        sender_uid, chat_id, key, iv
    )
    await asyncio.sleep(0.5)

    region_server_map = {
        "BD": "https://clientbp.ggpolarbear.com",
        "IND": "https://client.ind.freefiremobile.com",
        "PK": "https://clientbp.ggpolarbear.com",
        "ME": "https://clientbp.ggpolarbear.com",
        "VN": "https://clientbp.ggpolarbear.com",
        "SG": "https://clientbp.ggpolarbear.com",
        "ID": "https://clientbp.ggpolarbear.com",
        "TH": "https://clientbp.ggpolarbear.com",
        "BR": "https://client.us.freefiremobile.com",
        "NA": "https://client.us.freefiremobile.com",
        "US": "https://client.us.freefiremobile.com",
        "RU": "https://clientbp.ggpolarbear.com",
    }
    server_url = region_server_map.get(region_local.upper())
    if not server_url:
        await safe_send_message(chat_type, f"[B][C][{COL_RED}]Region '{region_local}' not supported.",
                                sender_uid, chat_id, key, iv)
        return

    await safe_send_message(
        chat_type,
        (f"[B][C][{COL_GOLD}]STEP 3: Sending ChooseEmote\n"
         f"[{COL_WHITE}]URL   : [{COL_GOLD}]{server_url}/ChooseEmote\n"
         f"[{COL_WHITE}]Emote : [{COL_GOLD}]HI (ID: 909000001)"),
        sender_uid, chat_id, key, iv
    )
    await asyncio.sleep(1.5)

    emote_data = bytes.fromhex("CAF683222A25C7BEFEB51F59544DB313")
    headers = {
        "Accept-Encoding": "gzip", "Connection": "Keep-Alive",
        "Content-Type": "application/x-www-form-urlencoded",
        "Expect": "100-continue", "ReleaseVersion": "OB56",
        "User-Agent": "Dalvik/2.1.0 (Linux; U; Android 9; G011A Build/PI)",
        "X-GA": "v1 1", "X-Unity-Version": "2018.4.11f1",
        "Authorization": f"Bearer {jwt_token}",
    }
    url = f"{server_url}/ChooseEmote"

    try:
        async with aiohttp.ClientSession() as session:
            async with session.post(url, headers=headers, data=emote_data, ssl=False, timeout=10) as resp:
                status_code = resp.status
                response_body = await resp.read()
                response_text = response_body.decode("utf-8", errors="replace")
    except Exception as e:
        await safe_send_message(chat_type, f"[B][C][{COL_RED}]Request failed: {str(e)[:100]}",
                                sender_uid, chat_id, key, iv)
        return

    bot_nick = result.get("account_name", "Bot")
    if status_code == 200:
        result_msg = (
            f"[B][C][{COL_GREEN}]STEP 4: EMOTE EQUIPPED!\n"
            f"[{COL_WHITE}]----------------------------\n"
            f"[{COL_GOLD}]Nickname : [{COL_GREEN}]{bot_nick}\n"
            f"[{COL_GOLD}]UID      : [{COL_GREEN}]{result['bot_uid']}\n"
            f"[{COL_GOLD}]Emote    : [{COL_GREEN}]HI\n"
            f"[{COL_GOLD}]Region   : [{COL_GREEN}]{region_local}\n"
            f"[{COL_GOLD}]HTTP     : [{COL_GREEN}]{status_code}\n"
            f"[{COL_WHITE}]----------------------------"
        )
    elif b"BR_INVENTORY_NOT_ENOUGH_ITEMS" in response_body:
        result_msg = (
            f"[B][C][{COL_GOLD}]EMOTE NOT IN VAULT!\n"
            f"[{COL_WHITE}]----------------------------\n"
            f"[{COL_GOLD}]Bot      : [{COL_GREEN}]{bot_nick}\n"
            f"[{COL_GOLD}]UID      : [{COL_GREEN}]{result['bot_uid']}\n"
            f"[{COL_GOLD}]HTTP     : {status_code}\n"
            f"[{COL_GOLD}]Response : [{COL_RED}]Emote not owned.\n"
            f"[{COL_WHITE}]----------------------------"
        )
    else:
        short_response = response_text[:200] + ("..." if len(response_text) > 200 else "")
        result_msg = (
            f"[B][C][{COL_RED}]FAILED!\n"
            f"[{COL_WHITE}]----------------------------\n"
            f"[{COL_GOLD}]HTTP : {status_code}\n"
            f"[{COL_GOLD}]Body :\n[{COL_RED}]{short_response}\n"
            f"[{COL_WHITE}]----------------------------"
        )
    await safe_send_message(chat_type, result_msg, sender_uid, chat_id, key, iv)


async def check_ban_auto(uid):
    name, region_code = "N/A", "N/A"
    try:
        ok, data = await get_player_info(uid)
        if ok:
            b = data.get("basicInfo", {}) or {}
            name = b.get("nickname", "N/A")
            region_code = b.get("region", "N/A")
    except Exception:
        pass

    is_banned, period = 0, 0
    try:
        ok, bd = await check_banned(uid)
        if ok:
            is_banned = bd.get("data", {}).get("is_banned", 0)
            period = bd.get("data", {}).get("period", 0)
    except Exception:
        pass

    status_text = "BANNED" if is_banned else "NOT BANNED"
    status_color = COL_RED if is_banned else COL_GREEN
    if is_banned:
        period_text = f"{period} days" if period else "Permanent"
        period_color = "FF4444"
    else:
        period_text, period_color = "N/A", COL_GREEN

    return (
        f"[C][B][{COL_BLUE}]----------------------------\n"
        f"[C][B][{COL_MAG}]BAN STATUS CHECK\n"
        f"[C][{COL_BLUE}]----------------------------\n"
        f"[C][{COL_WHITE}]Name    : [{COL_CYAN}]{name}\n"
        f"[C][{COL_WHITE}]UID     : [{COL_CYAN}]{xMsGFixinG(uid)}\n"
        f"[C][{COL_WHITE}]Region  : [{COL_CYAN}]{region_code}\n"
        f"[C][{COL_WHITE}]Status  : [{status_color}]{status_text}\n"
        f"[C][{COL_WHITE}]Period  : [{period_color}]{period_text}\n"
        f"[C][B][{COL_BLUE}]----------------------------"
    )


# ═══════════════════════════════════════════════════════════════════════════
#  Online TCP Handler
# ═══════════════════════════════════════════════════════════════════════════


def _stop_all_spam():
    global ban_running, evo_cycle_running, freeze_running, fast_spam_running, custom_spam_running, msg_spam_running, reject_spam_running
    ban_running = False
    evo_cycle_running = False
    freeze_running = False
    fast_spam_running = False
    custom_spam_running = False
    msg_spam_running = False
    reject_spam_running = False
    for _t in list(spm_tasks.values()):
        try:
            _t.cancel()
        except Exception:
            pass
    spm_tasks.clear()
    for _t in (ban_task, evo_cycle_task, reject_spam_task, fast_spam_task, custom_spam_task, msg_spam_task, freeze_task, mg_spam_task):
        try:
            if _t:
                _t.cancel()
        except Exception:
            pass
    ban_targets.clear()
    print("[SPAM] sab spam band ho gaya")

# ── STORMY FX: multi-bot squad bus (ek bot ko command mile to baaki bhi join karein) ──
_BOTS_CMD_FILE = "bots_cmd.json"
_last_squad_ts = 0

def _broadcast_squad_cmd(text):
    try:
        with open(_BOTS_CMD_FILE, "w", encoding="utf-8") as f:
            json.dump({"cmd": text.strip(), "ts": time.time(), "origin": str(bot_uid)}, f)
    except Exception:
        pass

async def _squad_poller(key, iv):
    global _last_squad_ts
    while True:
        await asyncio.sleep(3)
        try:
            if not os.path.exists(_BOTS_CMD_FILE):
                continue
            with open(_BOTS_CMD_FILE, encoding="utf-8") as f:
                d = json.load(f)
            ts = float(d.get("ts", 0))
            if ts <= _last_squad_ts or str(d.get("origin")) == str(bot_uid):
                continue
            _last_squad_ts = ts
            cmd = str(d.get("cmd", "")).strip()
            if cmd.startswith("/join"):
                parts = cmd.split()
                if len(parts) >= 2:
                    pkt = await JoinSq_original(parts[1], key, iv)
                    if pkt and online_writer:
                        await SEndPacKeT(whisper_writer, online_writer, "OnLine", pkt)
                        print(f"[SQUAD-BUS] joined squad {parts[1]}")
            elif cmd == "/exit":
                pkt = await ExiT(None, key, iv)
                if pkt and online_writer:
                    await SEndPacKeT(whisper_writer, online_writer, "OnLine", pkt)
                    print("[SQUAD-BUS] left squad")
            elif cmd.startswith("/spm"):
                _p = cmd.split()
                if len(_p) >= 2:
                    _tgt = _p[1]
                    if _tgt not in spm_tasks or spm_tasks[_tgt].done():
                        spm_tasks[_tgt] = asyncio.create_task(spm_loop(_tgt, key, iv))
                    print(f"[SPM-BUS] started for {_tgt}")
            elif cmd.startswith("/stp"):
                _p = cmd.split()
                if len(_p) >= 2:
                    _tgt = _p[1]
                    if _tgt in spm_tasks:
                        spm_tasks[_tgt].cancel()
                    print(f"[SPM-BUS] stopped for {_tgt}")
        except Exception:
            pass

async def TcPOnLine(ip, port, key, iv, AutHToKen, reconnect_delay=0.5):
    asyncio.create_task(_squad_poller(key, iv))
    asyncio.create_task(_friend_auto_accept_loop())
    global online_writer, whisper_writer, region
    global pending_ghost_future, ghost_team_id, ghost_squad_code
    global emote_hijack, bot_uid

    ka_task = None
    while True:
        try:
            reader, writer = await asyncio.open_connection(ip, int(port))
            online_writer = writer
            token_bytes = bytes.fromhex(AutHToKen) if isinstance(AutHToKen, str) else AutHToKen
            writer.write(token_bytes)
            await writer.drain()
            print(f"[ONLINE] connected to {ip}:{port}")
            ka_task = asyncio.create_task(_keepalive_loop(writer, region, 3.0))

            while True:
                data = await reader.read(9999)
                if not data:
                    break
                hex_data = data.hex()

                if hex_data.startswith("0f00") and len(hex_data) > 100:
                    try:
                        proto_part = f'08{hex_data.split("08", 1)[1]}'
                        parsed = get_available_room(proto_part)
                        if parsed:
                            pj = json.loads(parsed)
                            if "2" in pj and pj["2"]["data"] == 15:
                                player_id = pj["5"]["data"]["1"]["data"]["1"]["data"]
                                player_status = get_player_status(proto_part)
                                entry = {
                                    "status": player_status, "packet": proto_part,
                                    "timestamp": time.time(), "full_packet": hex_data,
                                    "parsed_json": pj,
                                }
                                d1 = pj["5"]["data"]["1"]["data"]
                                if (d1.get("3", {}).get("data") == 1 and
                                        d1.get("11", {}).get("data") == 1):
                                    entry["special_state"] = "SOLO_WITH_FLAG_1"
                                if "IN ROOM" in player_status:
                                    rid = get_idroom_by_idplayer(proto_part)
                                    if rid: entry["room_id"] = rid
                                elif "INSQUAD" in player_status:
                                    lid = get_leader(proto_part)
                                    if lid: entry["leader_id"] = lid
                                save_to_cache(player_id, entry)
                                print(f"[CACHE] {player_id} = {player_status}")
                    except Exception as e:
                        print(f"Status parse error: {e}")
                    continue

                if hex_data.startswith('05') and len(hex_data) > 20 and emote_hijack:
                    try:
                        payload = hex_data[10:]
                        packet_str = await DeCode_PackEt(payload)
                        if not packet_str or '9090' not in packet_str:
                            try:
                                decrypted = await DEc_PacKeT(payload, key, iv)
                                packet_str = await DeCode_PackEt(decrypted)
                            except Exception:
                                pass
                        if packet_str and '9090' in packet_str:
                            emote_match = re.search(r'"data":\s*(9090\d{5})', packet_str)
                            if emote_match:
                                emote_id = emote_match.group(1)
                                all_ids = re.findall(r'"data":\s*(\d{8,12})', packet_str)
                                sender_uid = None
                                for u in all_ids:
                                    if str(u) != str(bot_uid) and not str(u).startswith('9090'):
                                        sender_uid = u
                                        break
                                if emote_id and sender_uid and str(sender_uid) != str(bot_uid):
                                    bot_self_emote = await Emote_k(int(bot_uid), int(emote_id), key, iv, region)
                                    if online_writer:
                                        online_writer.write(bot_self_emote)
                                        await online_writer.drain()
                                    print(f"[MIMIC] From: {sender_uid} Emote: {emote_id}")
                    except Exception as e:
                        print(f"Mimic error: {e}")

                if not hex_data.startswith("0500"):
                    continue

                try:
                    packet_json = json.loads(await DeCode_PackEt(hex_data[10:]))
                except Exception:
                    continue

                try:
                    if ('5' in packet_json and 'data' in packet_json['5'] and
                            '1' in packet_json['5']['data'] and '8' in packet_json['5']['data']):
                        owner = packet_json['5']['data']['1']['data']
                        code = packet_json['5']['data']['8']['data']
                        print(f"[INVITE] from {owner} code={code}")
                        join_pkt = await STORMYFXAccepted(owner, code, key, iv, region)
                        if join_pkt and online_writer:
                            await SEndPacKeT(whisper_writer, online_writer, 'OnLine', join_pkt)
                        join_pkt2 = await JoinSq_original(code, key, iv)
                        if join_pkt2 and online_writer:
                            await SEndPacKeT(whisper_writer, online_writer, 'OnLine', join_pkt2)
                        print(f"[INVITE-ACCEPT] sent for code={code}")
                except Exception:
                    pass

                try:
                    uid_g, chat_code, squad_code = await GeTSQDaTa(packet_json)
                    if uid_g is not None:
                        INV_JOIN = await AutH_Chat(3, uid_g, chat_code, key, iv)
                        await SEndPacKeT(whisper_writer, online_writer, 'ChaT', INV_JOIN)
                        asyncio.create_task(send_welcome(uid_g, key, iv))
                        try:
                            p1 = await DEVIL1(uid_g, key, iv)
                            p2 = await DEVIL(uid_g, key, iv)
                            if p1 and online_writer:
                                online_writer.write(p1)
                                await online_writer.drain()
                                await asyncio.sleep(0.2)
                            if p2 and online_writer:
                                online_writer.write(p2)
                                await online_writer.drain()
                        except Exception:
                            pass
                except Exception:
                    pass

                try:
                    if pending_ghost_future and not pending_ghost_future.done():
                        f5 = packet_json.get('5', {}).get('data', {})
                        if '31' in f5:
                            ghost_squad_code = f5['31'].get('data')
                        if '1' in f5:
                            ghost_team_id = f5['1'].get('data')
                        if ghost_team_id and ghost_squad_code:
                            pending_ghost_future.set_result(True)
                except Exception:
                    pass

                try:
                    if packet_json.get('4', {}).get('data') == 8:
                        f5 = packet_json.get('5', {}).get('data', {})
                        if f5.get('2', {}).get('data') == 5:
                            chat_code = f5.get('17', {}).get('data')
                            if chat_code is not None:
                                WELCOMED.pop(chat_code, None)
                                LeAvE = await leave_channel_req(chat_code, 3, key, iv)
                                await SEndPacKeT(whisper_writer, online_writer, 'ChaT', LeAvE)
                                print("[KICK] Left the channel")
                except Exception:
                    pass

            if ka_task:
                ka_task.cancel()
            writer.close()
            await writer.wait_closed()
            online_writer = None
        except Exception as e:
            print(f"Online error: {ip}:{port} - {e}")
            if ka_task:
                ka_task.cancel()
            online_writer = None
        await asyncio.sleep(reconnect_delay)


# ═══════════════════════════════════════════════════════════════════════════
#  Chat TCP Handler
# ═══════════════════════════════════════════════════════════════════════════
async def TcPChaT(ip, port, AutHToKen, key, iv, ready_event, region,
                  clan_id=None, clan_data=None, reconnect_delay=0.5):
    global whisper_writer, online_writer, spm_tasks, ToKen, bot_uid
    global bot_enabled, emote_hijack, spam_targets
    global evo_cycle_running, evo_cycle_task, ban_task, ban_running, ban_targets
    global fast_spam_running, fast_spam_task
    global custom_spam_running, custom_spam_task
    global msg_spam_running, msg_spam_task, mg_spam_task
    global reject_spam_running, reject_spam_task
    global freeze_running, freeze_task
    global _clan_message_task, _clan_msg_key, _clan_msg_iv
    global _clan_msg_bot_uid, _clan_msg_clan_id

    print(f"[CHAT] {region} connecting...")

    chat_ka_task = None
    while True:
        try:
            reader, writer = await asyncio.open_connection(ip, int(port))
            whisper_writer = writer
            bytes_payload = bytes.fromhex(AutHToKen) if isinstance(AutHToKen, str) else AutHToKen
            whisper_writer.write(bytes_payload)
            await whisper_writer.drain()
            ready_event.set()
            print(f"[CHAT] connected to {ip}:{port}")
            chat_ka_task = asyncio.create_task(_keepalive_loop(writer, region, 8.0))

            if clan_id and clan_data:
                try:
                    pK = await AuthClan(clan_id, clan_data, key, iv)
                    whisper_writer.write(pK)
                    await whisper_writer.drain()
                    print(f"[CLAN] AuthClan sent for clan {clan_id}")
                except Exception as e:
                    print(f"[CLAN] AuthClan failed: {e}")

            if clan_id and clan_id > 0:
                if _clan_message_task is None or _clan_message_task.done():
                    _clan_msg_key = key
                    _clan_msg_iv = iv
                    _clan_msg_bot_uid = int(bot_uid) if bot_uid else 0
                    _clan_msg_clan_id = int(clan_id)
                    _clan_message_task = asyncio.create_task(clan_message_loop())
                    print(f"[CLAN] Auto-message task started for clan {_clan_msg_clan_id}")

            for tgt in spam_targets:
                if tgt not in spm_tasks or spm_tasks[tgt].done():
                    spm_tasks[tgt] = asyncio.create_task(spm_loop(tgt, key, iv))

            while True:
                data = await reader.read(9999)
                if not data:
                    break
                if not data.hex().startswith("120000"):
                    continue

                try:
                    response = await DecodeWhisperMessage(data.hex()[10:])
                    uid = response.Data.uid
                    chat_id = response.Data.Chat_ID
                    XX = response.Data.chat_type
                    inPuTMsG = response.Data.msg.lower()
                    msg_raw = response.Data.msg
                except Exception:
                    continue

                try:
                    msg_str = await DeCode_PackEt(data.hex()[10:])
                    chatdata = json.loads(msg_str) if msg_str else {}
                    if "5" in chatdata and "data" in chatdata["5"]:
                        inner = chatdata["5"]["data"]
                        if "8" in inner and "data" in inner["8"]:
                            raw_data = inner["8"]["data"]
                            try:
                                data_json = json.loads(raw_data)
                                packet_type = data_json.get("type")

                                if packet_type == "Sticker":
                                    target_uid = inner["1"]["data"]
                                    if str(target_uid) != str(bot_uid) and NUMBER_EMOTES:
                                        random_emote_key = random.choice(list(NUMBER_EMOTES.keys()))
                                        emote_id = NUMBER_EMOTES[random_emote_key]
                                        emote_packet = await Emote_k(int(target_uid), int(emote_id), key, iv, region)
                                        if emote_packet and online_writer:
                                            online_writer.write(emote_packet)
                                            await online_writer.drain()
                                        if is_admin_uid(target_uid):
                                            honorific = admin_honorific(target_uid)
                                            sticker_reply = f"[B][C][{COL_GREEN}]Emote sent, {honorific}!"
                                        else:
                                            sticker_reply = random.choice([
                                                f"[B][C][{COL_GREEN}]Wow! Nice emote!",
                                                f"[B][C][{COL_GOLD}]Haha, your emote is cute!",
                                                f"[B][C][{COL_CYAN}]Looks great!",
                                                f"[B][C][{COL_MAG}]Love your emote!",
                                                f"[B][C][{COL_GREEN}]Nice one bro!",
                                                f"[B][C][{COL_ORANGE}]That emote is fire!",
                                                f"[B][C][{COL_CYAN}]You're awesome!",
                                            ])
                                        await safe_send_message(XX, sticker_reply, target_uid, chat_id, key, iv)

                                elif packet_type == "Title":
                                    sender_uid = inner["1"]["data"]
                                    title_id = data_json.get("TitleID")
                                    if str(sender_uid) != str(bot_uid):
                                        try:
                                            nickname = response.Data.Details.Nickname
                                        except Exception:
                                            nickname = "Player"
                                        if is_admin_uid(sender_uid):
                                            honorific = admin_honorific(sender_uid)
                                            reply_msg = random.choice([
                                                f"[B][C][{COL_GREEN}]Welcome {honorific} {nickname}, title copied!",
                                                f"[B][C][{COL_CYAN}]{honorific} {nickname}, title looks great!",
                                                f"[B][C][{COL_GOLD}]{honorific} {nickname}! Your style is best!",
                                                f"[B][C][{COL_MAG}]Welcome {honorific} {nickname}!",
                                            ])
                                        else:
                                            reply_msg = random.choice([
                                                f"[B][C][{COL_GREEN}]Wow {nickname}, nice title!",
                                                f"[B][C][{COL_GOLD}]Nice title {nickname}!",
                                                f"[B][C][{COL_CYAN}]{nickname}, your title is fire!",
                                                f"[B][C][{COL_MAG}]Haha {nickname}, cool title!",
                                                f"[B][C][{COL_GREEN}]{nickname}, title looks great!",
                                            ])
                                        await safe_send_message(XX, reply_msg, sender_uid, chat_id, key, iv)
                                        await asyncio.sleep(0.5)
                                        title_packet = await convert_kyro_to_your_system(
                                            target_uid=sender_uid, chat_id=chat_id,
                                            key=key, iv=iv, nickname=BRAND, title_id=title_id
                                        )
                                        if title_packet and whisper_writer:
                                            whisper_writer.write(title_packet)
                                            await whisper_writer.drain()
                                            print(f"[TITLE] {title_id} copied from {sender_uid}")
                                        if NUMBER_EMOTES:
                                            random_key = random.choice(list(NUMBER_EMOTES.keys()))
                                            emote_id = NUMBER_EMOTES[random_key]
                                            emote_pkt = await Emote_k(int(sender_uid), int(emote_id), key, iv, region)
                                            if emote_pkt and online_writer:
                                                online_writer.write(emote_pkt)
                                                await online_writer.drain()
                            except Exception:
                                pass
                except Exception:
                    pass

                if not bot_enabled and not inPuTMsG.strip().startswith('/on'):
                    if inPuTMsG.strip() != '/on':
                        continue

                # ────────── /menu ──────────
                _parts = inPuTMsG.strip().split()
                _need_arg = {'/info': '/info <uid>', '/check': '/check <uid>', '/add': '/add <uid>', '/remove': '/remove <uid>', '/join': '/join <code>', '/spm': '/spm <uid>', '/stp': '/stp <uid>', '/ban': '/ban <uid>', '/reject': '/reject <uid>', '/gh': '/gh <uid>'}
                if _parts and _parts[0] in _need_arg and len(_parts) < 2:
                    await safe_send_message(XX, f"[B][C][{COL_RED}]Usage: {_need_arg[_parts[0]]}", uid, chat_id, key, iv)
                    continue

                if inPuTMsG.strip().startswith(('/join', '/exit', '/spm', '/stp')):
                    _broadcast_squad_cmd(inPuTMsG.strip())
                if inPuTMsG.strip().startswith('/menu'):
                    parts = inPuTMsG.strip().split()
                    page = 1
                    if len(parts) >= 2:
                        try:
                            page = int(parts[1])
                        except Exception:
                            page = 1
                    try:
                        menu_text = get_menu_page(page, per_page=5)
                        await safe_send_message(XX, menu_text, uid, chat_id, key, iv)
                    except Exception as e:
                        print(f"/menu error: {e}")

                # ────────── /on /off ──────────
                elif inPuTMsG.strip() == '/on':
                    if not is_admin_uid(uid):
                        await safe_send_message(XX, f"[B][C][{COL_RED}]Admin only command.",
                                                uid, chat_id, key, iv)
                    else:
                        bot_enabled = True
                        await safe_send_message(XX, f"[B][C][{COL_GREEN}]Bot enabled",
                                                uid, chat_id, key, iv)

                elif inPuTMsG.strip() == '/off':
                    if not is_admin_uid(uid):
                        await safe_send_message(XX, f"[B][C][{COL_RED}]Admin only command.",
                                                uid, chat_id, key, iv)
                    else:
                        bot_enabled = False
                        _stop_all_spam()
                        await safe_send_message(XX, f"[B][C][{COL_RED}]Bot disabled",
                                                uid, chat_id, key, iv)

                # ────────── /help ──────────
                if inPuTMsG.strip() in ("/help", "help", "bot help", "/lucky"):
                    help_pages = [
                        f"""[B][C][{COL_BLUE}]--- SQUAD ---
[C][B][{COL_WHITE}]|- /join <code>     [{COL_CYAN}]Join squad
[C][B][{COL_WHITE}]|- /exit            [{COL_CYAN}]Leave
[C][B][{COL_WHITE}]|- /5               [{COL_CYAN}]5-player group
[C][B][{COL_WHITE}]|- /spm <uid>       [{COL_CYAN}]Send request
[C][B][{COL_WHITE}]|- /stp <uid>       [{COL_CYAN}]Stop request
[B][C][{COL_BLUE}]-------------""",
                        f"""[B][C][{COL_BLUE}]--- SPAM ---
[C][B][{COL_WHITE}]|- /gh <uid>        [{COL_CYAN}]Ghost join
[C][B][{COL_WHITE}]|- /ban <uid>       [{COL_CYAN}]Ban spam
[C][B][{COL_WHITE}]|- /reject <uid>    [{COL_CYAN}]Reject spam
[C][B][{COL_WHITE}]|- /reject_stop     [{COL_CYAN}]Stop
[C][B][{COL_WHITE}]|- /s1 - /s5        [{COL_CYAN}]Badge modes
[B][C][{COL_BLUE}]-------------""",
                        f"""[B][C][{COL_ORANGE}]--- EMOTE ---
[C][B][{COL_WHITE}]|- /e <uid> <emote>  [{COL_CYAN}]Send emote
[C][B][{COL_WHITE}]|- /e <name>         [{COL_CYAN}]ByName emote
[C][B][{COL_WHITE}]|- /evo <uid> <1-21> [{COL_CYAN}]Evo emote
[C][B][{COL_WHITE}]|- /evos             [{COL_CYAN}]Start evo
[C][B][{COL_WHITE}]|- /sevos            [{COL_CYAN}]Stop evo
[C][B][{COL_WHITE}]|- /sticker          [{COL_CYAN}]Sticker
[B][C][{COL_ORANGE}]-------------""",
                        f"""[B][C][{COL_ORANGE}]--- TITLE ---
[C][B][{COL_WHITE}]|- /title            [{COL_CYAN}]All titles
[C][B][{COL_WHITE}]|- /animation <1-12> [{COL_CYAN}]Animation
[C][B][{COL_WHITE}]|- /b <1-13>         [{COL_CYAN}]Bundle
[C][B][{COL_WHITE}]|- /ice <uid>        [{COL_CYAN}]Ice emote
[C][B][{COL_WHITE}]|- /room <uid>       [{COL_CYAN}]Room emote
[C][B][{COL_WHITE}]|- 1, 2, 3...        [{COL_CYAN}]Number emote
[B][C][{COL_ORANGE}]-------------""",
                        f"""[B][C][{COL_MAG}]--- CHAT 1 ---
[C][B][{COL_WHITE}]|- /love <name>      [{COL_CYAN}]Love
[C][B][{COL_WHITE}]|- /praisa <name>    [{COL_CYAN}]Praise
[C][B][{COL_WHITE}]|- /gali <name>      [{COL_CYAN}]Funny
[C][B][{COL_WHITE}]|- /rt <name>        [{COL_CYAN}]Roast
[C][B][{COL_WHITE}]|- /later <name>     [{COL_CYAN}]Love letter
[C][B][{COL_WHITE}]|- /sadlater <name>  [{COL_CYAN}]Sad letter
[B][C][{COL_MAG}]-------------""",
                        f"""[B][C][{COL_MAG}]--- CHAT 2 ---
[C][B][{COL_WHITE}]|- /joke             [{COL_CYAN}]Joke
[C][B][{COL_WHITE}]|- /dare             [{COL_CYAN}]Dare
[C][B][{COL_WHITE}]|- /truth            [{COL_CYAN}]Truth
[C][B][{COL_WHITE}]|- /wyr              [{COL_CYAN}]WYR game
[C][B][{COL_WHITE}]|- /quiz             [{COL_CYAN}]Quiz
[C][B][{COL_WHITE}]|- /roll             [{COL_CYAN}]Dice roll
[C][B][{COL_WHITE}]|- /zodiac           [{COL_CYAN}]Zodiac
[C][B][{COL_WHITE}]|- /weather          [{COL_CYAN}]Weather
[C][B][{COL_WHITE}]|- /luck <name>      [{COL_CYAN}]Luck
[B][C][{COL_MAG}]-------------""",
                        f"""[B][C][{COL_GREEN}]--- INFO ---
[C][B][{COL_WHITE}]|- /info <uid>       [{COL_CYAN}]Player info
[C][B][{COL_WHITE}]|- /check <uid>      [{COL_CYAN}]Status
[C][B][{COL_WHITE}]|- /status           [{COL_CYAN}]Bot status
[C][B][{COL_WHITE}]|- /ai <text>        [{COL_CYAN}]AI chat
[C][B][{COL_WHITE}]|- /menu             [{COL_CYAN}]Emote menu
[C][B][{COL_WHITE}]|- /help             [{COL_CYAN}]This menu
[B][C][{COL_GREEN}]-------------""",
                        f"""[B][C][{COL_PURPLE}]--- ADMIN ONLY ---
[C][B][{COL_WHITE}]|- /on               [{COL_CYAN}]Bot on
[C][B][{COL_WHITE}]|- /off              [{COL_CYAN}]Bot off
[C][B][{COL_WHITE}]|- /hi               [{COL_CYAN}]Login info
[C][B][{COL_WHITE}]|- /add <uid>        [{COL_CYAN}]Friend request
[C][B][{COL_WHITE}]|- /remove <uid>     [{COL_CYAN}]Remove friend
[C][B][{COL_WHITE}]|- /mimic_on/off     [{COL_CYAN}]Emote mimic
[B][C][{COL_PURPLE}]-------------""",
                        f"""[B][C][{COL_GOLD}]=========================
[C][B][{COL_WHITE}]       {BRAND}
[C][B][{COL_WHITE}]OWNER     : {OWNER}
[C][B][{COL_WHITE}]DEVELOPER : {DEVELOPER}
[B][C][{COL_GOLD}]========================""",
                    ]
                    for m in help_pages:
                        await safe_send_message(XX, m, uid, chat_id, key, iv)
                        await asyncio.sleep(0.15)

                # ────────── /e emote ──────────
                elif inPuTMsG.strip().startswith('/e '):
                    parts = inPuTMsG.strip().split()
                    try:
                        target_uid = int(parts[1])
                        emote_arg = parts[2] if len(parts) >= 3 else None
                        if emote_arg:
                            if emote_arg.isdigit():
                                emote_id = int(emote_arg)
                            else:
                                emote_id = NAME_TO_EMOTE_ID.get(emote_arg.lower()) or NAME_EMOTES.get(emote_arg.lower())
                        else:
                            emote_id = 909000001
                        if emote_id:
                            H = await Emote_k(int(target_uid), int(emote_id), key, iv, region)
                            await SEndPacKeT(whisper_writer, online_writer, 'OnLine', H)
                            await safe_send_message(
                                XX,
                                f"[B][C][{COL_GREEN}]Emote {emote_id} sent to {target_uid}",
                                uid, chat_id, key, iv
                            )
                        else:
                            await safe_send_message(
                                XX, f"[B][C][{COL_RED}]Emote not found",
                                uid, chat_id, key, iv
                            )
                    except Exception as e:
                        await safe_send_message(
                            XX, f"[B][C][{COL_RED}]Usage: /e <uid> <emote>",
                            uid, chat_id, key, iv
                        )

                # ────────── /s1 - /s5 ──────────
                elif any(inPuTMsG.strip().startswith(f'/s{i}') for i in range(1, 6)):
                    cmd = inPuTMsG.strip().split()[0][1:]
                    if is_admin_uid(uid):
                        await handle_badge_command(cmd, inPuTMsG, uid, chat_id, key, iv, region, XX)
                    else:
                        await safe_send_message(
                            XX, f"[B][C][{COL_RED}]Admin only command.",
                            uid, chat_id, key, iv
                        )

                # ────────── /sticker ──────────
                elif inPuTMsG.strip().startswith('/sticker'):
                    try:
                        parts = inPuTMsG.strip().split()
                        target_uid = int(parts[1]) if len(parts) >= 2 else uid
                        pkt = await send_sticker_packet(target_uid, chat_id, key, iv)
                        if pkt and whisper_writer:
                            whisper_writer.write(pkt)
                            await whisper_writer.drain()
                            await safe_send_message(
                                XX,
                                f"[B][C][{COL_GREEN}]Sticker sent to {target_uid}",
                                uid, chat_id, key, iv
                            )
                    except Exception as e:
                        print(f"Sticker error: {e}")

                # ────────── /info ──────────
                elif inPuTMsG.strip().startswith('/info'):
                    parts = inPuTMsG.strip().split()
                    if len(parts) >= 2:
                        target_uid = parts[1]
                        try:
                            ok, data = await get_player_info(target_uid)
                            if ok:
                                m1, m2, m3 = format_player_info(data)
                                for m in (m1, m2, m3):
                                    await safe_send_message(XX, m, uid, chat_id, key, iv)
                                    await asyncio.sleep(0.15)
                            else:
                                await safe_send_message(
                                    XX, f"[B][C][{COL_RED}]Info fetch failed",
                                    uid, chat_id, key, iv
                                )
                        except Exception as e:
                            print(f"/info error: {e}")

                # ────────── /check ──────────
                elif inPuTMsG.strip().startswith('/check'):
                    parts = inPuTMsG.strip().split()
                    if len(parts) >= 2:
                        target_uid = parts[1]
                        try:
                            msg = await check_ban_auto(target_uid)
                            await safe_send_message(XX, msg, uid, chat_id, key, iv)
                        except Exception as e:
                            print(f"/check error: {e}")

                # ────────── /hi ──────────
                elif inPuTMsG.strip() == '/hi':
                    try:
                        await equip_hi_emote(uid, chat_id, XX, key, iv)
                    except Exception as e:
                        print(f"/hi error: {e}")

                # ────────── /status ──────────
                elif inPuTMsG.strip() == '/status':
                    try:
                        cached = load_from_cache(bot_uid)
                        status_txt = cached.get("status", "OFFLINE") if cached else "OFFLINE"
                        await safe_send_message(
                            XX,
                            (f"[B][C][{COL_GOLD}]BOT STATUS\n"
                             f"[{COL_WHITE}]Bot UID : [{COL_CYAN}]{bot_uid}\n"
                             f"[{COL_WHITE}]Region  : [{COL_CYAN}]{region}\n"
                             f"[{COL_WHITE}]Enabled : [{COL_GREEN}]{bot_enabled}\n"
                             f"[{COL_WHITE}]Status  : [{COL_CYAN}]{status_txt}\n"
                             f"[{COL_WHITE}]Owner   : [{COL_GOLD}]{OWNER}\n"
                             f"[{COL_WHITE}]Dev     : [{COL_GOLD}]{DEVELOPER}"),
                            uid, chat_id, key, iv
                        )
                    except Exception as e:
                        print(f"/status error: {e}")

                # ────────── /add <uid> ──────────
                elif inPuTMsG.strip().startswith('/add'):
                    if not is_admin_uid(uid):
                        await safe_send_message(XX, f"[B][C][{COL_RED}]Admin only command.",
                                                uid, chat_id, key, iv)
                        continue
                    parts = inPuTMsG.strip().split()
                    if len(parts) >= 2:
                        target_uid = parts[1]
                        ok, msg = await send_friend_request(target_uid, ToKen, region)
                        await safe_send_message(
                            XX, f"[B][C][{COL_GREEN if ok else COL_RED}]{msg}",
                            uid, chat_id, key, iv
                        )

                # ────────── /remove <uid> ──────────
                elif inPuTMsG.strip().startswith('/remove'):
                    if not is_admin_uid(uid):
                        await safe_send_message(XX, f"[B][C][{COL_RED}]Admin only command.",
                                                uid, chat_id, key, iv)
                        continue
                    parts = inPuTMsG.strip().split()
                    if len(parts) >= 2:
                        target_uid = parts[1]
                        ok, msg = await remove_friend(target_uid, ToKen, region)
                        await safe_send_message(
                            XX, f"[B][C][{COL_GREEN if ok else COL_RED}]{msg}",
                            uid, chat_id, key, iv
                        )

                # ────────── /mimic_on /off ──────────
                elif inPuTMsG.strip() == '/mimic_on':
                    if is_admin_uid(uid):
                        emote_hijack = True
                        await safe_send_message(
                            XX, f"[B][C][{COL_GREEN}]Emote mimic ON",
                            uid, chat_id, key, iv
                        )

                elif inPuTMsG.strip() == '/mimic_off':
                    if is_admin_uid(uid):
                        emote_hijack = False
                        await safe_send_message(
                            XX, f"[B][C][{COL_RED}]Emote mimic OFF",
                            uid, chat_id, key, iv
                        )

                # ────────── /evos /sevos ──────────
                elif inPuTMsG.strip().startswith('/evos'):
                    if is_admin_uid(uid):
                        parts = inPuTMsG.strip().split()
                        if len(parts) >= 2:
                            uids = parts[1].split(',') if len(parts) >= 2 else [str(uid)]
                            evo_cycle_running = True
                            evo_cycle_task = asyncio.create_task(
                                evo_gun_cycle(uids, EVO_IDS, key, iv, region)
                            )
                            await safe_send_message(
                                XX, f"[B][C][{COL_GREEN}]Evo cycle started for {len(uids)} users",
                                uid, chat_id, key, iv
                            )

                elif inPuTMsG.strip() == '/sevos':
                    if is_admin_uid(uid):
                        evo_cycle_running = False
                        if evo_cycle_task:
                            evo_cycle_task.cancel()
                        await safe_send_message(
                            XX, f"[B][C][{COL_RED}]Evo cycle stopped",
                            uid, chat_id, key, iv
                        )

                # ────────── /ban /reject ──────────
                elif inPuTMsG.strip() in ('/stopall', '/stop_all', '/spam_stop', '/spamstop'):
                    if is_admin_uid(uid):
                        _stop_all_spam()
                        await safe_send_message(
                            XX, f"[B][C][{COL_RED}]Sab spam BAND ho gaya",
                            uid, chat_id, key, iv
                        )

                elif inPuTMsG.strip() == '/ban_stop':
                    if is_admin_uid(uid):
                        _stop_all_spam()
                        await safe_send_message(
                            XX, f"[B][C][{COL_RED}]Ban spam BAND ho gaya",
                            uid, chat_id, key, iv
                        )

                elif inPuTMsG.strip().startswith('/ban'):
                    if is_admin_uid(uid):
                        parts = inPuTMsG.strip().split()
                        if len(parts) >= 2:
                            ban_targets.add(parts[1])
                            if not ban_running:
                                ban_task = asyncio.create_task(ban_loop(key, iv))
                            await safe_send_message(
                                XX, f"[B][C][{COL_GREEN}]Ban started for {parts[1]}",
                                uid, chat_id, key, iv
                            )

                elif inPuTMsG.strip().startswith('/reject '):
                    if is_admin_uid(uid):
                        parts = inPuTMsG.strip().split()
                        if len(parts) >= 2:
                            reject_spam_running = True
                            reject_spam_task = asyncio.create_task(
                                reject_spam_loop(parts[1], key, iv)
                            )
                            await safe_send_message(
                                XX, f"[B][C][{COL_GREEN}]Reject spam started for {parts[1]}",
                                uid, chat_id, key, iv
                            )

                elif inPuTMsG.strip() == '/reject_stop':
                    if is_admin_uid(uid):
                        reject_spam_running = False
                        if reject_spam_task:
                            reject_spam_task.cancel()
                        await safe_send_message(
                            XX, f"[B][C][{COL_RED}]Reject spam stopped",
                            uid, chat_id, key, iv
                        )

                # ────────── /spm /stp ──────────
                elif inPuTMsG.strip().startswith('/spm'):
                    if is_admin_uid(uid):
                        parts = inPuTMsG.strip().split()
                        if len(parts) >= 2:
                            tgt = parts[1]
                            spam_targets.add(tgt)
                            save_spam_targets()
                            print(f"[SPM-CMD] from {uid} target={tgt}")
                            if tgt not in spm_tasks or spm_tasks[tgt].done():
                                spm_tasks[tgt] = asyncio.create_task(spm_loop(tgt, key, iv))
                            await safe_send_message(
                                XX, f"[B][C][{COL_GREEN}]SPM started for {tgt}",
                                uid, chat_id, key, iv
                            )

                elif inPuTMsG.strip().startswith('/stp'):
                    if is_admin_uid(uid):
                        parts = inPuTMsG.strip().split()
                        if len(parts) >= 2:
                            tgt = parts[1]
                            spam_targets.discard(tgt)
                            save_spam_targets()
                            if tgt in spm_tasks:
                                spm_tasks[tgt].cancel()
                            await safe_send_message(
                                XX, f"[B][C][{COL_RED}]SPM stopped for {tgt}",
                                uid, chat_id, key, iv
                            )

                # ────────── /ai ──────────
                elif inPuTMsG.strip() == '/myuid':
                    await safe_send_message(
                        XX, f"[B][C][{COL_CYAN}]Tumhara UID: [{COL_GOLD}]{uid}",
                        uid, chat_id, key, iv
                    )

                elif inPuTMsG.strip() == '/ping':
                    await safe_send_message(
                        XX, f"[B][C][{COL_GREEN}]Pong! STORMY FX bot online hai",
                        uid, chat_id, key, iv
                    )

                elif inPuTMsG.strip() == '/bots':
                    await safe_send_message(
                        XX,
                        f"[B][C][{COL_GOLD}]STORMY FX BOTS\n"
                        f"[C][{COL_WHITE}]1. STORM_089714 — 19507668147\n"
                        f"[C][{COL_WHITE}]2. STORM_466728 — 19507694166\n"
                        f"[C][{COL_WHITE}]3. STORM_419099 — 19507693878",
                        uid, chat_id, key, iv
                    )

                elif inPuTMsG.strip() == '/about':
                    await safe_send_message(
                        XX,
                        f"[B][C][{COL_GOLD}]STORMY FX\n"
                        f"[C][{COL_WHITE}]OB56 TCP Bot — 24x7 Online\n"
                        f"[C][{COL_WHITE}]Owner : {OWNER}\n"
                        f"[C][{COL_CYAN}]/help — sab commands",
                        uid, chat_id, key, iv
                    )

                elif inPuTMsG.strip().startswith('/ai '):
                    parts = inPuTMsG.strip().split(maxsplit=1)
                    if len(parts) >= 2:
                        query = parts[1]
                        try:
                            reply = await ai_chat(query)
                            await safe_send_message(
                                XX, f"[B][C][{COL_CYAN}]{reply}",
                                uid, chat_id, key, iv
                            )
                        except Exception as e:
                            await safe_send_message(
                                XX, f"[B][C][{COL_RED}]AI error: {str(e)[:60]}",
                                uid, chat_id, key, iv
                            )

                # ────────── /love /praisa /gali /rt /later /sadlater ──────────
                elif inPuTMsG.strip().startswith(('/love ', '/praisa ', '/gali ',
                                                    '/rt ', '/later ', '/sadlater ')):
                    try:
                        parts = inPuTMsG.strip().split(maxsplit=1)
                        cmd = parts[0]
                        target = parts[1] if len(parts) >= 2 else "Unknown"
                        msg = await chat_command_reply(cmd, target)
                        await safe_send_message(XX, msg, uid, chat_id, key, iv)
                    except Exception as e:
                        print(f"Chat cmd error: {e}")

                # ────────── /joke /dare /truth /wyr /quiz /roll /zodiac /weather /luck ──────────
                elif inPuTMsG.strip().startswith(('/joke', '/dare', '/truth', '/wyr',
                                                    '/quiz', '/roll', '/zodiac',
                                                    '/weather', '/luck ')):
                    try:
                        parts = inPuTMsG.strip().split(maxsplit=1)
                        cmd = parts[0]
                        target = parts[1] if len(parts) >= 2 else ""
                        msg = await fun_command_reply(cmd, target)
                        await safe_send_message(XX, msg, uid, chat_id, key, iv)
                    except Exception as e:
                        print(f"Fun cmd error: {e}")

                # ────────── /join <code> ──────────
                elif inPuTMsG.strip().startswith('/join'):
                    try:
                        parts = inPuTMsG.strip().split()
                        if len(parts) >= 2:
                            code = parts[1]
                            join_pkt = await JoinSq_original(code, key, iv)
                            if join_pkt and online_writer:
                                await SEndPacKeT(whisper_writer, online_writer, 'OnLine', join_pkt)
                                await safe_send_message(
                                    XX, f"[B][C][{COL_GREEN}]Joined squad: {code}",
                                    uid, chat_id, key, iv
                                )
                    except Exception as e:
                        print(f"/join error: {e}")

                # ────────── /exit ──────────
                elif inPuTMsG.strip() == '/exit':
                    try:
                        leave_packet = await ExiT(None, key, iv)
                        await SEndPacKeT(whisper_writer, online_writer, 'OnLine', leave_packet)
                        await safe_send_message(
                            XX, f"[B][C][{COL_GREEN}]Left the squad",
                            uid, chat_id, key, iv
                        )
                    except Exception as e:
                        print(f"/exit error: {e}")

                # ────────── /5 ──────────
                elif inPuTMsG.strip() == '/5':
                    try:
                        await safe_send_message(
                            XX, f"[B][C][{COL_CYAN}]5-player group request sent",
                            uid, chat_id, key, iv
                        )
                    except Exception as e:
                        print(f"/5 error: {e}")

                # ────────── /gh <uid> ──────────
                elif inPuTMsG.strip().startswith('/gh'):
                    if is_admin_uid(uid):
                        parts = inPuTMsG.strip().split()
                        if len(parts) >= 2:
                            target_uid = parts[1]
                            try:
                                ghost_pkt = await GhostPakcet(
                                    target_uid, BRAND, "12345678", key, iv
                                )
                                if ghost_pkt and online_writer:
                                    await SEndPacKeT(whisper_writer, online_writer, 'OnLine', ghost_pkt)
                                    await safe_send_message(
                                        XX, f"[B][C][{COL_GREEN}]Ghost join sent: {target_uid}",
                                        uid, chat_id, key, iv
                                    )
                            except Exception as e:
                                print(f"/gh error: {e}")

                # ────────── /title ──────────
                elif inPuTMsG.strip() == '/title':
                    try:
                        titles_text = (
                            f"[B][C][{COL_GOLD}]AVAILABLE TITLES\n"
                            f"[{COL_WHITE}]----------------------------\n"
                            f"[{COL_CYAN}]905090075 [{COL_WHITE}]Craftland Hero\n"
                            f"[{COL_CYAN}]904990072 [{COL_WHITE}]Legend\n"
                            f"[{COL_CYAN}]904990069 [{COL_WHITE}]Elite\n"
                            f"[{COL_CYAN}]905190079 [{COL_WHITE}]Pro Player\n"
                            f"[{COL_CYAN}]904090014 [{COL_WHITE}]Rookie\n"
                            f"[{COL_WHITE}]----------------------------\n"
                            f"[{COL_GOLD}]Use: /title_apply <id>"
                        )
                        await safe_send_message(XX, titles_text, uid, chat_id, key, iv)
                    except Exception as e:
                        print(f"/title error: {e}")

                # ────────── /animation <1-12> ──────────
                elif inPuTMsG.strip().startswith('/animation'):
                    try:
                        parts = inPuTMsG.strip().split()
                        if len(parts) >= 2 and parts[1].isdigit():
                            anim_id = int(parts[1])
                            pkt = await animation_packet(anim_id, key, iv)
                            if pkt and whisper_writer:
                                whisper_writer.write(pkt)
                                await whisper_writer.drain()
                                await safe_send_message(
                                    XX, f"[B][C][{COL_GREEN}]Animation {anim_id} applied",
                                    uid, chat_id, key, iv
                                )
                    except Exception as e:
                        print(f"/animation error: {e}")

                # ────────── /b <1-13> ──────────
                elif inPuTMsG.strip().startswith('/b '):
                    try:
                        parts = inPuTMsG.strip().split()
                        if len(parts) >= 2 and parts[1].isdigit():
                            bundle_id = int(parts[1])
                            pkt = await Look_Changer(bundle_id, key, iv, 1, region)
                            if pkt and whisper_writer:
                                whisper_writer.write(pkt)
                                await whisper_writer.drain()
                                await safe_send_message(
                                    XX, f"[B][C][{COL_GREEN}]Bundle {bundle_id} applied",
                                    uid, chat_id, key, iv
                                )
                    except Exception as e:
                        print(f"/b error: {e}")

                # ────────── Number emotes ──────────
                elif inPuTMsG.strip().isdigit() and len(inPuTMsG.strip()) <= 3:
                    try:
                        emote_key = inPuTMsG.strip()
                        if emote_key in NUMBER_EMOTES:
                            emote_id = NUMBER_EMOTES[emote_key]
                            H = await Emote_k(int(uid), int(emote_id), key, iv, region)
                            await SEndPacKeT(whisper_writer, online_writer, 'OnLine', H)
                    except Exception as e:
                        print(f"Number emote error: {e}")

            if chat_ka_task:
                chat_ka_task.cancel()
            writer.close()
            await writer.wait_closed()
            whisper_writer = None
        except Exception as e:
            print(f"Chat error: {ip}:{port} - {e}")
            if chat_ka_task:
                chat_ka_task.cancel()
            whisper_writer = None
        await asyncio.sleep(reconnect_delay)


# ═══════════════════════════════════════════════════════════════════════════
#  AI + FUN COMMAND HELPERS
# ═══════════════════════════════════════════════════════════════════════════
async def ai_chat(query):
    """Simple AI chat handler — replace with your AI endpoint."""
    try:
        responses = [
            f"I'm {BRAND} bot, ask me anything!",
            "Nice question! Let me think...",
            "Here's my answer: keep enjoying!",
            "I'm powered by AI — try again!",
        ]
        return random.choice(responses)
    except Exception as e:
        return f"AI error: {str(e)}"


async def chat_command_reply(cmd, target):
    templates = {
        "/love": [
            f"[B][C][{COL_MAG}]I love you {target}! 💖",
            f"[B][C][{COL_MAG}]You are my heart {target}! 💕",
        ],
        "/praisa": [
            f"[B][C][{COL_GREEN}]You're amazing {target}! ⭐",
            f"[B][C][{COL_GREEN}]Keep it up {target}! 💪",
        ],
        "/gali": [
            f"[B][C][{COL_RED}]Hey {target}, stop joking! 😂",
            f"[B][C][{COL_RED}]Nice try {target}! 😎",
        ],
        "/rt": [
            f"[B][C][{COL_ORANGE}]Roast incoming for {target}! 🔥",
            f"[B][C][{COL_ORANGE}]Time to roast {target}! 😂",
        ],
        "/later": [
            f"[B][C][{COL_MAG}]Dear {target}, you're special! 💌",
        ],
        "/sadlater": [
            f"[B][C][{COL_PURPLE}]Dear {target}, stay strong! 💔",
        ],
    }
    return random.choice(templates.get(cmd, [f"Command {cmd} for {target}"]))


async def fun_command_reply(cmd, target):
    templates = {
        "/joke": [
            f"[B][C][{COL_CYAN}]Why did the chicken cross the road? To play Free Fire!",
            f"[B][C][{COL_CYAN}]What do you call a fake noodle? An impasta!",
        ],
        "/dare": [
            f"[B][C][{COL_ORANGE}]Dare: Send a sticker to 3 friends!",
            f"[B][C][{COL_ORANGE}]Dare: Post a selfie in chat!",
        ],
        "/truth": [
            f"[B][C][{COL_PURPLE}]Truth: What's your biggest fear?",
            f"[B][C][{COL_PURPLE}]Truth: Who is your best friend?",
        ],
        "/wyr": [
            f"[B][C][{COL_GOLD}]Would you rather: Fly or be invisible?",
        ],
        "/quiz": [
            f"[B][C][{COL_CYAN}]Quiz: What's 2+2?",
        ],
        "/roll": [
            f"[B][C][{COL_GREEN}]You rolled: {random.randint(1, 6)}",
        ],
        "/zodiac": [
            f"[B][C][{COL_GOLD}]Your zodiac: {random.choice(['Aries','Taurus','Gemini','Cancer','Leo','Virgo','Libra','Scorpio','Sagittarius','Capricorn','Aquarius','Pisces'])}",
        ],
        "/weather": [
            f"[B][C][{COL_BLUE}]Weather: {random.choice(['Sunny','Cloudy','Rainy','Windy'])}",
        ],
        "/luck": [
            f"[B][C][{COL_GOLD}]Luck for {target}: {random.randint(1, 100)}%",
        ],
    }
    return random.choice(templates.get(cmd, [f"Command {cmd} executed"]))


# ═══════════════════════════════════════════════════════════════════════════
#  END OF bot_core.py
#  © 2026 STORMY FX — All rights reserved
# ═══════════════════════════════════════════════════════════════════════════
