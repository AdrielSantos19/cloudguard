from main import app
from fastapi.testclient import TestClient
import unittest

client = TestClient(app)


def check(**kwargs):
    return client.post("/run", json={"resources": [dict(name="test", **kwargs)]})


class TestAudit(unittest.TestCase):
    def test_missing(self):
        self.assertEqual(check(kind="bucket").json()["metrics"]["unknown"], 2)

    def test_explicit_false(self):
        self.assertEqual(check(kind="user", console=True, mfa=False).json()["metrics"]["review"], 1)

    def test_no_console(self):
        self.assertEqual(check(kind="user", console=False).json()["checks"], [])

    def test_typed(self):
        self.assertEqual(check(kind="user", mfa="false").status_code, 422)

    def test_invalid_input(self):
        self.assertEqual(client.post("/run", json={}).status_code, 422)

    def test_dashboard(self):
        self.assertIn("Ejecutar", client.get("/").text)

    def test_liga(self):
        respuesta = check(kind="bucket", public_block=False, versioning=True)
        self.assertEqual(respuesta.json()["metrics"], {"pass": 1, "review": 1, "unknown": 0})

    def test_console_unknown(self):
        self.assertEqual(check(kind="user", mfa=True).json()["metrics"]["unknown"], 1)
