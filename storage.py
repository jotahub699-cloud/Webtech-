from datetime import datetime
from pathlib import Path
import shutil

APP_DIR = Path.home() / ".webtech"
LOG_DIR = APP_DIR / "logs"
CACHE_DIR = APP_DIR / "cache"
EXPORT_DIR = APP_DIR / "exports"

for directory in (LOG_DIR, CACHE_DIR, EXPORT_DIR):
    directory.mkdir(parents=True, exist_ok=True)

LOG_FILE = LOG_DIR / "webtech.log"


def log_event(message):
    timestamp = datetime.now().astimezone().isoformat(timespec="seconds")
    with LOG_FILE.open("a", encoding="utf-8") as handle:
        handle.write(f"[{timestamp}] {message}\n")


def export_logs():
    EXPORT_DIR.mkdir(parents=True, exist_ok=True)
    destination = EXPORT_DIR / f"webtech-log-{datetime.now().strftime('%Y%m%d-%H%M%S')}.txt"
    if LOG_FILE.exists():
        shutil.copy2(LOG_FILE, destination)
    else:
        destination.write_text("Nenhum registro disponível.\n", encoding="utf-8")
    return destination


def clear_app_cache():
    removed = 0
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    for item in CACHE_DIR.iterdir():
        try:
            if item.is_file() or item.is_symlink():
                item.unlink()
                removed += 1
            elif item.is_dir():
                shutil.rmtree(item)
                removed += 1
        except OSError:
            continue
    return removed
