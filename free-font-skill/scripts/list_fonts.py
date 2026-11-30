"""List fonts without downloading font binaries."""
import argparse
import json
from font_catalog import catalog


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--query', default='')
    parser.add_argument('--style', default='', help='Match a category, mood or use, such as 圆体、温柔、标题。')
    parser.add_argument('--weight', type=int)
    parser.add_argument('--include-pending', action='store_true')
    parser.add_argument('--variants', action='store_true', help='List individual weight files rather than families.')
    parser.add_argument('--json', action='store_true')
    args = parser.parse_args()
    result = []
    for font in catalog()['fonts']:
        if not args.include_pending and font['status'] != 'indexed':
            continue
        searchable = json.dumps(font, ensure_ascii=False).casefold()
        if args.query.casefold() not in searchable or args.style.casefold() not in searchable:
            continue
        matches = [v for v in font.get('variants', []) if args.weight is None or v['weight'] == args.weight]
        if args.weight is not None and not matches:
            continue
        if args.variants:
            result.extend({**font, **v, 'family_id':font['id']} for v in matches)
        else:
            result.append(font)
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        for font in result:
            weights = str(font.get('weight')) if args.variants else ','.join(map(str,font.get('weights',[])))
            print(font['id'] + '\t' + font['name'] + '\t' + (weights or '待核对') + '\t' + font['category'])
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
