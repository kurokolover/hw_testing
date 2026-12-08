import os
import re
import time
from pathlib import Path
from shutil import which
from subprocess import PIPE, STDOUT, Popen, TimeoutExpired
from uuid import uuid4

import pytest

from ru.hse.client.Client import Client


def _wait_for_url(process, log_path: Path) -> str:
    deadline = time.monotonic() + 12
    while time.monotonic() < deadline:
        log = log_path.read_text(encoding="utf-8", errors="replace")
        if process.poll() is not None:
            raise RuntimeError(f"Java server exited with {process.returncode}\n{log}")
        port = re.search(r"Listening on http://localhost:(\d+)/", log)
        if port:
            return f"http://127.0.0.1:{port.group(1)}"
        time.sleep(0.1)
    raise RuntimeError(f"Java server did not start within 12 seconds\n{log}")


@pytest.fixture(scope="module")
def server_url(tmp_path_factory):
    external_url = os.getenv("SERVER_URL")
    if external_url:
        yield external_url
        return

    java = which("java")
    if java is None:
        raise RuntimeError("Java is required for the system tests")
    jar_path = Path(__file__).resolve().parents[4] / "server" / "HomeTask04Java.jar"
    work_dir = tmp_path_factory.mktemp("java-server")
    log_path = work_dir / "server.log"

    with log_path.open("w", encoding="utf-8") as log:
        process = Popen(
            [java, "-jar", str(jar_path), "0"],
            cwd=work_dir,
            stdin=PIPE,
            stdout=log,
            stderr=STDOUT,
            text=True,
        )
        try:
            yield _wait_for_url(process, log_path)
        finally:
            try:
                process.communicate("stop\n", timeout=8)
            except TimeoutExpired:
                process.kill()
                process.wait()


class TestServerClientSystem:
    def test_client_register_success(self, server_url):
        client = Client(server_url, None)
        login = f"register_{uuid4().hex}"

        account = client.register(login, "somePassword")

        assert account is not None
        assert account.active_session is not None

        client.logout(account)

    def test_client_login_success(self, server_url):
        client = Client(server_url, None)
        login = f"relogin_{uuid4().hex}"
        account = client.register(login, "somePassword")
        client.logout(account)

        account = client.login(login, "somePassword")

        assert account is not None
        assert account.active_session is not None

        client.logout(account)

    def test_client_updates_balance_through_http(self, server_url):
        client = Client(server_url, None)
        login = f"loginBalance_{uuid4().hex}"
        account = client.register(login, "somePassword")
        assert account is not None

        try:
            assert client.deposit(account, 30.5) == 30.5
            assert client.withdraw(account, 10.0) == 20.5
            assert client.get_balance(account) == 20.5
        finally:
            client.logout(account)
