"""Instalación local al worktree, sin reemplazo."""
import argparse
from pathlib import Path
import subprocess
import tomllib

ROOT = Path(__file__).resolve().parent

def plan(worktree, sources=ROOT):
    worktree = Path(worktree).resolve(strict=True)
    result = subprocess.run(["git", "-C", str(worktree), "rev-parse", "--show-toplevel"],
                            check=True, capture_output=True, text=True)
    if Path(result.stdout.strip()).resolve() != worktree:
        raise ValueError("Indica la raíz Git exacta del worktree.")
    entries = {}
    for p in sorted((sources / "agents").glob("*.toml")):
        spec = tomllib.loads(p.read_text())
        if spec["name"] != p.stem or not all(spec[k] for k in
                ("description", "developer_instructions", "model", "model_reasoning_effort")):
            raise ValueError(f"Perfil inválido: {p}")
        entries[Path(".codex/agents") / p.name] = p.read_bytes()
    if len(entries) != 4:
        raise ValueError("Se esperaban cuatro perfiles.")
    entries[Path(".agents/skills/idempiere-harness/SKILL.md")] = (
        sources / "skill/SKILL.md").read_bytes()
    entries[Path(".agents/skills/idempiere-harness/agents/openai.yaml")] = (
        sources / "skill/agents/openai.yaml").read_bytes()
    pending = {}
    for rel, content in entries.items():
        for part in [rel, *rel.parents]:
            if (worktree / part).is_symlink():
                raise ValueError(f"No se siguen enlaces: {worktree / part}")
            if part != rel and (worktree / part).exists() and not (worktree / part).is_dir():
                raise ValueError(f"Se esperaba un directorio: {worktree / part}")
        dst = worktree / rel
        if dst.exists():
            if not dst.is_file() or dst.read_bytes() != content:
                raise ValueError(f"Sin cambios. Conflicto en: {dst}")
        else:
            pending[dst] = content
    return pending

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("worktree", type=Path)
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args()
    try:
        pending = plan(args.worktree)
        for dst, content in pending.items():
            if args.apply:
                dst.parent.mkdir(parents=True, exist_ok=True)
                with dst.open("xb") as out:
                    out.write(content)
            print(("Creado: " if args.apply else "Crearía: ") + str(dst))
        if not pending:
            print("Ya instalado; sin cambios.")
    except (OSError, ValueError, KeyError, subprocess.CalledProcessError) as e:
        parser.exit(1, f"{e}\n")

if __name__ == "__main__":
    main()
