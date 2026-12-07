"""Find out why reo is not hearing you. Run: .venv\\Scripts\\python.exe diagnose.py"""
import sys

import numpy as np
import sounddevice as sd

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

from reo import config
from reo.listen import list_input_devices, open_input_stream, pick_input_device, BLUETOOTH_KEYWORDS
from reo.text import normalize

BLOCK = 0.1
SECONDS = 6


# The words that actually fail are the point of this test, so the phrase is
# built from them: "Hyderabad" came back as "Bunt", "Abad" and "chydra bad",
# "Claude" as "cloth" and "claw", "Reo" as "Real". A phrase reo already gets
# right would prove nothing.
PHRASE = "Reo, open Claude and tell me the weather in Hyderabad"


def meter():
    print("=== Reo Microphone Diagnostics ===")
    try:
        default_dev = sd.query_devices(kind='input')
        def_name = default_dev.get('name', 'Unknown')
    except Exception:
        def_name = 'Unknown'
    print(f"Default system input : {def_name}")
    print(f"Configured device    : {config.MIC_DEVICE or '(auto / default)'}")

    # List all input devices
    inputs = list_input_devices()
    print("\nDetected input devices:")
    bt_found = []
    for d in inputs:
        is_bt = any(kw in d['name'].lower() for kw in BLUETOOTH_KEYWORDS)
        tag = " [Bluetooth/Headset]" if is_bt else ""
        print(f"  [{d['index']:2d}] {d['name']}{tag} (API: {d['hostapi']}, Rate: {int(d['samplerate'])}Hz)")
        if is_bt:
            bt_found.append(d)

    chosen = pick_input_device()
    if chosen is not None:
        try:
            cname = sd.query_devices(chosen).get("name", f"device #{chosen}")
        except Exception:
            cname = f"device #{chosen}"
        print(f"\nReo selected device  : [{chosen}] {cname}")
    else:
        print(f"\nReo selected device  : System Default ({def_name})")

    if bt_found:
        print("\nNote: Bluetooth device detected!")
        print("Tip: If your Bluetooth mic is quiet or not picking up, ensure it is set as the")
        print("     'Default Device' or 'Default Communication Device' in Windows Sound Settings,")
        print("     or set REO_MIC_DEVICE in .env with its name or index.")

    print(f"\nThreshold            : {config.SILENCE_THRESHOLD}")
    print()
    print("When you press Enter, this records for 6 seconds.")
    print(f'Say this, clearly, close to the laptop:  "{PHRASE}"')
    print("Say it twice if you have time. Do not speak before pressing Enter.")
    try:
        print()
        input("Press Enter when you are ready to speak  ")
    except (KeyboardInterrupt, EOFError):
        raise SystemExit("cancelled")
    print()
    print("RECORDING - speak now")

    block = int(config.SAMPLE_RATE * BLOCK)
    frames, levels = [], []
    with open_input_stream(device=chosen, samplerate=config.SAMPLE_RATE, channels=1,
                           dtype="float32", blocksize=block) as stream:
        for i in range(int(SECONDS / BLOCK)):
            data, _ = stream.read(block)
            frames.append(data.copy())
            rms = float(np.sqrt(np.mean(data ** 2)))
            levels.append(rms)
            if i % 2 == 0:
                bar = "#" * min(int(rms * 400), 50)
                print(f"  {rms:7.4f} {'OVER ' if rms > config.SILENCE_THRESHOLD else '     '}{bar}")
    print("done")

    return np.concatenate(frames).flatten(), levels


