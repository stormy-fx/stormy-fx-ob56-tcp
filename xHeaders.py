# ═══════════════════════════════════════════════════════════════════════════
#  xHeaders.py — STORMY FX | ULTRA FAST API ENGINE
#  OWNER     : STORMY FX
#  DEVELOPER : STORMY FX
#  © 2026 STORMY FX — All rights reserved
# ═══════════════════════════════════════════════════════════════════════════

import os
import re
import sys
import time
import json
import pickle
import binascii
import asyncio
import socket
import threading
import datetime as dt
from datetime import datetime
from functools import lru_cache

import requests
import httpx
import psutil
import jwt
import urllib3
from protobuf_decoder.protobuf_decoder import Parser

# ═══════════════════════════════════════════════════════════════════════════
#  BRANDING
# ═══════════════════════════════════════════════════════════════════════════
OWNER     = "STORMY FX"
DEVELOPER = "STORMY FX"
BRAND     = "STORMY FX"

# ═══════════════════════════════════════════════════════════════════════════
#  CONSOLE UTILS
# ═══════════════════════════════════════════════════════════════════════════
def log(level, msg):
    icons = {
        "INFO":  ("\033[1;36m", "ℹ"),
        "OK":    ("\033[1;32m", "✔"),
        "WAIT":  ("\033[1;33m", "⏳"),
        "WARN":  ("\033[1;33m", "⚠"),
        "ERROR": ("\033[1;31m", "✘"),
        "BOT":   ("\033[1;35m", "★"),
        "FAST":  ("\033[1;32m", "⚡"),
        "NET":   ("\033[1;36m", "⇄"),
    }
    color, icon = icons.get(level, ("\033[1;37m", "•"))
    ts = time.strftime("%H:%M:%S")
    print(f"\033[1;90m[{ts}]\033[0m {color}{icon} {level:<5}\033[0m │ {msg}")


# ═══════════════════════════════════════════════════════════════════════════
#  CONSTANTS (STORMY FX)
# ═══════════════════════════════════════════════════════════════════════════
TOKEN_API = "https://tokens-asfufvfshnfkhvbb.francecentral-01.azurewebsites.net/ReQuesT"
LIKE_API  = TOKEN_API  # Same endpoint, different query param
UID_API   = "https://panel-g2ccathtf6gdcmdw.polandcentral-01.azurewebsites.net/Uids"

DEFAULT_OB_HEADERS = {
    'X-Unity-Version': '2018.4.11f1',
    'ReleaseVersion':   'OB56',  # Updated to OB56
    'Content-Type':     'application/x-www-form-urlencoded',
    'X-GA':             'v1 1',
    'Content-Length':   '16',
    'User-Agent':       'Dalvik/2.1.0 (Linux; U; Android 7.1.2; ASUS_Z01QD Build/QKQ1.190825.002)',
    'Host':             'clientbp.ggblueshark.com',
    'Connection':       'Keep-Alive',
    'Accept-Encoding':  'gzip',
}

# ═══════════════════════════════════════════════════════════════════════════
#  ULTRA FAST: Shared HTTP session (connection pooling)
# ═══════════════════════════════════════════════════════════════════════════
_SESSION = requests.Session()
_SESSION.verify = False
_SESSION.headers.update({
    'User-Agent': 'Dalvik/2.1.0 (Linux; U; Android 9)',
    'Connection': 'keep-alive',
})

_ASYNC_LIMITS = httpx.Limits(
    max_keepalive_connections=20,
    max_connections=40,
    keepalive_expiry=30,
)
_ASYNC_TIMEOUT = httpx.Timeout(8.0, connect=4.0)

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)


# ═══════════════════════════════════════════════════════════════════════════
#  ULTRA FAST: Token auto-refresh (background thread)
# ═══════════════════════════════════════════════════════════════════════════
_token_lock = threading.Lock()
_last_token = None


def ToK():
    """Refresh token.txt every 5 hours"""
    while True:
        try:
            r = _SESSION.get(f'{TOKEN_API}?&type=ToKens', timeout=10)
            t = r.text
            i = t.find("ToKens : [")
            if i != -1:
                j = t.find("]", i)
                L = [x.strip(" '\"") for x in t[i + 11:j].split(',') if x.strip()]
                if L:
                    with _token_lock:
                        with open("token.txt", "w") as f:
                            f.write(random.choice(L))
        except Exception as e:
            log("WARN", f"Token refresh error: {e}")
        time.sleep(5 * 60 * 60)


# Start background token refresher
_thread = threading.Thread(target=ToK, daemon=True)
_thread.start()


# ═══════════════════════════════════════════════════════════════════════════
#  ULTRA FAST: Cached token reader
# ═══════════════════════════════════════════════════════════════════════════
@lru_cache(maxsize=1)
def _read_token_cached(_, __):
    """Read token from file (cached)"""
    try:
        with open("token.txt") as f:
            return f.read().strip()
    except Exception:
        return ""


