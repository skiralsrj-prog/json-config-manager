#!/usr/bin/env python3
import argparse
import json
import sys

from config_manager import ConfigManager


def main():
    parser = argparse.ArgumentParser(description='Config manager CLI')
    parser.add_argument('config', help='Path to config file')
    sub = parser.add_subparsers(dest='cmd')

    get_p = sub.add_parser('get')
    get_p.add_argument('key')

    set_p = sub.add_parser('set')
    set_p.add_argument('key')
    set_p.add_argument('value')

    merge_p = sub.add_parser('merge')
    merge_p.add_argument('other')

    diff_p = sub.add_parser('diff')
    diff_p.add_argument('other')

    args = parser.parse_args()
    cfg = ConfigManager(args.config)

    if args.cmd == 'get':
        val = cfg.get(args.key)
        print(json.dumps(val, indent=2) if isinstance(val, dict) else val)
    elif args.cmd == 'set':
        try:
            val = json.loads(args.value)
        except json.JSONDecodeError:
            val = args.value
        cfg.set(args.key, val)
        print(f'Set {args.key} = {val}')
    elif args.cmd == 'merge':
        cfg.merge(args.other)
        print('Merged successfully')
    elif args.cmd == 'diff':
        diffs = cfg.diff(args.other)
        for d in diffs:
            print(d)


if __name__ == '__main__':
    main()
