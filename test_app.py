from app import build_response


def test_pagina_principal_muestra_hola_mundo():
    content, content_type = build_response("/")

    assert content_type == "text/html; charset=utf-8"
    assert "¡Hola, mundo!" in content.decode("utf-8")


def test_ruta_health_responde_ok():
    content, content_type = build_response("/health")

    assert content_type == "application/json"
    assert content == b'{"status":"ok"}'
