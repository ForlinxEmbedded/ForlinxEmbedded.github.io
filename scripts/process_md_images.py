import hashlib
import os
import re
import subprocess
import sys
import time
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import urlparse

import requests

ROOT_DIR = Path('.')
TEMP_UPLOAD_DIR = Path('_temp_upload')
SERVER_BASE_URL = "https://assets.forlinx.net/docs_assets/images"
IMG_REGEX = re.compile(r'!\[.*?\]\(\s*<?(?P<url>[^)\s]+(?:\s[^)]*)?)>?\s*\)')
MIME_EXT = {
    'image/png': '.png', 'image/jpeg': '.jpg', 'image/gif': '.gif',
    'image/bmp': '.bmp', 'image/x-ms-bmp': '.bmp', 'image/webp': '.webp',
    'image/avif': '.avif', 'image/svg+xml': '.svg',
}


def image_extension(data, mime='', suffix=''):
    """Trust the bytes over the server and filename, especially for legacy .png URLs."""
    suffix = suffix.lower()
    if data.startswith(b'\x89PNG\r\n\x1a\n'):
        return '.png'
    if data.startswith(b'\xff\xd8\xff'):
        return '.jpeg' if suffix == '.jpeg' else '.jpg'
    if data.startswith((b'GIF87a', b'GIF89a')):
        return '.gif'
    if data.startswith(b'BM') and len(data) >= 26:
        return '.bmp'
    if data.startswith(b'RIFF') and data[8:12] == b'WEBP':
        return '.webp'
    if data[4:8] == b'ftyp':
        end = min(int.from_bytes(data[:4], 'big'), len(data))
        if any(data[i:i+4] in (b'avif', b'avis') for i in range(8, end, 4) if i != 12):
            return '.avif'
    if data.lstrip(b'\xef\xbb\xbf \r\n\t').startswith(b'<'):
        try:
            root = ET.fromstring(data)
        except (ET.ParseError, ValueError, LookupError) as exc:
            raise ValueError('Invalid XML or HTML response') from exc
        if root.tag not in ('svg', '{http://www.w3.org/2000/svg}svg'):
            raise ValueError('Expected SVG, got a different document')
        for node in root.iter():
            if node.tag.split('}')[-1].lower() in ('script', 'foreignobject'):
                raise ValueError('Active SVG content')
            for key, value in node.attrib.items():
                if key.split('}')[-1].lower().startswith('on') or 'javascript:' in value.lower():
                    raise ValueError('Active SVG attribute')
        return '.svg'

    mime = mime.partition(';')[0].strip().lower()
    if not data or mime.startswith('text/') or b'\0' not in data[:512]:
        raise ValueError('Empty or non-image response')
    ext = MIME_EXT.get(mime, suffix)
    if ext not in ('.png', '.jpg', '.jpeg', '.bmp', '.webp', '.gif', '.avif'):
        raise ValueError('Unknown image format')
    return ext


def download_image(url):
    for attempt in range(3):
        try:
            response = requests.get(url, timeout=30, headers={'User-Agent': 'Mozilla/5.0'})
            response.raise_for_status()
            return response.content, response.headers.get('Content-Type', '')
        except requests.RequestException:
            if attempt == 2:
                raise
            time.sleep(5)


def stage_image(url, md_path, target_dir, expected_name=None):
    if url.startswith(('http://', 'https://')):
        data, mime = download_image(url)
        name = Path(urlparse(url).path)
    else:
        name = md_path.parent / url
        if not name.is_file():
            raise FileNotFoundError(name)
        data, mime = name.read_bytes(), ''
    ext = image_extension(data, mime, name.suffix)
    stem = re.sub(r'[^\w]', '_', name.stem)[-64:] or 'image'
    if expected_name:
        if name.with_suffix(ext).name != expected_name:
            raise ValueError(f'Content does not match {expected_name}')
        stem = name.stem
    target = target_dir / (stem + ext)
    if target.exists() and target.read_bytes() != data:
        if expected_name:
            raise ValueError(f'Conflicting repair target: {target}')
        digest = hashlib.sha256(data).hexdigest()[:12]
        target = target_dir / f'{stem}_{digest}{ext}'
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(data)
    return target.name


def process_md_file(md_path: Path, previous=''):
    content = md_path.read_bytes().decode('utf-8')
    relative = md_path.with_suffix('')
    target_dir = TEMP_UPLOAD_DIR / relative
    prefix = f'{SERVER_BASE_URL}/{relative.as_posix()}/'
    previous_urls = {m['url'].strip() for m in IMG_REGEX.finditer(previous)}
    staged = {}

    def repl(match):
        url = match['url'].strip()
        if url.startswith(SERVER_BASE_URL + '/'):
            # A suffix-only correction needs a new upload before Pages publishes it.
            if previous_urls and url.startswith(prefix) and url not in previous_urls:
                name = url[len(prefix):]
                old = prefix + Path(name).stem + '.png'
                if (re.fullmatch(r'[\w.-]+\.(?:svg|bmp|webp|gif|jpe?g|avif)', name)
                        and old in previous_urls and url not in staged):
                    stage_image(old, md_path, target_dir, expected_name=name)
                    staged[url] = url
            return match.group(0)

        if url not in staged:
            try:
                staged[url] = prefix + stage_image(url, md_path, target_dir)
            except (OSError, ValueError, requests.RequestException) as exc:
                print(f'Image not imported: {url} ({exc})')
                return match.group(0)
        start = match.start('url') - match.start()
        return match[0][:start] + staged[url] + match[0][start + len(match['url']):]

    updated = IMG_REGEX.sub(repl, content)
    if updated != content:
        md_path.write_bytes(updated.encode('utf-8'))


def main():
    paths = [Path(arg) for arg in sys.argv[1:]] or ROOT_DIR.rglob('*.md')
    before = os.environ.get('IMAGE_BASE_SHA')
    for path in paths:
        if not path.is_file() or path.suffix != '.md':
            continue
        previous = ''
        if before and before.strip('0'):
            # New manuals have no prior version.
            spec = f'{before}:{path.as_posix()}'
            if subprocess.run(['git', 'cat-file', '-e', spec], stderr=subprocess.DEVNULL).returncode == 0:
                previous = subprocess.check_output(['git', 'show', spec]).decode('utf-8')
        process_md_file(path, previous)


if __name__ == '__main__':
    main()
