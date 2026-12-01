"""Shared standard-library helpers for the lightweight font Skill."""
from pathlib import Path
import json
import os
import re
import struct
import sys

ROOT = Path(__file__).resolve().parents[1]


def catalog():
    return json.loads((ROOT / 'references/fonts.json').read_text(encoding='utf-8'))


def find_font(identifier, weight=None):
    data = catalog()
    for family in data['fonts']:
        variants = family.get('variants', [])
        explicit = next((v for v in variants if v['id'] == identifier), None)
        if family['id'] != identifier and explicit is None:
            continue
        if not variants:
            return data, family
        if weight is not None:
            matches = [v for v in variants if str(v['weight']) == str(weight) or v['style'].casefold() == str(weight).casefold()]
            if not matches:
                for variant in variants:
                    axis=next((a for a in variant.get('variable_axes',[]) if a['tag']=='wght'),None)
                    if axis and str(weight).replace('.','',1).isdigit() and axis['min']<=float(weight)<=axis['max']:
                        matches.append({**variant,'weight':float(weight)})
            if len(matches) != 1:
                raise ValueError('本系列没有该字重：' + str(weight))
            chosen = matches[0]
            if family['id'] != identifier and explicit['id'] != chosen['id']:
                raise ValueError('单文件 ID 与指定字重不一致。')
        else:
            chosen = explicit if family['id'] != identifier else next((v for v in variants if v['id'] == family['default_variant']), variants[0])
        return data, {**family, **chosen, 'family_id': family['id'], 'name': family['name']}
    raise ValueError('未收录字体 ID：' + identifier + '。先运行 list_fonts.py 查询。')


def cache_dir():
    override = os.environ.get('FONT_CACHE')
    if override:
        return Path(override).expanduser().resolve()
    if sys.platform == 'win32':
        return Path(os.environ.get('LOCALAPPDATA', Path.home() / 'AppData/Local')) / 'free-font-skill/fonts'
    if sys.platform == 'darwin':
        return Path.home() / 'Library/Caches/free-font-skill/fonts'
    return Path(os.environ.get('XDG_CACHE_HOME', Path.home() / '.cache')) / 'free-font-skill/fonts'


def safe_filename(name):
    if not name or Path(name).name != name or '/' in name or '\\' in name or name in ('.', '..'):
        raise ValueError('索引中的文件名无效。')
    return name


def validate_font(path, font):
    expected = font.get('font_bytes')
    size = path.stat().st_size
    if expected and size != expected:
        raise ValueError('字体大小与登记版本不同：预期 ' + str(expected) + '，实际 ' + str(size))
    with path.open('rb') as stream:
        header = stream.read(12)
        if len(header) != 12 or header[:4] not in (b'\x00\x01\x00\x00', b'OTTO', b'true'):
            raise ValueError('文件不是受支持的 TTF／OTF，可能下载到了网页。')
        count = struct.unpack('>H', header[4:6])[0]
        if count < 1 or count > 256:
            raise ValueError('字体表目录无效。')
        tables = {}
        for _ in range(count):
            entry = stream.read(16)
            if len(entry) != 16:
                raise ValueError('字体表目录不完整。')
            tag, _, offset, length = struct.unpack('>4sIII', entry)
            if offset + length > size:
                raise ValueError('字体表超出文件范围。')
            tables[tag] = (offset, length)
        if b'name' not in tables:
            raise ValueError('字体缺少名称表。')
        offset, length = tables[b'name']
        stream.seek(offset)
        data = stream.read(length)
        if len(data) < 6:
            raise ValueError('字体名称表不完整。')
        _, number, strings = struct.unpack('>HHH', data[:6])
        actual_ps = set()
        actual_family = set()
        for index in range(number):
            record = data[6 + 12 * index:18 + 12 * index]
            if len(record) != 12:
                raise ValueError('字体名称记录不完整。')
            platform, _, _, name_id, byte_count, start = struct.unpack('>HHHHHH', record)
            if name_id in (1, 6):
                raw = data[strings + start:strings + start + byte_count]
                value = raw.decode('utf-16-be' if platform in (0, 3) else 'mac_roman', errors='replace').strip()
                (actual_ps if name_id == 6 else actual_family).add(value)
        expected_ps = set(font.get('postscript') or [])
        if expected_ps and not expected_ps.issubset(actual_ps):
            raise ValueError('字体内部名称与登记条目不同。')
        if not expected_ps and font.get('family') and not set(font['family'].split('、')).intersection(actual_family):
            raise ValueError('字体族名称与登记条目不同。')
        if b'OS/2' in tables and font.get('weight') is not None:
            stream.seek(tables[b'OS/2'][0] + 4)
            weight = struct.unpack('>H', stream.read(2))[0]
            if weight != font.get('metadata_weight',font['weight']):
                raise ValueError('字体字重与登记条目不同。')
    return path


def selection(font):
    return {key: font.get(key) for key in ('id', 'name', 'filename', 'family', 'version', 'weight', 'document', 'homepage')}
