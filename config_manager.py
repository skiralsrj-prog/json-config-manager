#!/usr/bin/env python3
import json
import os
import copy


class ConfigManager:
    def __init__(self, path):
        self.path = path
        self.data = {}
        if os.path.exists(path):
            self.load()

    def load(self):
        with open(self.path, 'r') as f:
            self.data = json.load(f)
        return self.data

    def save(self):
        with open(self.path, 'w') as f:
            json.dump(self.data, f, indent=2)

    def get(self, key, default=None):
        keys = key.split('.')
        val = self.data
        for k in keys:
            if isinstance(val, dict) and k in val:
                val = val[k]
            else:
                return default
        return val

    def set(self, key, value):
        keys = key.split('.')
        d = self.data
        for k in keys[:-1]:
            d = d.setdefault(k, {})
        d[keys[-1]] = value
        self.save()

    def merge(self, other_path):
        with open(other_path, 'r') as f:
            other = json.load(f)
        self._deep_merge(self.data, other)
        self.save()

    def diff(self, other_path):
        with open(other_path, 'r') as f:
            other = json.load(f)
        return self._diff_dicts(self.data, other)

    @staticmethod
    def _deep_merge(base, override):
        for k, v in override.items():
            if k in base and isinstance(base[k], dict) and isinstance(v, dict):
                ConfigManager._deep_merge(base[k], v)
            else:
                base[k] = copy.deepcopy(v)

    @staticmethod
    def _diff_dicts(a, b, path=''):
        diffs = []
        all_keys = set(list(a.keys()) + list(b.keys()))
        for k in sorted(all_keys):
            p = f'{path}.{k}' if path else k
            if k not in a:
                diffs.append(f'+ {p}: {b[k]}')
            elif k not in b:
                diffs.append(f'- {p}: {a[k]}')
            elif isinstance(a[k], dict) and isinstance(b[k], dict):
                diffs.extend(ConfigManager._diff_dicts(a[k], b[k], p))
            elif a[k] != b[k]:
                diffs.append(f'~ {p}: {a[k]} -> {b[k]}')
        return diffs
