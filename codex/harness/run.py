"""Ejecuta el harness de proyecto con roles declarados explícitamente."""
import argparse
import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
import tomllib

ROLES = ("triaje", "diseno", "ejecucion", "revision")

def command(worktree, prompt, write=False, json_output=False, *, sol_model=None, luna_model=None, profile_dir=None):
    root = Path(worktree).resolve(strict=True)
    args = ["codex", "--ask-for-approval", "never", "exec", "--ephemeral",
            "--sandbox", "workspace-write" if write else "read-only",
            "-m", sol_model or "gpt-5.6-sol", "-c", 'model_reasoning_effort="medium"',
            "-c", "agents.max_threads=2", "-c", "agents.max_depth=1"]
    if json_output:
        args.append("--json")
    for suffix in ROLES:
        role = "cds-idp-" + suffix
        profile = root / ".codex/agents" / (role + ".toml")
        if not profile.is_file() or not profile.resolve().is_relative_to(root):
            raise ValueError(f"Falta el perfil local: {profile}")
        config = tomllib.loads(profile.read_text())
        if config["name"] != role:
            raise ValueError(f"Perfil incompatible: {profile}")
        model = luna_model if suffix == "triaje" else sol_model
        if model is not None:
            if profile_dir is None:
                raise ValueError("No hay directorio temporal para el perfil de esta corrida.")
            profile = Path(profile_dir) / profile.name
            with profile.open("x", encoding="utf-8") as tmp:
                for k, v in config.items():
                    print(f"{k} = {json.dumps(model if k == 'model' else v, ensure_ascii=False)}", file=tmp)
        args.extend(["-c", f"agents.{role}.description=" + json.dumps(config["description"], ensure_ascii=False),
                     "-c", f"agents.{role}.config_file=" + json.dumps(str(profile), ensure_ascii=False)])
    if not (root / ".agents/skills/idempiere-harness/SKILL.md").is_file():
        raise ValueError("Instala primero la skill con install.py.")
    instruction = ("Usa $idempiere-harness. Al crear roles personalizados usa el tipo exacto "
                   "y fork_turns=none, con un mensaje de contexto autónomo. "
                   "No sustituyas un rol o modelo rechazado sin avisar. ")
    return args + ["--", instruction + prompt]

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("worktree", type=Path)
    parser.add_argument("prompt")
    parser.add_argument("--write", action="store_true", help="Autoriza escritura sólo según el sandbox del worktree.")
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--sol-model", help="Identificador Sol para orquestación, diseño, ejecución y revisión.")
    parser.add_argument("--luna-model", help="Identificador Luna para triaje.")
    args = parser.parse_args()
    try:
        with TemporaryDirectory(prefix="idempiere-harness-") as directory:
            cmd = command(args.worktree, args.prompt, args.write, args.json,
                          sol_model=args.sol_model, luna_model=args.luna_model, profile_dir=directory)
            return subprocess.run(cmd, cwd=args.worktree.resolve(), check=False).returncode
    except (ValueError, OSError, KeyError) as e:
        parser.exit(1, f"{e}\n")

if __name__ == "__main__":
    raise SystemExit(main())
