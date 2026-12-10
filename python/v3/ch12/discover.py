"""Find plugin modules in a package and let each register its rules."""

import importlib
import pkgutil


def load_plugins(package, rule):
    pkg = importlib.import_module(package)
    loaded = []
    for info in sorted(
        pkgutil.iter_modules(pkg.__path__), key=lambda i: i.name
    ):
        module = importlib.import_module(f"{package}.{info.name}")
        if hasattr(module, "register"):
            module.register(rule)
            loaded.append(info.name)
    return loaded
