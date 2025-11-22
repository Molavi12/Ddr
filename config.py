#!/usr/bin/env python3
import os

# تنظیمات ربات
BOT_TOKEN = os.environ.get("BOT_TOKEN", "8326549637:AAFnEe8wtFwxDWwglD8Vy1Il-n_kgG81b-g")

# کانال مورد نظر برای عضویت
CHANNEL_USERNAME = "@down_11_f"
CHANNEL_LINK = "https://t.me/down_11_f"

# دایرکتوری دانلود
DOWNLOAD_DIR = "downloads"

# تنظیمات timeout
UPLOAD_TIMEOUT = 300  # 5 دقیقه برای آپلود فایل‌های بزرگ

# حداکثر حجم فایل (50MB)
MAX_FILE_SIZE = 50

# تنظیمات yt-dlp
YT_DLP_OPTIONS = {
    'socket_timeout': 60,
    'retries': 10,
    'fragment_retries': 10,
    'skip_unavailable_fragments': True,
    'keep_fragments': False,
    'noprogress': False,
    'extractor_args': {
        'youtube': {
            'player_client': ['android', 'web'],
            'player_skip': ['configs', 'webpage']
        }
    },
    'http_headers': {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
        'Accept-Language': 'en-us,en;q=0.5',
        'Accept-Encoding': 'gzip,deflate',
        'Accept-Charset': 'ISO-8859-1,utf-8;q=0.7,*;q=0.7',
        'Connection': 'keep-alive',
    },
}
