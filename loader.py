"""Quick loader for cached provider configs."""
from provider_cache import ProviderCache

_default = None


def default_cache():
    global _default
    if _default is None:
        _default = ProviderCache()
    return _default


def load(provider):
    return default_cache().get(provider)