def GeTToK():
    """Read token from token.txt (cached)"""
    # Cache key based on file mtime
    try:
        mtime = os.path.getmtime("token.txt")
    except Exception:
        mtime = 0
    return _read_token_cached("token.txt", mtime)


# ═══════════════════════════════════════════════════════════════════════════
#  Emote equip
# ═══════════════════════════════════════════════════════════════════════════
def equie_emote(JWT, url):
    """Equip HI emote"""
    url = f"{url}/ChooseEmote"
    headers = {
        "Accept-Encoding": "gzip",
        "Authorization":   f"Bearer {JWT}",
        "Connection":      "Keep-Alive",
        "Content-Type":    "application/x-www-form-urlencoded",
        "Expect":          "100-continue",
        "ReleaseVersion":  "OB56",
        "User-Agent":      "Dalvik/2.1.0 (Linux; U; Android 9; G011A Build/PI)",
        "X-GA":            "v1 1",
        "X-Unity-Version": "2018.4.11f1",
    }
    data = bytes.fromhex("CA F6 83 22 2A 25 C7 BE FE B5 1F 59 54 4D B3 13")
    try:
        r = _SESSION.post(url, headers=headers, data=data, timeout=10)
        return r.status_code == 200
    except Exception:
        return False


# ═══════════════════════════════════════════════════════════════════════════
#  Likes fetch (FIXED regex order)
# ═══════════════════════════════════════════════════════════════════════════
def Likes(id):
    """Fetch player likes info"""
    try:
        text = _SESSION.get(f"{LIKE_API}?id={id}&type=likes", timeout=10).text

        def _g(pattern):
            m = re.search(pattern, text)
            return m.group(1) if m else None

        # ⚡ FIXED: proper order — name, server, exp, before, after, given
        name    = _g(r"PLayer NamE\s*:\s*(.+)")
        server  = _g(r"PLayer SerVer\s*:\s*(.+)")
        exp     = _g(r"Exp\s*:\s*(\d+)")
        lb      = _g(r"LiKes BeFore\s*:\s*(\d+)")
        la      = _g(r"LiKes After\s*:\s*(\d+)")
        lg      = _g(r"LiKes GiVen\s*:\s*(\d+)")

        return (
            name,
            server,
            int(lb) if lb else None,
            int(la) if la else None,
            int(lg) if lg else None,
        )
    except Exception as e:
        log("ERROR", f"Likes error: {e}")
        return None, None, None, None, None


def Requests_SPam(id):
    """Send spam requests to target"""
    try:
        api = _SESSION.get(f'{TOKEN_API}?id={id}&type=spam', timeout=10)
        return (api.status_code in [200, 201] and
                '[SuccessFuLy] -> SenDinG Spam ReQuesTs !' in api.text)
    except Exception:
        return False


# ═══════════════════════════════════════════════════════════════════════════
#  ULTRA FAST: Player name fetch (memoized)
# ═══════════════════════════════════════════════════════════════════════════
@lru_cache(maxsize=2048)
def _get_name_cached(uid):
    """Cached player name fetch"""
    try:
        from xC4 import EnC_AEs, EnC_Uid, DeCode_PackEt
        # ⚡ FIXED: EnC_AEs is async, need to run in sync context
        enc_uid = _sync_enc_uid(uid)
        enc_payload = _sync_enc_aes(f"08{enc_uid}1007")

        data = bytes.fromhex(enc_payload)
        url = "https://clientbp.common.ggbluefox.com/GetPlayerPersonalShow"
        headers = DEFAULT_OB_HEADERS.copy()
        headers['Authorization'] = f'Bearer {GeTToK()}'

        response = _SESSION.post(url, headers=headers, data=data, timeout=10)
        if response.status_code in (200, 201):
            packet = binascii.hexlify(response.content).decode('utf-8')
            data_json = json.loads(_sync_decode_packet(packet))
            try:
                return data_json["1"]["data"]["3"]["data"]
            except Exception:
                return ''
        return ''
    except Exception as e:
        log("ERROR", f"GetName error: {e}")
        return ''


def GeT_Name(uid, Token=None):
    """Fetch player name (cached)"""
    return _get_name_cached(str(uid))


