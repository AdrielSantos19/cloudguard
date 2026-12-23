# CloudGuard

A football league wants to share match photos. Review a fictional AWS inventory with one S3 bucket and one console user. The form starts with one control to review, one enabled and one missing. Set public_block to true only if all four bucket-level settings are enabled. A review does not prove exposure. This offline exercise does not access AWS or evaluate policies.

## Local setup

Use Python 3.12 in this directory. In PowerShell run

```powershell
py -3.12 -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe -m unittest -v
.venv\Scripts\python.exe -m uvicorn main:app --port 8000
```

On macOS or Linux use python3.12 and .venv/bin/python instead. Open http://127.0.0.1:8000 and click Ejecutar. The interactive API reference is at /docs. Inspect POST /run in /docs for its JSON schema. Stop with Ctrl+C before running another project.

## Docker

```sh
docker build -t cloudguard .
docker run --rm -p 127.0.0.1:8000:8000 cloudguard
```

## Scope

AI-assisted learning project. Use synthetic inputs only. This unauthenticated local demo is unsuitable for public deployment. Keep credentials outside the repository. Tests run on pushes and pull requests when GitHub Actions is enabled. See ESTUDIO.md for exercises.
