import tempfile, json, os
from provider_cache import ProviderCache


def test_basic_load():
    with tempfile.TemporaryDirectory() as d:
        p = os.path.join(d, "test_provider.dat")
        with open(p, "w") as f:
            json.dump({"endpoint": "https://api.example.com", "version": 2}, f)
        cache = ProviderCache(d)
        cfg = cache.get("test_provider")
        assert cfg["version"] == 2


def test_missing_provider():
    with tempfile.TemporaryDirectory() as d:
        cache = ProviderCache(d)
        assert cache.get("nonexistent") is None


def test_invalidate():
    with tempfile.TemporaryDirectory() as d:
        p = os.path.join(d, "prov.dat")
        with open(p, "w") as f:
            json.dump({"k": 1}, f)
        cache = ProviderCache(d)
        cache.get("prov")
        cache.invalidate("prov")
        assert "prov" not in cache._mem


if __name__ == "__main__":
    test_basic_load()
    test_missing_provider()
    test_invalidate()
    print("ok")