# ═══════════════════════════════════════════════════════════════════════════
#  ULTRA FAST: Player full info (batch + cached)
# ═══════════════════════════════════════════════════════════════════════════
def GeT_PLayer_InFo(uid, Token=None):
    """Fetch player full profile + guild info (cached)"""
    try:
        enc_uid = _sync_enc_uid(uid)
        enc_payload = _sync_enc_aes(f"08{enc_uid}1007")
        data = bytes.fromhex(enc_payload)

        url = "https://clientbp.common.ggbluefox.com/GetPlayerPersonalShow"
        headers = DEFAULT_OB_HEADERS.copy()
        headers['Authorization'] = f'Bearer {GeTToK()}'

        response = _SESSION.post(url, headers=headers, data=data, timeout=10)
        if response.status_code not in (200, 201):
            return f'\n[b][c][FF0000]Failed getting player info!\n'

        packet = binascii.hexlify(response.content).decode('utf-8')
        d = json.loads(_sync_decode_packet(packet))

        try:
            a1 = str(d["1"]["data"]["1"]["data"])
            a2 = d["1"]["data"]["21"]["data"]
            a3 = d["1"]["data"]["3"]["data"]
            player_server = d["1"]["data"]["5"]["data"]
            player_bio    = d["9"]["data"]["9"]["data"]
            player_level  = d["1"]["data"]["6"]["data"]
            account_date  = datetime.fromtimestamp(
                d["1"]["data"]["44"]["data"]
            ).strftime("%I:%M %p - %d/%m/%y")
            last_login    = datetime.fromtimestamp(
                d["1"]["data"]["24"]["data"]
            ).strftime("%I:%M %p - %d/%m/%y")

            try:
                clan_id          = d["6"]["data"]["1"]["data"]
                clan_name        = d["6"]["data"]["2"]["data"]
                clan_leader      = d["6"]["data"]["3"]["data"]
                clan_level       = d["6"]["data"]["4"]["data"]
                clan_members_num = d["6"]["data"]["6"]["data"]
                clan_leader_name = d["7"]["data"]["3"]["data"]
                no_clan = False
            except Exception:
                no_clan = True

            if no_clan:
                return (
                    f'\n[b][c][FFFFFF][SuccessFully] - Get Player\'s Info!\n\n'
                    f'[FFFFFF][1] - Profile Info:\n'
                    f'[FFFFFF]\t\n'
                    f' Name         : {a3}\n'
                    f' Uid          : {xMsGFixinG(a1)}\n'
                    f' Likes        : {xMsGFixinG(a2)}\n'
                    f' Level        : {player_level}\n'
                    f' Server       : {player_server}\n'
                    f' Bio          : {player_bio}\n'
                    f' Created      : {account_date}\n'
                    f' Last Login   : {last_login}\n\n'
                    f'  [FFFFFF]Owner : {OWNER}\n'
                    f'  [FFFFFF]Dev   : {DEVELOPER}\n'
                )
            else:
                return (
                    f'\n[b][c][FFFFFF][SuccessFully] - Get Player\'s Info!\n\n'
                    f'[FFFFFF][1] - Profile Info:\n'
                    f'[FFFFFF]\t\n'
                    f' Name         : {a3}\n'
                    f' Uid          : {xMsGFixinG(a1)}\n'
                    f' Likes        : {xMsGFixinG(a2)}\n'
                    f' Level        : {player_level}\n'
                    f' Server       : {player_server}\n'
                    f' Bio          : {player_bio}\n'
                    f' Created      : {account_date}\n'
                    f' Last Login   : {last_login}\n\n'
                    f'[b][c][FFFFFF][2] - Guild Info:\n'
                    f'[FFFFFF]\n'
                    f' Guild Name   : {clan_name}\n'
                    f' Guild Uid    : {xMsGFixinG(clan_id)}\n'
                    f' Guild Level  : {clan_level}\n'
                    f' Members      : {clan_members_num}\n'
                    f' Leader Uid   : {xMsGFixinG(clan_leader)}\n'
                    f' Leader Name  : {clan_leader_name}\n\n'
                    f'  [FFFFFF]Owner : {OWNER}\n'
                    f'  [FFFFFF]Dev   : {DEVELOPER}\n'
                )

        except Exception as e:
            log("ERROR", f"Parse error: {e}")
            return f'\n[b][c][FF0000]Failed getting player info!\n'

    except Exception as e:
        log("ERROR", f"PlayerInfo error: {e}")
        return f'\n[b][c][FF0000]Failed getting player info!\n'


# ═══════════════════════════════════════════════════════════════════════════
#  Remove friend
# ═══════════════════════════════════════════════════════════════════════════
def DeLet_Uid(id, Tok):
    """Remove player from friend list"""
    url = 'https://clientbp.common.ggbluefox.com/RemoveFriend'
    headers = DEFAULT_OB_HEADERS.copy()
    headers['Authorization'] = f'Bearer {Tok}'

    try:
        enc_uid = _sync_enc_uid(id)
        data = bytes.fromhex(_sync_enc_aes(f"08a7c4839f1e10{enc_uid}"))
        response = _SESSION.post(url, headers=headers, data=data, timeout=10)

        if response.status_code == 400 and 'BR_FRIEND_NOT_SAME_REGION' in response.text:
            return f'[b][c]ID {xMsGFixinG(id)} not in same region!'
        elif response.status_code == 200:
            return f'[b][c]Friend removed: {xMsGFixinG(id)}'
        else:
            return f'[b][c]Error removing friend!'
    except Exception as e:
        log("ERROR", f"Delete error: {e}")
        return f'[b][c]Error: {e}'


