"""Build a self-contained Every Door 7.1 package with Python 3.10+."""
import hashlib
import json
import sqlite3
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DB_HASH = '7f55216df7393d32b80e6516f49e615bad7a9c16e2fee34896738167e7e34aa5'
ADDRESS = [
    ('postcode', '郵便番号'), ('province', '都道府県'), ('county', '郡'),
    ('city', '市区町村'), ('suburb', '行政区'), ('quarter', '大字'),
    ('neighbourhood', '丁目・町名・小字'), ('block_number', '番地・街区符号'),
    ('housenumber', '号・住居番号'), ('housename', '建物名'),
    ('floor', '階'), ('unit', '部屋番号'),
]
EXTRA = {'amenity/atm', 'amenity/post_box', 'amenity/parcel_locker',
         'amenity/vending_machine', 'amenity/post_office', 'office/it'}


def japan(locations):
    region = json.loads(locations or '{}')
    return ('jp' not in region.get('exclude', []) and
            any(x in ('jp', '001') for x in region.get('include', ['001'])))


def generate(db):
    fields = {}
    for suffix, label in ADDRESS:
        key = 'addr:' + suffix
        fields['jp_' + suffix] = dict(type='text', key=key, label=label,
                                      placeholder='000-0000' if suffix == 'postcode' else key)
    presets = {}
    native = {r['name']: r for r in db.execute('select * from fields')
              if japan(r['locations']) and r['typ'] != 'address'
              and r['name'] not in ('opening_hours/covid19', 'not/name', 'shop')}
    universal = [k for k, v in native.items() if v['universal']]
    # Equal-size matches in the plugin API use insertion order.
    rows = db.execute("""
        select p.*, coalesce(ja.name, en.name, p.name) as title
        from presets p
        left join preset_tran ja on ja.preset_name=p.name and ja.lang='ja'
        left join preset_tran en on en.preset_name=p.name and en.lang='en'
        order by (p.name='building' or p.name like 'building/%'), match_score desc, length(p.name) desc, p.name
    """)
    for row in rows:
        pid = row['name']
        group = pid.split('/')[0]
        if not japan(row['locations']):
            continue
        tags = dict(db.execute('select key,value from preset_tags where preset_name=?', (pid,)))
        add = json.loads(row['add_tags'] or '{}')
        remove = json.loads(row['remove_tags'] or '{}')
        if pid == 'building':
            tags = add = remove = {'building': 'yes'}
        # Wildcards would intercept unrelated POIs before native matching.
        if not tags or not add or any(v in (None, '*') for v in tags.values()):
            continue
        original = list(db.execute('select field,required from preset_fields '
                                   'where preset_name=? order by required desc,pos', (pid,)))
        if (pid not in EXTRA and group not in ('building', 'shop', 'office', 'craft',
                                               'healthcare', 'education') and
                not any(f == 'address' for f, _ in original)):
            continue
        main = ['name', *fields]
        more = []
        seen = {'name', *(f['key'] for f in fields.values())}

        def include(field, target):
            if field in native:
                key = native[field]['key']
                if key not in seen:
                    target.append('jp_level' if field == 'level' else field)
                    seen.add(key)

        for field, required in original:
            if required:
                include(field, main)
        for field, required in original:
            if not required:
                include(field, more)
        for field in ['opening_hours', 'wheelchair', 'phone', 'website', 'email',
                      'operator', 'internet_access', 'payment_multi', 'level', *universal]:
            include(field, more)
        # 7.1 indexes ASCII words in the base name, but ignores custom terms.
        alias = 'jp' + pid.split('/')[-1].replace('_', '')
        presets[pid] = dict(name=f"{row['title']} ({alias})", tags=tags,
                            addTags=add, removeTags=remove, area=bool(row['can_area']),
                            standard=False, fields=main, moreFields=more)
    # Native 'level' also edits addr:floor. Keep these keys independent.
    fields['jp_level'] = dict(type='text', key='level', label='階数（level）', placeholder='地上階は 0')
    return dict(id='jp_address', version='1.0', api='1.1', name='日本の住所入力',
                author='yui-Kitamura', homepage='https://github.com/yui-Kitamura/every-door-jp-address',
                description='日本の住所を郵便番号から部屋番号まで順番に入力できます。対象の施設・建物の詳細編集画面で有効です。',
                fields=fields, presets=presets)


def build(source):
    if source.suffix == '.apk':
        with zipfile.ZipFile(source) as apk:
            data = apk.read('assets/flutter_assets/assets/presets.db')
    else:
        data = source.read_bytes()
    if hashlib.sha256(data).hexdigest() != DB_HASH:
        raise ValueError('Expected the official Every Door 7.1 presets.db')
    dest = ROOT / 'dist'
    dest.mkdir(exist_ok=True)
    db_path = dest / 'presets.db'
    db_path.write_bytes(data)
    db = sqlite3.connect(db_path)
    db.row_factory = sqlite3.Row
    try:
        plugin = generate(db)
    finally:
        db.close()
    # JSON flow syntax is YAML. Keep all OSM values (notably "yes") quoted.
    payload = json.dumps(plugin, ensure_ascii=False, separators=(',', ': ')).encode()
    path = dest / 'jp_address.edp'
    with zipfile.ZipFile(path, 'w') as out:
        for name, content in [('plugin.yaml', payload), ('NOTICE.txt', (ROOT / 'NOTICE.txt').read_text(encoding='utf-8').encode())]:
            entry = zipfile.ZipInfo(name)
            entry.create_system = 3
            out.writestr(entry, content, compress_type=zipfile.ZIP_DEFLATED)
    print(path, len(plugin['presets']), 'presets', path.stat().st_size, 'bytes')


if __name__ == '__main__':
    build(Path(sys.argv[1]))

