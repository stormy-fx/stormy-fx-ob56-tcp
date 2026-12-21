import asyncio
import time
import sys
import os
import random
from cfonts import render
from dotenv import load_dotenv

import core
import bot_core

from bot_core import (
    TcPOnLine, TcPChaT,
    build_ob56_online_auth, create_auth_token_chat,
    bot_uid, ToKen, region
)

# ═══════════════════════════════════════════════════════════════
#  STORMY FX
#  OWNER     : STORMY FX
#  DEVELOPER : STORMY FX
# ═══════════════════════════════════════════════════════════════

OWNER = "STORMY FX"
DEVELOPER = "STORMY FX"
BRAND = "STORMY FX"

RESET = "\033[0m"
CYAN = "\033[1;36m"
GREEN = "\033[1;32m"
PURPLE = "\033[1;35m"
YELLOW = "\033[1;33m"
RED = "\033[1;31m"
WHITE = "\033[1;37m"
GRAY = "\033[1;90m"

# user.env file se UID/PASSWORD/REGION load karo
load_dotenv("user.env")


def get_random_color():
    colors = [
        "FF0000", "00FF00", "0000FF", "FFFF00",
        "FF00FF", "00FFFF", "FF66CC", "FFD700"
    ]
    return random.choice(colors)


# ───────────────────────────── LOGGER ─────────────────────────────

def log(level, message):
    icons = {
        "INFO":  (CYAN,   "ℹ"),
        "OK":    (GREEN,  "✔"),
        "WAIT":  (YELLOW, "⏳"),
        "WARN":  (YELLOW, "⚠"),
        "ERROR": (RED,    "✘"),
        "BOT":   (PURPLE, "★"),
    }
    color, icon = icons.get(level, (WHITE, "•"))
    ts = time.strftime("%H:%M:%S")
    print(f"{GRAY}[{ts}]{RESET} {color}{icon} {level:<5}{RESET} │ {message}")


# ───────────────────────────── UI ─────────────────────────────

def print_banner():
    print(f"{PURPLE}╔{'═' * 66}╗{RESET}")
    print(f"{PURPLE}║{RESET}{' ' * 66}{PURPLE}║{RESET}")
    print(f"{PURPLE}║{RESET}" + render("STORMY", colors=["red", "white"], align="center") + f"{PURPLE}║{RESET}")
    print(f"{PURPLE}║{RESET}" + render("X", colors=["yellow", "white"], align="center") + f"{PURPLE}║{RESET}")
    print(f"{PURPLE}║{RESET}" + render("FX", colors=["cyan", "white"], align="center") + f"{PURPLE}║{RESET}")
    print(f"{PURPLE}║{RESET}{' ' * 66}{PURPLE}║{RESET}")
    print(f"{PURPLE}╠{'═' * 66}╣{RESET}")
    print(f"{PURPLE}║{RESET}" + render("PREMIUM TCP BOT", colors=["green", "white"], align="center") + f"{PURPLE}║{RESET}")
    print(f"{PURPLE}║{RESET}" + render("★ EVO • TEAM • MATCH ★", colors=["cyan", "white"], align="center") + f"{PURPLE}║{RESET}")
    print(f"{PURPLE}╠{'═' * 66}╣{RESET}")
    print(f"{PURPLE}║{RESET}  {CYAN}OWNER     :{RESET} {YELLOW}{OWNER:<52}{RESET}{PURPLE}║{RESET}")
    print(f"{PURPLE}║{RESET}  {CYAN}DEVELOPER :{RESET} {YELLOW}{DEVELOPER:<52}{RESET}{PURPLE}║{RESET}")
    print(f"{PURPLE}╚{'═' * 66}╝{RESET}")


def print_box(title, lines, color=PURPLE):
    width = 60
    print(f"\n{color}┌{'─' * width}┐{RESET}")
    print(f"{color}│{RESET} {title.center(width - 1)}{color}│{RESET}")
    print(f"{color}├{'─' * width}┤{RESET}")
    for line in lines:
        print(f"{color}│{RESET} {line:<{width - 1}}{color}│{RESET}")
    print(f"{color}└{'─' * width}┘{RESET}")


def print_line(title, value, icon="➤"):
    print(
        f"  {icon} {CYAN}{title:<14}{RESET} : "
        f"{YELLOW}{value}{RESET}"
    )


# ───────────────────────────── MAIN ─────────────────────────────

