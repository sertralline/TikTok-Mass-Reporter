import os
import sys
from datetime import datetime

class Theme:
    PURPLE = '\033[38;5;141m'
    CYAN   = '\033[38;5;81m'
    PINK   = '\033[38;5;198m'
    GOLD   = '\033[38;5;214m'
    GRAY   = '\033[38;5;240m'
    WHITE  = '\033[38;5;255m'
    BRIGHT_GREEN = '\033[38;5;82m' 
    RESET  = '\033[0m'

    SUCCESS = f'{BRIGHT_GREEN}[✓]{RESET}'
    ERROR   = f'{PINK}[✕]{RESET}'
    INFO    = f'{PURPLE}[ℹ]{RESET}'
    SEND    = f'{GOLD}[➤]{RESET}'

def set_title(title):
    if os.name == 'nt':
        try:
            import ctypes
            ctypes.windll.kernel32.SetConsoleTitleW(title)
        except: pass
    else:
        sys.stdout.write(f"\x1b]2;{title}\x07")
        sys.stdout.flush()

def log(status, message):
    timestamp = f"{Theme.GRAY}{datetime.now().strftime('%H:%M:%S')}{Theme.RESET}"
    color = Theme.BRIGHT_GREEN if "[✓]" in status else Theme.WHITE
    print(f" {timestamp} {status} {color}{message}{Theme.RESET}")