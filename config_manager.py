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