async def MaiiiinE():
    global bot_uid, ToKen, region

    # Pehle hardcoded the, ab user.env se aa rahe hain
    Uid = os.getenv("UID")
    Pw = os.getenv("PASSWORD")
    REGION_PREF = os.getenv("REGION", "IND")

    if not Uid or not Pw:
        log("ERROR", "UID ya PASSWORD user.env file mein nahi mila. Pehle user.env banao.")
        return

    print_banner()
    log("INFO", "Starting login process ...")
    log("INFO", f"Target region: {REGION_PREF}")

    try:
        result = await core.do_login(Uid, Pw, REGION_PREF)
    except Exception as e:
        log("ERROR", f"Login error: {e}")
        return

    if not result:
        log("ERROR", "Login failed.")
        await asyncio.sleep(10)
        return

    bot_core.bot_uid = result["bot_uid"]
    bot_core.ToKen = result["token"]
    bot_core.region = result["region"]

    key = result["key"]
    iv = result["iv"]
    timestamp = result["timestamp"]
    online_ip = result["online_ip"]
    online_port = result["online_port"]
    chat_ip = result["chat_ip"]
    chat_port = result["chat_port"]
    acc_name = result["account_name"]
    clan_id = result.get("clan_id")
    clan_data = result.get("clan_data")

    os.system("clear")

    # ─── BRANDED HEADER ───
    print(f"{PURPLE}╔{'═' * 58}╗{RESET}")
    print(CYAN + r"""
    ███████╗   ██╗  ██╗  █████╗  ███╗   ██╗ ██╗  ██╗  █████╗  ██╗   ██╗ █████╗
    ██╔════╝   ██║ ██╔╝ ██╔══██╗ ████╗  ██║ ██║  ██║ ██╔══██╗ ╚██╗ ██╔╝██╔══██╗
    ███████╗   █████╔╝  ███████║ ██╔██╗ ██║ ███████║ ███████║  ╚████╔╝ ███████║
    ╚════██║   ██╔═██╗  ██╔══██║ ██║╚██╗██║ ██╔══██║ ██╔══██║   ╚██╔╝  ██╔══██║
    ███████║   ██║  ██╗ ██║  ██║ ██║ ╚████║ ██║  ██║ ██║  ██║    ██║   ██║  ██║
    ╚══════╝   ╚═╝  ╚═╝ ╚═╝  ╚═╝ ╚═╝  ╚═══╝ ╚═╝  ╚═╝ ╚═╝  ╚═╝    ╚═╝   ╚═╝  ╚═╝
    """ + RESET)
    print(f"{PURPLE}║{RESET}" + render("FX", colors=["cyan", "white"], align="center") + f"{PURPLE}║{RESET}")
    print(f"{PURPLE}╚{'═' * 58}╝{RESET}")

    print_box("ACCOUNT INFORMATION", [
        f"UID          : {result['bot_uid']}",
        f"NAME         : {acc_name}",
        f"REGION       : {result['region']}",
        f"CLAN ID      : {clan_id or 'None'}",
        f"CHAT SERVER  : {chat_ip}:{chat_port}",
        f"GAME SERVER  : {online_ip}:{online_port}",
    ], GREEN)

    print_box("BOT STATUS", [
        "LOGIN SUCCESSFUL",
        "SERVER F*CKED",
        "TCP CONNECTION INITIALIZING",
    ], PURPLE)

    log("INFO", "Creating authentication tokens ...")

    ChatAutH = create_auth_token_chat(
        int(result["bot_uid"]), result["token"],
        int(timestamp), key, iv
    )
    OnlineAutH, _ = build_ob56_online_auth(
        int(result["bot_uid"]), result["token"],
        int(timestamp), key, iv
    )

    log("OK", "Authentication tokens created.")

    log("WAIT", "Connecting to chat server ...")
    ready_event = asyncio.Event()

    t1 = asyncio.create_task(
        TcPChaT(
            chat_ip, chat_port, ChatAutH, key, iv,
            ready_event, result["region"],
            clan_id=clan_id,
            clan_data=clan_data,
        )
    )

    await ready_event.wait()
    log("OK", "Chat server connection successful.")
    await asyncio.sleep(1)

    log("WAIT", "Connecting to online server ...")

    t2 = asyncio.create_task(
        TcPOnLine(online_ip, online_port, key, iv, OnlineAutH)
    )

    print()
    print("═" * 70)
    print(render("TCP STARTING", colors=["green", "white"], align="center"))
    print("═" * 70)
    print_line("Owner",     OWNER)
    print_line("Developer", DEVELOPER)
    print_line("Region",    result['region'])
    print_line("Bot UID",   result['bot_uid'])
    print_line("Name",      acc_name)
    print_line("Clan",      str(clan_id) if clan_id else "None")
    print_line("Status",    f"{YELLOW}● TCP CONNECTED ✅ — SERVER ACCEPTANCE CONFIRMED{RESET}")
    print("═" * 70)

    await asyncio.gather(t1, t2)


# ───────────────────────────── LOOP ─────────────────────────────

async def StarTinG():
    attempt = 0
    while True:
        attempt += 1
        try:
            log("BOT", f"Starting session #{attempt}")
            await asyncio.wait_for(MaiiiinE(), timeout=7 * 60 * 60)

        except asyncio.TimeoutError:
            log("WARN", "Session ended. Restarting ...")
            await asyncio.sleep(3)

        except KeyboardInterrupt:
            log("WARN", "Bot stopped.")
            sys.exit(0)

        except Exception as e:
            log("ERROR", f"Error: {e}")
            await asyncio.sleep(5)


if __name__ == '__main__':
    try:
        asyncio.run(StarTinG())
    except KeyboardInterrupt:
        print(f"\n{YELLOW}Bot stopped.{RESET}")
