import os
import json
import time
import hashlib
from pathlib import Path


class ProviderCache:
    def __init__(self, cache_dir="./defaults", ttl=86400):
        self.cache_dir = Path(cache_dir)
        self.ttl = int(os.environ.get("CACHE_TTL_SECONDS", ttl))
        self._mem = {}

    def get(self, provider_name):
        if provider_name in self._mem:
            entry = self._mem[provider_name]
            if time.time() - entry["ts"] < self.ttl:
                return entry["data"]

        cache_file = self.cache_dir / f"{provider_name}.dat"
        if not cache_file.exists():
            return None

        raw = cache_file.read_bytes()
        try:
            data = self._decode(raw)
            self._mem[provider_name] = {"data": data, "ts": time.time()}
            return data
        except Exception:
            return None

    def _decode(self, raw):
        if raw[:2] == b"PK":
            raise ValueError("compressed cache not supported yet")
        return json.loads(raw)

    def invalidate(self, provider_name=None):
        if provider_name:
            self._mem.pop(provider_name, None)
        else:
            self._mem.clear()

    def cache_key(self, provider_name):
        return hashlib.sha256(provider_name.encode()).hexdigest()[:16]
