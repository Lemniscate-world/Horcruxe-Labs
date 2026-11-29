"""Rend les tests portés depuis russel-agent exécutables dans le labo.

Les tests sont des copies exactes de russel-agent et importent
``memory.spider_cache`` / ``tools.memory_tools``. Dans le labo, le code vit
dans ``../code/spider_cache.py`` et il n'y a pas de package ``memory``.
Ce conftest crée l'alias de module sans modifier les tests, et saute le test
d'intégration russel-agent (``tools.memory_tools``) qui n'a pas de sens ici.
"""

import sys
import types
from pathlib import Path

import pytest

CODE_DIR = Path(__file__).resolve().parent.parent / "code"
if str(CODE_DIR) not in sys.path:
    sys.path.insert(0, str(CODE_DIR))

import spider_cache  # noqa: E402

if "memory" not in sys.modules:
    memory_pkg = types.ModuleType("memory")
    memory_pkg.__path__ = []  # type: ignore[attr-defined]
    sys.modules["memory"] = memory_pkg
sys.modules.setdefault("memory.spider_cache", spider_cache)
setattr(sys.modules["memory"], "spider_cache", spider_cache)


def pytest_collection_modifyitems(config, items):
    """Saute l'intégration russel-agent si ``tools.memory_tools`` est absent."""
    try:
        import tools.memory_tools  # noqa: F401
    except Exception:
        skip = pytest.mark.skip(
            reason="intégration russel-agent : tools.memory_tools absent du labo"
        )
        for item in items:
            if item.name == "test_search_principles_uses_cache":
                item.add_marker(skip)
