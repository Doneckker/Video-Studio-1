"""Narração com vozes neurais (edge-tts) e tempos de cada palavra.

Uso: python edge_tts_words.py --voice pt-BR-AntonioNeural --rate +8% \
        --text-file in.txt --out-audio out.mp3 --out-json out.json
Gera o MP3 e um JSON {"words": [{"text", "start", "end"}]} em segundos.
"""
import argparse
import asyncio
import json
import os
import sys

try:
    import edge_tts
except ImportError:  # pragma: no cover
    sys.exit("Pacote edge-tts não encontrado. Instale com: pip install edge-tts")


async def run(args):
    text = open(args.text_file, encoding="utf-8").read().strip()
    proxy = os.environ.get("HTTPS_PROXY") or os.environ.get("https_proxy") or None
    comm = edge_tts.Communicate(
        text, args.voice, rate=args.rate, pitch=args.pitch, boundary="WordBoundary", proxy=proxy
    )
    words = []
    with open(args.out_audio, "wb") as audio:
        async for chunk in comm.stream():
            if chunk["type"] == "audio":
                audio.write(chunk["data"])
            elif chunk["type"] == "WordBoundary":
                start = chunk["offset"] / 1e7
                words.append({"text": chunk["text"], "start": round(start, 3), "end": round(start + chunk["duration"] / 1e7, 3)})
    with open(args.out_json, "w", encoding="utf-8") as f:
        json.dump({"words": words}, f, ensure_ascii=False)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--voice", default="pt-BR-AntonioNeural")
    p.add_argument("--rate", default="+0%")
    p.add_argument("--pitch", default="+0Hz")
    p.add_argument("--text-file", required=True)
    p.add_argument("--out-audio", required=True)
    p.add_argument("--out-json", required=True)
    asyncio.run(run(p.parse_args()))


if __name__ == "__main__":
    main()
