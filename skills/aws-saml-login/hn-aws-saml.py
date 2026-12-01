import base64
import json
import os
import re
import subprocess
import sys
import tempfile
import urllib.parse
import xml.etree.ElementTree as ET

role = sys.argv[1] if len(sys.argv) > 1 else "Team"
profile = sys.argv[2] if len(sys.argv) > 2 else f"acq-{role.lower()}"
duration = sys.argv[3] if len(sys.argv) > 3 else "43200"
region = "us-east-1"

raw = subprocess.run(
    ["powershell.exe", "-NoProfile", "-Command", "Get-Clipboard -Raw"],
    capture_output=True, text=True, check=True,
).stdout.strip()
if not raw:
    sys.exit("Clipboard vazio: copie o valor de SAMLResponse no DevTools do Edge.")

assertion = urllib.parse.unquote(raw)
try:
    doc = ET.fromstring(base64.b64decode(assertion))
except Exception:
    sys.exit("O clipboard nao tem um SAMLResponse em base64 valido (copie so o valor).")

ns = {"saml": "urn:oasis:names:tc:SAML:2.0:assertion"}
pairs = [
    v.text.strip()
    for a in doc.iterfind(".//saml:Attribute", ns)
    if a.get("Name") == "https://aws.amazon.com/SAML/Attributes/Role"
    for v in a.iterfind("saml:AttributeValue", ns)
    if v.text
]
if not pairs:
    sys.exit("Nenhuma role AWS no assertion.")

match = next((p for p in pairs if re.search(rf"role/DMT-AWS-HN-{role}(,|$)", p)), None)
if not match:
    held = ", ".join(
        re.sub(r".*:role/", "", x) for p in pairs for x in p.split(",") if ":role/" in x
    )
    sys.exit(f"DMT-AWS-HN-{role} nao esta no assertion. Roles disponiveis: {held}")

parts = match.split(",")
role_arn = next(x for x in parts if ":role/" in x)
principal_arn = next(x for x in parts if ":saml-provider/" in x)

fd, path = tempfile.mkstemp()
try:
    with os.fdopen(fd, "w") as f:
        f.write(assertion)
    out = subprocess.run(
        ["aws", "sts", "assume-role-with-saml", "--role-arn", role_arn,
         "--principal-arn", principal_arn, "--saml-assertion", f"file://{path}",
         "--duration-seconds", duration, "--region", region, "--output", "json"],
        capture_output=True, text=True,
    )
finally:
    os.remove(path)
    subprocess.run(["powershell.exe", "-NoProfile", "-Command", "Set-Clipboard -Value ' '"],
                   capture_output=True)

if out.returncode != 0:
    sys.exit("AssumeRoleWithSAML falhou: " + out.stderr.strip()[:400])

resp = json.loads(out.stdout)
c = resp["Credentials"]
for key, val in (
    ("aws_access_key_id", c["AccessKeyId"]),
    ("aws_secret_access_key", c["SecretAccessKey"]),
    ("aws_session_token", c["SessionToken"]),
    ("region", region),
):
    subprocess.run(["aws", "configure", "set", key, val, "--profile", profile], check=True)

print(f"Profile '{profile}' atualizado (role DMT-AWS-HN-{role}).")
print(f"Source identity: {resp.get('SourceIdentity')}")
print(f"Expira (UTC):    {c['Expiration']}")
