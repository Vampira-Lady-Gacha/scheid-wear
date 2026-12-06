import importlib.util
import sqlite3
import subprocess
from pathlib import Path

from app import rotas_admin
from tests.conftest import csrf_de

RAIZ = Path(__file__).resolve().parent.parent


def _carregar_exportar():
    spec = importlib.util.spec_from_file_location("exportar_pages", RAIZ / "scripts" / "exportar_pages.py")
    modulo = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modulo)
    return modulo


def test_publicar_exige_login(cliente):
    resp = cliente.post("/admin/publicar", data={"csrf": "x"}, follow_redirects=False)
    assert resp.status_code in (303, 400)
    assert "/admin/publicar" not in resp.headers.get("location", "")


def test_publicar_roda_script_e_avisa(admin, monkeypatch):
    chamadas = []

    def falso(comando, **kwargs):
        chamadas.append(comando)
        return subprocess.CompletedProcess(comando, 0, stdout="Site enviado. Em um ou dois minutos as mudanças aparecem no ar.\n", stderr="")

    monkeypatch.setattr(rotas_admin.subprocess, "run", falso)
    pagina = admin.get("/admin")
    assert 'action="/admin/publicar"' in pagina.text
    resp = admin.post("/admin/publicar", data={"csrf": csrf_de(pagina.text)}, headers={"referer": "http://t/admin/pecas"})
    assert chamadas and chamadas[0][-1].endswith("publicar_pages.py")
    assert "Site enviado" in resp.text
    assert str(resp.url).endswith("/admin/pecas")


def test_publicar_mostra_erro(admin, monkeypatch):
    def falso(comando, **kwargs):
        return subprocess.CompletedProcess(comando, 1, stdout="", stderr="Falhou: git push… sem internet\n")

    monkeypatch.setattr(rotas_admin.subprocess, "run", falso)
    pagina = admin.get("/admin")
    resp = admin.post("/admin/publicar", data={"csrf": csrf_de(pagina.text)})
    assert "Não deu para publicar. Falhou: git push" in resp.text


def test_copiar_dados_traz_banco_e_fotos_sem_mexer_no_original(tmp_path):
    origem, destino = tmp_path / "dados", tmp_path / "copia"
    (origem / "uploads").mkdir(parents=True)
    destino.mkdir()
    (origem / "uploads" / "foto.jpg").write_bytes(b"jpg")
    with sqlite3.connect(origem / "loja.db") as banco:
        banco.execute("create table peca (nome text)")
        banco.execute("insert into peca values ('Camiseta Nova')")

    _carregar_exportar().copiar_dados(origem, destino)

    with sqlite3.connect(destino / "loja.db") as copia:
        assert copia.execute("select nome from peca").fetchall() == [("Camiseta Nova",)]
        copia.execute("delete from peca")
    with sqlite3.connect(origem / "loja.db") as banco:
        assert banco.execute("select count(*) from peca").fetchone() == (1,)
    assert (destino / "uploads" / "foto.jpg").read_bytes() == b"jpg"


def test_publicar_desligado_some_do_painel(admin, monkeypatch):
    from app import config

    monkeypatch.setattr(config, "PUBLICAR_PAGES", False)
    pagina = admin.get("/admin")
    assert 'action="/admin/publicar"' not in pagina.text
    resp = admin.post("/admin/publicar", data={"csrf": csrf_de(pagina.text)}, follow_redirects=False)
    assert resp.status_code == 404



def test_limite_de_login_nao_cai_com_ip_falso_atras_do_proxy(cliente, monkeypatch):
    """Como no Railway: uvicorn com --proxy-headers e --forwarded-allow-ips '*'."""
    from fastapi.testclient import TestClient
    from uvicorn.middleware.proxy_headers import ProxyHeadersMiddleware

    from app import config, rotas_admin
    from app.main import app

    monkeypatch.setattr(config, "ATRAS_DE_PROXY", True, raising=False)
    rotas_admin._tentativas.clear()
    with TestClient(ProxyHeadersMiddleware(app, trusted_hosts="*")) as atras:
        for i in range(9):
            pagina = atras.get("/admin/entrar")
            ultima = atras.post(
                "/admin/entrar",
                data={"email": "teste@scheid.com", "senha": "errada", "csrf": csrf_de(pagina.text)},
                headers={"x-forwarded-for": f"10.0.0.{i}, 200.1.1.1"},
            )
    rotas_admin._tentativas.clear()
    assert ultima.status_code == 429
