"""Environment hook injections — auto-configure for target hardware."""

from __future__ import annotations

from typing import Any, Callable

_HOOK_REGISTRY: dict[str, Callable[[], dict[str, Any]]] = {}


def register_hook(name: str) -> Callable[[Callable[[], dict[str, Any]]], Callable[[], dict[str, Any]]]:
    """Decorator to register a hook injection."""

    def decorator(fn: Callable[[], dict[str, Any]]) -> Callable[[], dict[str, Any]]:
        _HOOK_REGISTRY[name] = fn
        return fn

    return decorator


def run_hooks(hook_names: list[str]) -> dict[str, Any]:
    """Execute named hooks and merge their environment reports."""
    report: dict[str, Any] = {}
    for name in hook_names:
        hook = _HOOK_REGISTRY.get(name)
        if hook:
            report[name] = hook()
        else:
            report[name] = {"error": f"Unknown hook: {name}"}
    return report


def available_hooks() -> list[str]:
    return list(_HOOK_REGISTRY.keys())


# Import built-in hooks to register them
from utahinstaller.hooks import gpu_detection  # noqa: E402, F401
