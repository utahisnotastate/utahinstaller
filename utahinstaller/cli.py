"""CLI entry point for UtahInstaller."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="utah-install",
        description="UtahInstaller — topological manifest packaging framework",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    build_parser = sub.add_parser("build", help="Transmute source into a manifest")
    build_parser.add_argument("source", nargs="?", default=".", help="Source root directory")
    build_parser.add_argument("-e", "--entry", default="main.py", help="Entry point file")
    build_parser.add_argument("-o", "--output", default="dist", help="Output directory")
    build_parser.add_argument("--hook", action="append", default=[], dest="hooks", help="Hook to run")
    build_parser.add_argument("--onefile", action="store_true", help="Create single .utah bundle")
    build_parser.add_argument("--snapshot", action="store_true", help="Capture kinetic snapshot at build")

    run_parser = sub.add_parser("run", help="Run a manifest via the runtime stub")
    run_parser.add_argument("manifest", help="Path to .manifest file")
    run_parser.add_argument("--snapshot", help="Snapshot store directory")
    run_parser.add_argument("--lazarus", help="Golden master URL for Lazarus auto-healing (Pro)")
    run_parser.add_argument("--lazarus-config", help="Path to lazarus.json config file")

    patch_parser = sub.add_parser("patch", help="Create or apply Formon OTA patches (Pro)")
    patch_parser.add_argument("manifest", help="Target manifest path")
    patch_parser.add_argument("--golden", help="Golden master manifest for diffing")
    patch_parser.add_argument("--apply", help="Apply a .formon patch bundle")

    serve_parser = sub.add_parser("serve", help="Start the 1-Click GUI builder server")
    serve_parser.add_argument("--port", type=int, default=8765)
    serve_parser.add_argument("--host", default="127.0.0.1")
    serve_parser.add_argument("--source", default=".", help="Source root for builds")

    args = parser.parse_args(argv)

    if args.command == "build":
        from utahinstaller.transmuter.compiler import Transmuter, TransmuterConfig

        hooks = args.hooks or ["platform", "gpu"]
        config = TransmuterConfig(
            entry_point=args.entry,
            output_dir=Path(args.output),
            hooks=hooks,
            onefile=args.onefile,
            capture_snapshot=args.snapshot,
        )
        transmuter = Transmuter(args.source, config)
        result = transmuter.transmute()
        print(json.dumps(result, indent=2))
        return 0

    if args.command == "run":
        from utahinstaller.client.lazarus_loader import (
            LazarusSettings,
            create_daemon,
            discover_config,
        )
        from utahinstaller.client.runtime_stub import UtahRuntime

        manifest_path = Path(args.manifest)
        lazarus = None

        if args.lazarus_config:
            import json

            settings = LazarusSettings.from_dict(
                json.loads(Path(args.lazarus_config).read_text(encoding="utf-8"))
            )
        elif args.lazarus:
            settings = LazarusSettings(enabled=True, golden_url=args.lazarus)
        else:
            settings = discover_config(manifest_path)

        if settings and settings.enabled and settings.golden_url:
            lazarus = create_daemon(manifest_path, settings)

        runtime = UtahRuntime(args.manifest, snapshot_dir=args.snapshot, lazarus=lazarus)
        runtime.run()
        return 0

    if args.command == "patch":
        from utahinstaller.pro.formon import FormonInjector
        from utahinstaller.core.manifest_engine import ManifestEngine

        injector = FormonInjector(args.manifest)
        engine = ManifestEngine(Path(args.manifest).parent)

        if args.apply:
            result = injector.apply_bundle(args.apply)
            print(json.dumps(result, indent=2))
            return 0

        if args.golden:
            local = engine.deserialize(args.manifest)
            golden = engine.deserialize(args.golden)
            patches = injector.create_patch(golden, local)
            out = injector.export_bundle(patches, Path(args.manifest).with_suffix(".formon"))
            print(json.dumps({"patches": len(patches), "bundle": str(out)}, indent=2))
            return 0

        print("Provide --golden to create patches or --apply to install them.", file=sys.stderr)
        return 1

    if args.command == "serve":
        import uvicorn
        from utahinstaller.controller.manifest_server import create_app

        app = create_app(source_root=args.source)
        uvicorn.run(app, host=args.host, port=args.port)
        return 0

    return 1


if __name__ == "__main__":
    raise SystemExit(main())
