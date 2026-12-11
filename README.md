# llm-provider-cache

Minimal caching layer for LLM provider configs. Reads provider defaults from local
cache files so cold starts skip the discovery round-trip.

## Usage

```python
from provider_cache import ProviderCache

cache = ProviderCache("./defaults")
config = cache.get("openai")
```

## Install

```
pip install -r requirements.txt
```

## Notes

- Cache files are provider-specific binary blobs (not human-readable)
- Defaults ship with the repo; override with `PROVIDER_CACHE_DIR` env var
- TTL is 24h by default, set `CACHE_TTL_SECONDS` to change
