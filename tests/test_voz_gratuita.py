"""edge_tts_words.py com um edge-tts simulado: nenhum teste usa a internet."""
import argparse
import asyncio
import contextlib
import importlib.util
import io
import json
import os
import sys
import tempfile
import types
import unittest
from unittest import mock

SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts", "tts", "edge_tts_words.py")


class Queda(Exception):
    """Conexão fechada pelo serviço."""


def carrega(falhas, erro=Queda):
    """Carrega o script com um serviço que falha nas primeiras `falhas` chamadas."""
    chamadas = []

    class Communicate:
        def __init__(self, text, voice, **_):
            self.text = text

        async def stream(self):
            chamadas.append(self.text)
            yield {"type": "audio", "data": b"parte"}
            if len(chamadas) <= falhas:
                raise erro("caiu")
            yield {"type": "WordBoundary", "text": self.text, "offset": 1e7, "duration": 5e6}

    falso = types.ModuleType("edge_tts")
    falso.Communicate = Communicate
    falso.exceptions = types.SimpleNamespace(EdgeTTSException=Queda)
    rede = types.ModuleType("aiohttp")
    rede.ClientError = type("ClientError", (Exception,), {})
    spec = importlib.util.spec_from_file_location("edge_tts_words", SCRIPT)
    m = importlib.util.module_from_spec(spec)
    with mock.patch.dict(sys.modules, {"edge_tts": falso, "aiohttp": rede}):
        spec.loader.exec_module(m)
    m.WAITS = (0, 0, 0)
    return m, chamadas


class VozGratuita(unittest.TestCase):
    def roda(self, m):
        with tempfile.TemporaryDirectory(prefix="voz é ") as d:
            segs = [{"text": t, "out_audio": f"{d}/{t}.mp3", "out_json": f"{d}/{t}.json"} for t in ("um", "dois")]
            with open(d + "/s.json", "w", encoding="utf-8") as f:
                json.dump(segs, f)
            with contextlib.redirect_stdout(io.StringIO()):
                asyncio.run(m.run(argparse.Namespace(voice="v", segments=d + "/s.json")))
            saida = []
            for s in segs:
                with open(s["out_audio"], "rb") as a, open(s["out_json"], encoding="utf-8") as j:
                    saida.append((a.read(), json.load(j)["words"]))
            return saida

    def test_queda_passageira(self):
        """Repete só o trecho que caiu, e o áudio pela metade não sobra no arquivo."""
        m, chamadas = carrega(2)
        saida = self.roda(m)
        self.assertEqual(chamadas, ["um", "um", "um", "dois"])
        self.assertEqual(saida[0], (b"parte", [{"text": "um", "start": 1.0, "end": 1.5}]))

    def test_servico_fora_do_ar(self):
        m, chamadas = carrega(99)
        with self.assertRaisesRegex(SystemExit, "falhou 4 vezes seguidas"):
            self.roda(m)
        self.assertEqual(len(chamadas), 4)

    def test_erro_nosso_nao_repete(self):
        m, chamadas = carrega(99, ValueError)
        with self.assertRaises(ValueError):
            self.roda(m)
        self.assertEqual(len(chamadas), 1)


if __name__ == "__main__":
    unittest.main()
