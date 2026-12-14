#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
استخراج النص والترجمة من ملف صوت أو فيديو باستخدام faster-whisper.

الاستخدام:
    python transcribe_whisper.py --input voice.mp3
    python transcribe_whisper.py --input video.mp4 --language ar --model medium
    python transcribe_whisper.py --input voice.mp3 --model large --txt-only

المخرجات: ملف .txt بالنص، وملف .srt بالترجمة الزمنية، بجانب الملف الأصلي
أو في المجلد الذي تحدده بـ --output-dir.

التثبيت:
    pip install faster-whisper
    ويجب أن يكون FFmpeg مثبتًا على الجهاز.

ملاحظة: أول تشغيل ينزّل النموذج من الإنترنت (بضع مئات من الميجابايت).
بعد ذلك يعمل بلا إنترنت.
"""

import argparse
import os
import sys


def format_timestamp(seconds: float) -> str:
    """تحويل الثواني إلى صيغة SRT: 00:00:00,000"""
    if seconds < 0:
        seconds = 0
    millis = int(round(seconds * 1000))
    hours, millis = divmod(millis, 3600 * 1000)
    minutes, millis = divmod(millis, 60 * 1000)
    secs, millis = divmod(millis, 1000)
    return f"{hours:02d}:{minutes:02d}:{secs:02d},{millis:03d}"


def write_srt(segments, path: str) -> None:
    with open(path, "w", encoding="utf-8") as f:
        for i, seg in enumerate(segments, start=1):
            text = seg.text.strip()
            if not text:
                continue
            f.write(f"{i}\n")
            f.write(f"{format_timestamp(seg.start)} --> {format_timestamp(seg.end)}\n")
            f.write(f"{text}\n\n")


def main() -> int:
    parser = argparse.ArgumentParser(
        description="استخراج النص وملف الترجمة من ملف صوت أو فيديو."
    )
    parser.add_argument("--input", required=True, help="مسار ملف الصوت أو الفيديو")
    parser.add_argument(
        "--language",
        default=None,
        help="رمز اللغة مثل ar للعربية أو en للإنجليزية. اتركه فارغًا للكشف التلقائي.",
    )
    parser.add_argument(
        "--model",
        default="medium",
        help="حجم النموذج: tiny, base, small, medium, large-v3. الافتراضي medium.",
    )
    parser.add_argument(
        "--output-dir",
        default=None,
        help="مجلد المخرجات. الافتراضي: نفس مجلد الملف الأصلي.",
    )
    parser.add_argument(
        "--txt-only",
        action="store_true",
        help="احفظ النص فقط بلا ملف ترجمة.",
    )
    args = parser.parse_args()

    if not os.path.isfile(args.input):
        print(f"لا يوجد ملف بهذا المسار: {args.input}", file=sys.stderr)
        return 1

    try:
        from faster_whisper import WhisperModel
    except ImportError:
        print("مكتبة faster-whisper غير مثبتة. شغّل: pip install faster-whisper", file=sys.stderr)
        return 1

    print(f"تحميل النموذج: {args.model} ...")
    model = WhisperModel(args.model, device="auto", compute_type="int8")

    print("جارٍ تحويل الكلام إلى نص ...")
    segments, info = model.transcribe(
        args.input,
        language=args.language,
        vad_filter=True,  # تجاهل فترات الصمت
        beam_size=5,
    )
    segments = list(segments)  # المولّد لا يعطي شيئًا قبل قراءته كاملًا

    out_dir = args.output_dir or os.path.dirname(os.path.abspath(args.input))
    os.makedirs(out_dir, exist_ok=True)
    base = os.path.splitext(os.path.basename(args.input))[0]

    txt_path = os.path.join(out_dir, base + ".txt")
    with open(txt_path, "w", encoding="utf-8") as f:
        for seg in segments:
            text = seg.text.strip()
            if text:
                f.write(text + "\n")
    print(f"النص: {txt_path}")

    if not args.txt_only:
        srt_path = os.path.join(out_dir, base + ".srt")
        write_srt(segments, srt_path)
        print(f"الترجمة: {srt_path}")

    print(f"اللغة المكتشفة: {info.language} (ثقة {info.language_probability:.0%})")
    print(f"مدة الملف: {info.duration:.1f} ثانية")
    print("الخطوة التالية: راجع ملف الترجمة يدويًا، ثم احرقه على الفيديو بـ burn_subtitles_ffmpeg.sh")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
