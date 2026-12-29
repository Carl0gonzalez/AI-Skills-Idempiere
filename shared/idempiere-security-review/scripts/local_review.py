#!/usr/bin/env python3
"""Read-only local checks; redact evidence, never push or upload."""
import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

RULES = Path(__file__).resolve().parents[1] / "references/semgrep-local.yml"

def tool(name):
    candidate = shutil.which(name)
    fallback = Path.home() / ".local/bin" / name
    return candidate or (str(fallback) if fallback.is_file() and os.access(fallback, os.X_OK) else None)

def scan(command, root, report, env, kind):
    try:
        result = subprocess.run(command, cwd=root, env=env, stdout=subprocess.DEVNULL,
                                stderr=subprocess.DEVNULL, timeout=330, check=False)
        if result.returncode not in (0, 1) or not report.is_file():
            print(f"{kind}: INCOMPLETO (código {result.returncode})")
            return 2
        raw = json.loads(report.read_text())
        if kind.startswith("Gitleaks"):
            if not isinstance(raw, list):
                raise ValueError("Informe inesperado")
            for row in raw:
                print(f"{kind}: {row.get('RuleID', '?')} | {row.get('File', '?')}:{row.get('StartLine', '?')}")
            findings = len(raw)
            errors = False
        else:
            if not isinstance(raw, dict) or "results" not in raw:
                raise ValueError("Informe inesperado")
            for row in raw["results"]:
                print(f"{kind}: {row.get('check_id', '?')} | {row.get('path', '?')}:{row.get('start', {}).get('line', '?')}")
            findings = len(raw["results"])
            errors = bool(raw.get("errors"))
            skipped = raw.get("paths", {}).get("skipped", [])
            scanned = raw.get("paths", {}).get("scanned", [])
            print(f"{kind}: {len(scanned)} archivos analizados; {len(skipped)} omitidos informados.")
        if result.returncode == 1 and not findings:
            errors = True
        print(f"{kind}: {findings} alerta(s)" + ("; INCOMPLETO (errores del analizador)" if errors else ""))
        return 2 if errors else (1 if findings else 0)
    except (OSError, ValueError, TypeError, subprocess.TimeoutExpired):
        print(f"{kind}: INCOMPLETO (fallo de lectura o tiempo límite)")
        return 2

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repository", type=Path)
    parser.add_argument("--history", action="store_true", help="Incluye los refs Git locales")
    args = parser.parse_args()
    try:
        root = args.repository.expanduser().resolve(strict=True)
        gitroot = subprocess.check_output(["git", "-C", str(root), "rev-parse", "--show-toplevel"],
                                          text=True, stderr=subprocess.DEVNULL).strip()
        if Path(gitroot).resolve() != root:
            raise ValueError("Se necesita la raíz Git exacta")
    except (ValueError, OSError, subprocess.CalledProcessError):
        print("INCOMPLETO: indica la raíz de un checkout Git local.", file=sys.stderr)
        return 2
    env = dict(os.environ)
    for key in ("GITLEAKS_CONFIG", "GITLEAKS_CONFIG_TOML", "SEMGREP_APP_TOKEN", "SEMGREP_USER_AGENT_APPEND"):
        env.pop(key, None)
    env["SEMGREP_SEND_METRICS"] = "off"
    status = []
    print("Alcance: árbol de trabajo local" + (" y refs Git locales" if args.history else ""))
    with tempfile.TemporaryDirectory(prefix="idempiere-security-") as temp:
        directory = Path(temp)
        os.chmod(directory, 0o700)
        gitleaks = tool("gitleaks")
        if gitleaks:
            # Explicit standalone default config, not target-supplied suppressions.
            config = directory / "gitleaks.toml"
            config.write_text("[extend]\nuseDefault = true\n")
            ignore = directory / ".gitleaksignore"
            ignore.touch()
            for mode in (["dir", "git"] if args.history else ["dir"]):
                report = directory / f"gitleaks-{mode}.json"
                cmd = [gitleaks, mode, "--no-banner", "--no-color", "--redact=100",
                       "--ignore-gitleaks-allow", "--gitleaks-ignore-path", str(ignore),
                       "--config", str(config), "--report-format", "json", "--report-path", str(report),
                       "--max-target-megabytes", "20", "--max-archive-depth", "3",
                       "--max-decode-depth", "2", "--timeout", "300"]
                if mode == "git":
                    cmd.append("--log-opts=--all --full-history")
                status.append(scan(cmd + [str(root)], root, report, env, f"Gitleaks/{mode}"))
        else:
            print("Gitleaks: INCOMPLETO (no instalado)")
            status.append(2)
        semgrep = tool("semgrep")
        if semgrep:
            report = directory / "semgrep.json"
            cmd = [semgrep, "scan", "--config", str(RULES), "--metrics=off", "--disable-version-check",
                   "--json", "--output", str(report), "--error", "--strict", "--no-rewrite-rule-ids",
                   "--exclude", ".git", "--exclude", "target", "--exclude", "node_modules",
                   "--timeout", "20", "--max-target-bytes", "2000000", str(root)]
            status.append(scan(cmd, root, report, env, "Semgrep"))
        else:
            print("Semgrep: INCOMPLETO (no instalado)")
            status.append(2)
    print("Resultado: " + {0: "sin alertas en alcance", 1: "revisión requerida", 2: "incompleto"}[max(status)])
    return max(status)

if __name__ == "__main__":
    sys.exit(main())
