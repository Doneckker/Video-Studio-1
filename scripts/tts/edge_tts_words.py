"""Narração com vozes neurais (edge-tts), com entonação por trecho e tempos de cada palavra.

Uso: python edge_tts_words.py --voice pt-BR-AntonioNeural --segments in.json
in.json: [{"text": "...", "rate": "+8%", "pitch": "+4Hz", "volume": "+0%",
           "out_audio": "a.mp3", "out_json": "a.json"}, ...]
Cada trecho gera um MP3 e um JSON {"words": [{"text", "start", "end"}]} em segundos.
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


async def synth(seg, voice, proxy):
    comm = edge_tts.Communicate(
        seg["text"],
        voice,
        rate=seg.get("rate", "+0%"),
        pitch=seg.get("pitch", "+0Hz"),
        volume=seg.get("volume", "+0%"),
        boundary="WordBoundary",
        proxy=proxy,
    )
    words = []
    with open(seg["out_audio"], "wb") as audio:
        async for chunk in comm.stream():
            if chunk["type"] == "audio":
                audio.write(chunk["data"])
            elif chunk["type"] == "WordBoundary":
                start = chunk["offset"] / 1e7
                words.append({"text": chunk["text"], "start": round(start, 3), "end": round(start + chunk["duration"] / 1e7, 3)})
    with open(seg["out_json"], "w", encoding="utf-8") as f:
        json.dump({"words": words}, f, ensure_ascii=False)


async def run(args):
    proxy = os.environ.get("HTTPS_PROXY") or os.environ.get("https_proxy") or None
    segments = json.load(open(args.segments, encoding="utf-8"))
    for seg in segments:
        await synth(seg, args.voice, proxy)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--voice", default="pt-BR-AntonioNeural")
    p.add_argument("--segments", required=True)
    asyncio.run(run(p.parse_args()))


if __name__ == "__main__":
    main()
