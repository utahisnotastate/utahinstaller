"""Auto-detect GPU/NPU availability for environment-specific manifests."""

from __future__ import annotations

import os
import platform
import shutil
import subprocess
from typing import Any

from utahinstaller.hooks import register_hook


def _detect_nvidia() -> dict[str, Any]:
    result: dict[str, Any] = {"available": False}
    nvidia_smi = shutil.which("nvidia-smi")
    if not nvidia_smi:
        return result
    try:
        proc = subprocess.run(
            [nvidia_smi, "--query-gpu=name,memory.total", "--format=csv,noheader"],
            capture_output=True,
            text=True,
            timeout=5,
        )
        if proc.returncode == 0:
            gpus = [line.strip() for line in proc.stdout.strip().splitlines() if line.strip()]
            result["available"] = bool(gpus)
            result["devices"] = gpus
    except (subprocess.TimeoutExpired, OSError):
        pass
    return result


def _detect_apple_silicon() -> dict[str, Any]:
    machine = platform.machine().lower()
    return {
        "available": machine in ("arm64", "aarch64") and platform.system() == "Darwin",
        "machine": machine,
        "metal": platform.system() == "Darwin",
    }


def _detect_opencl() -> dict[str, Any]:
    try:
        import ctypes

        if platform.system() == "Windows":
            lib_names = ["OpenCL.dll"]
        elif platform.system() == "Darwin":
            lib_names = ["/System/Library/Frameworks/OpenCL.framework/OpenCL"]
        else:
            lib_names = ["libOpenCL.so.1", "libOpenCL.so"]

        for name in lib_names:
            try:
                ctypes.CDLL(name)
                return {"available": True, "library": name}
            except OSError:
                continue
    except ImportError:
        pass
    return {"available": False}


@register_hook("gpu")
def gpu_hook() -> dict[str, Any]:
    """Detect GPU/NPU capabilities and recommend compute backend."""
    nvidia = _detect_nvidia()
    apple = _detect_apple_silicon()
    opencl = _detect_opencl()

    if nvidia["available"]:
        backend = "cuda"
    elif apple["available"]:
        backend = "metal"
    elif opencl["available"]:
        backend = "opencl"
    else:
        backend = "cpu"

    return {
        "backend": backend,
        "nvidia": nvidia,
        "apple_silicon": apple,
        "opencl": opencl,
        "cuda_visible_devices": os.environ.get("CUDA_VISIBLE_DEVICES"),
    }


@register_hook("platform")
def platform_hook() -> dict[str, Any]:
    """Capture host platform metadata for cross-platform wrappers."""
    return {
        "system": platform.system(),
        "release": platform.release(),
        "machine": platform.machine(),
        "python": platform.python_version(),
    }
