import unittest
from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
from unittest.mock import patch

import httpx

from comparador import API_URL, main


class TestConfiguracao(unittest.TestCase):
    def test_limites_padrao_e_personalizados_chegam_a_chamada(self):
        resposta = httpx.Response(
            200,
            request=httpx.Request("POST", API_URL),
            json={"choices": [{"message": {"content": "Saída fictícia."}}]},
        )
        casos = (
            ({}, 1800, 45.0),
            ({"GROQ_MAX_COMPLETION_TOKENS": "2400", "GROQ_TIMEOUT_SECONDS": "30.5"}, 2400, 30.5),
        )
        for ajustes, limite_tokens, timeout in casos:
            with (
                self.subTest(ajustes=ajustes),
                patch.dict("os.environ", {"GROQ_API_KEY": "chave-ficticia", **ajustes}, clear=True),
                patch("comparador.load_dotenv"),
                patch("sys.stdin", StringIO("Anotação fictícia\nFIM\nRegistro fictício\nFIM\n")),
                patch("comparador.httpx.post", return_value=resposta) as post,
                redirect_stdout(StringIO()),
                redirect_stderr(StringIO()),
            ):
                self.assertEqual(main(), 0)
                post.assert_called_once()
                self.assertEqual(post.call_args.kwargs["json"]["max_completion_tokens"], limite_tokens)
                self.assertEqual(post.call_args.kwargs["timeout"], timeout)

    def test_limites_invalidos_bloqueiam_o_envio_antes_da_leitura(self):
        casos = (
            ("GROQ_MAX_COMPLETION_TOKENS", "1.5"),
            ("GROQ_MAX_COMPLETION_TOKENS", "0"),
            ("GROQ_TIMEOUT_SECONDS", ""),
            ("GROQ_TIMEOUT_SECONDS", "-1"),
            ("GROQ_TIMEOUT_SECONDS", "nan"),
            ("GROQ_TIMEOUT_SECONDS", "inf"),
        )
        for variavel, valor in casos:
            with (
                self.subTest(variavel=variavel, valor=valor),
                patch.dict("os.environ", {"GROQ_API_KEY": "chave-ficticia", variavel: valor}, clear=True),
                patch("comparador.load_dotenv"),
                patch("comparador.ler_entradas") as ler_entradas,
                patch("comparador.httpx.post") as post,
                redirect_stderr(StringIO()) as diagnostico,
            ):
                self.assertEqual(main(), 1)
                ler_entradas.assert_not_called()
                post.assert_not_called()
                self.assertIn(variavel, diagnostico.getvalue())