def verdict(levels):
    peak, quiet = max(levels), float(np.median(levels))
    over = sum(1 for l in levels if l > config.SILENCE_THRESHOLD)
    print()
    print(f"peak level      : {peak:.4f}")
    print(f"room floor      : {quiet:.4f}  (median, i.e. you not talking)")
    print(f"blocks over     : {over} of {len(levels)}")
    print(f"threshold now   : {config.SILENCE_THRESHOLD}")

    if peak < config.SILENCE_THRESHOLD:
        suggested = max(peak / 3, 0.0005)
        print(f"\nPROBLEM: nothing you said reached the threshold.")
        print(f"Set REO_SILENCE_THRESHOLD={suggested:.4f} in .env")
    elif quiet > config.SILENCE_THRESHOLD:
        print(f"\nPROBLEM: the room alone is over the threshold, so reo never hears silence.")
        print(f"Set REO_SILENCE_THRESHOLD={(peak + quiet) / 2:.4f} in .env")
    else:
        # Just clear of the room, not halfway to your loudest syllable. Speech
        # is not one level: the quiet end of a sentence runs well below its
        # peak, and a threshold near the middle hears the start of what you
        # say and gives up before the end.
        suggested = max(quiet * 2.5, 0.0015)
        print(f"\nLevels look usable. Room floor is {quiet:.4f}, so a threshold")
        print(f"just clear of it catches the quiet end of a sentence: ~{suggested:.4f}")
        print(f"(halfway to your peak would be {(peak + quiet) / 2:.4f}, which is too deaf)")


def transcribe(audio):
    import time
    import wave
    from faster_whisper import WhisperModel

    peak = float(np.max(np.abs(audio)))
    gained = audio * (0.5 / peak) if peak > 0 else audio
    print()
    print(f"peak {peak:.4f} -> normalised to 0.5 (gain x{0.5 / peak:.1f})")

    with wave.open("diagnose.wav", "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(config.SAMPLE_RATE)
        w.writeframes((gained * 32767).astype(np.int16).tobytes())
    print("saved diagnose.wav so you can play back what the mic actually got")

    print()
    print("What each model hears, and how long it takes. Pick the smallest one")
    print("that gets your words right, and put it in .env as REO_WHISPER_MODEL.")
    print(f"  vocabulary hint: {config.VOCABULARY or '(none)'}")
    print()

    seen = []
    for name in dict.fromkeys(["tiny", "base", "small", config.WHISPER_MODEL]):
        try:
            model = WhisperModel(name, device="cpu", compute_type="int8")
        except Exception as e:
            print(f"  {name:9} unavailable: {str(e)[:60]}")
            continue
        for label, hints in [("plain ", None), ("+vocab", config.VOCABULARY or None)]:
            started = time.time()
            segments, _ = model.transcribe(gained, language="en",
                                           beam_size=config.BEAM_SIZE,
                                           hotwords=hints, vad_filter=True)
            text = " ".join(s.text for s in segments).strip()
            took = time.time() - started
            hit = "WAKE" if set(normalize(text).split()) & config.WAKE_WORDS else "    "
            print(f"  {name:9} {label}  {took:5.2f}s  {hit}  {text[:64]!r}")
            seen.append((name, label.strip(), text))
        print()

    if len({t for _, _, t in seen}) == 1:
        print("Every model heard the same thing, so the recording is clear.")
    else:
        print("They disagree, so the accent or the microphone is the limit here,")
        print("not the model alone. Add the words it got wrong to REO_VOCABULARY.")

    return seen


def suggest_env(levels, seen):
    """Print a recommended .env snippet based on what was measured."""
    peak, quiet = max(levels), float(np.median(levels))

    print()
    print("--- Suggested .env snippet (copy what applies) ---")
    print()

    # Silence threshold
    if peak < config.SILENCE_THRESHOLD:
        threshold = max(peak / 3, 0.0005)
    elif quiet > config.SILENCE_THRESHOLD:
        threshold = (peak + quiet) / 2
    else:
        threshold = max(quiet * 2.5, 0.0015)
    print(f"REO_SILENCE_THRESHOLD={threshold:.4f}")

    # Best model: the one that got the most words right
    if seen:
        best_name = seen[0][0]
        for name, label, text in seen:
            if label == "+vocab" and text.strip():
                best_name = name
                break
        if best_name != config.WHISPER_MODEL:
            print(f"REO_WHISPER_MODEL={best_name}")

    # Vocabulary hint
    if config.VOCABULARY:
        print(f"REO_VOCABULARY={config.VOCABULARY}")
    else:
        print(f"# REO_VOCABULARY=Reo,Claude,Hyderabad  (add words it gets wrong)")

    print()


if __name__ == "__main__":
    audio, levels = meter()
    verdict(levels)
    seen = transcribe(audio)
    suggest_env(levels, seen)
