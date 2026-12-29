import configparser
import os
import re
import subprocess
import sys
import tempfile

PATH = os.path.expanduser("~/.aws/credentials")
KEYS = ("aws_access_key_id", "aws_secret_access_key", "aws_session_token")


def powershell(command):
    return subprocess.run(["powershell.exe", "-NoProfile", "-Command", command],
                          capture_output=True, text=True, errors="replace").stdout


text = powershell("Get-Clipboard -Raw")
found = {}
for key in KEYS:
    m = re.search(rf"\b{key}\b\s*=\s*[\"']?([A-Za-z0-9/+=]+)", text, re.I)
    if m:
        found[key] = m.group(1)
missing = [k for k in KEYS if k not in found]
if missing:
    sys.exit("Nada foi gravado. Falta no clipboard: " + ", ".join(missing))

header = re.search(r"^\s*\[([^\]]+)\]", text, re.M)
profile = sys.argv[1] if len(sys.argv) > 1 else header.group(1).strip() if header else None
if not profile or not re.fullmatch(r"\d{12}_[\w.-]+", profile):
    sys.exit("Nada foi gravado. Informe o profile, no formato <conta>_<role>: o texto copiado nao traz um valido.")
if header and header.group(1).strip() != profile:
    sys.exit("Nada foi gravado. O texto copiado e de outro profile.")

env = {k: v for k, v in os.environ.items() if not k.startswith("AWS_")}
env.update({k.upper(): v for k, v in found.items()})
out = subprocess.run(["aws", "sts", "get-caller-identity", "--query", "Account", "--output", "text"],
                     capture_output=True, text=True, env=env)
if out.returncode != 0:
    code = re.search(r"\((\w+)\)", out.stderr)
    sys.exit(f"Nada foi gravado. A AWS recusou as chaves ({code.group(1) if code else 'erro'}): copie de novo.")
account = out.stdout.strip()
if account != profile[:12]:
    sys.exit("Nada foi gravado. As chaves sao de outra conta, diferente da conta do profile.")

cfg = configparser.RawConfigParser()
cfg.read(PATH)
if not cfg.has_section(profile):
    cfg.add_section(profile)
for k, v in found.items():
    cfg.set(profile, k, v)
os.makedirs(os.path.dirname(PATH), mode=0o700, exist_ok=True)
fd, tmp = tempfile.mkstemp(dir=os.path.dirname(PATH))
with os.fdopen(fd, "w") as f:
    cfg.write(f)
os.replace(tmp, PATH)
powershell("Set-Clipboard -Value ' '")
print(f"Profile '{profile}' atualizado (conta {account}). Clipboard limpo.")
