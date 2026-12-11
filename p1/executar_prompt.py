"""Executa um prompt de triagem com uma mensagem fictícia na API Gemini."""

import argparse
import json
import os
import sys
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import Request, urlopen


def executar(prompt: str, chave: str, modelo: str, raciocinio: str) -> dict:
    corpo = {
        "model": modelo,
        "input": prompt,
        "generation_config": {"thinking_level": raciocinio},
        "store": False,
    }
    requisicao = Request(
        "https://generativelanguage.googleapis.com/v1beta/interactions",
        data=json.dumps(corpo).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "Api-Revision": "2026-05-20",
            "x-goog-api-key": chave,
        },
        method="POST",
    )
    with urlopen(requisicao, timeout=60) as resposta:
        return json.load(resposta)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("prompt", type=Path, help="Arquivo de prompt com {{mensagem}}")
    parser.add_argument("mensagem", help="Texto fictício a classificar")
    args = parser.parse_args()

    chave = os.environ.get("GEMINI_API_KEY", "").strip()
    modelo = os.environ.get("GEMINI_MODEL", "gemini-4-hydrogen").strip()
    raciocinio = os.environ.get("GEMINI_THINKING_LEVEL", "low").strip()
    if not chave:
        parser.error("preencha GEMINI_API_KEY no .env da raiz do TrendsIA")
    if not modelo or not raciocinio:
        parser.error("informe o modelo e o nível de raciocínio")
    if not args.mensagem.strip():
        parser.error("informe uma mensagem fictícia não vazia")

    try:
        template = args.prompt.read_text(encoding="utf-8").removesuffix("\n")
    except (OSError, UnicodeError) as erro:
        parser.error(f"não foi possível ler o prompt: {erro}")
    if template.count("{{mensagem}}") != 1:
        parser.error("o prompt deve conter {{mensagem}} uma vez")

    prompt = template.replace("{{mensagem}}", args.mensagem)
    try:
        interacao = executar(prompt, chave, modelo, raciocinio)
        status = interacao["status"]
        if status != "completed":
            print(f"O Gemini retornou status {status}.", file=sys.stderr)
            return 1
        texto = "".join(
            parte["text"]
            for etapa in interacao["steps"]
            if etapa["type"] == "model_output"
            for parte in etapa["content"]
            if parte["type"] == "text"
        )
    except HTTPError as erro:
        print(f"A API Gemini retornou HTTP {erro.code}.", file=sys.stderr)
        return 1
    except OSError:
        print("Falha de conexão ou timeout na API Gemini.", file=sys.stderr)
        return 1
    except (KeyError, TypeError, ValueError):
        print("A API Gemini retornou um formato inesperado.", file=sys.stderr)
        return 1

    if not texto.strip():
        print("O Gemini não retornou texto.", file=sys.stderr)
        return 1

    modelo_retornado = interacao.get("model", modelo)
    print(f"Modelo: {modelo_retornado} | Raciocínio solicitado: {raciocinio}", file=sys.stderr)
    print(texto, end="" if texto.endswith("\n") else "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