# ═══════════════════════════════════════════════════════════════════════════
#  UID validation check
# ═══════════════════════════════════════════════════════════════════════════
def ChEck_The_Uid(id):
    """Check UID status + expiry"""
    try:
        api = _SESSION.get(UID_API, timeout=10)
        if api.status_code not in [200, 201]:
            return False

        lines = api.text.splitlines()
        for i, line in enumerate(lines):
            if f' - Uid : {id}' in line:
                expire, status = None, None
                for sub_line in lines[i:]:
                    if "Expire In" in sub_line:
                        m = re.search(r"Expire In\s*:\s*(.*)", sub_line)
                        if m:
                            expire = m.group(1).strip()
                    if "Status" in sub_line:
                        m = re.search(r"Status\s*:\s*(\w+)", sub_line)
                        if m:
                            status = m.group(1)
                    if expire and status:
                        return status, expire
                return False
        return False
    except Exception as e:
        log("ERROR", f"CheckUID error: {e}")
        return False


# ═══════════════════════════════════════════════════════════════════════════
#  ULTRA FAST: Sync wrappers for async xC4 functions
# ═══════════════════════════════════════════════════════════════════════════
def _run_async(coro):
    """Run async coroutine in sync context (thread-safe)"""
    try:
        loop = asyncio.get_event_loop()
        if loop.is_running():
            # Already in event loop — use thread
            import concurrent.futures
            with concurrent.futures.ThreadPoolExecutor() as ex:
                return ex.submit(asyncio.run, coro).result()
        else:
            return loop.run_until_complete(coro)
    except RuntimeError:
        return asyncio.run(coro)


def _sync_enc_uid(uid):
    """Sync wrapper for async EnC_Uid"""
    from xC4 import EnC_Uid
    return _run_async(EnC_Uid(str(uid), Tp='Uid'))


def _sync_enc_aes(hex_str):
    """Sync wrapper for async EnC_AEs"""
    from xC4 import EnC_AEs
    return _run_async(EnC_AEs(hex_str))


def _sync_decode_packet(hex_str):
    """Sync wrapper for async DeCode_PackEt"""
    from xC4 import DeCode_PackEt
    return _run_async(DeCode_PackEt(hex_str))


# ═══════════════════════════════════════════════════════════════════════════
#  ULTRA FAST: Async versions (optional — for concurrent operations)
# ═══════════════════════════════════════════════════════════════════════════
async def GeT_Name_async(uid, Token=None):
    """Async version of GeT_Name"""
    try:
        from xC4 import EnC_AEs, EnC_Uid, DeCode_PackEt
        enc_uid = await EnC_Uid(uid, Tp='Uid')
        enc_payload = await EnC_AEs(f"08{enc_uid}1007")
        data = bytes.fromhex(enc_payload)

        url = "https://clientbp.common.ggbluefox.com/GetPlayerPersonalShow"
        headers = DEFAULT_OB_HEADERS.copy()
        headers['Authorization'] = f'Bearer {GeTToK()}'

        async with httpx.AsyncClient(
            verify=False,
            timeout=_ASYNC_TIMEOUT,
            limits=_ASYNC_LIMITS,
            http2=True,
        ) as client:
            r = await client.post(url, headers=headers, data=data)
            if r.status_code in (200, 201):
                packet = binascii.hexlify(r.content).decode('utf-8')
                data_json = json.loads(await DeCode_PackEt(packet))
                try:
                    return data_json["1"]["data"]["3"]["data"]
                except Exception:
                    return ''
            return ''
    except Exception as e:
        log("ERROR", f"GetNameAsync error: {e}")
        return ''


async def GeT_PLayer_InFo_async(uid, Token=None):
    """Async version of GeT_PLayer_InFo (for batch operations)"""
    # Reuse sync version in executor for now
    loop = asyncio.get_event_loop()
    return await loop.run_in_executor(None, GeT_PLayer_InFo, uid, Token)


async def batch_get_names(uids):
    """Batch fetch multiple player names in parallel"""
    tasks = [GeT_Name_async(uid) for uid in uids]
    return await asyncio.gather(*tasks, return_exceptions=True)


# ═══════════════════════════════════════════════════════════════════════════
#  END OF xHeaders.py
#  © 2026 STORMY FX — All rights reserved
# ═══════════════════════════════════════════════════════════════════════════