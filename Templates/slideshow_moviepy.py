#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
بناء فيديو من صور ثابتة وتعليق صوتي باستخدام MoviePy.

الاستخدام:
    python slideshow_moviepy.py --images photos/ --audio voice.wav --out video.mp4
    python slideshow_moviepy.py --images photos/ --audio voice.wav --out video.mp4 --size 1080x1920
    python slideshow_moviepy.py --images photos/ --audio voice.wav --out video.mp4 --per-image 6

كيف يعمل:
  - يقرأ الصور من المجلد بالترتيب الأبجدي.
  - يقسم مدة الصوت على عدد الصور، فتنتهي آخر صورة مع آخر كلمة.
  - يحفظ نسبة الصورة الأصلية ويضعها في منتصف إطار أسود، فلا تتشوه الصور.

التثبيت:
    pip install moviepy
    ويجب أن يكون FFmpeg مثبتًا على الجهاز.

تنبيه: هذا القالب مكتوب لواجهة MoviePy 2. لو كانت نسختك 1.x فبدّل
with_duration بـ set_duration و resized بـ resize و subclipped بـ subclip.
"""

import argparse
import os
import sys

IMAGE_EXTS = (".jpg", ".jpeg", ".png", ".webp", ".bmp")


def main() -> int:
    parser = argparse.ArgumentParser(description="فيديو من صور وصوت.")
    parser.add_argument("--images", required=True, help="مجلد الصور")
    parser.add_argument("--audio", required=True, help="ملف الصوت")
    parser.add_argument("--out", required=True, help="ملف الفيديو الناتج")
    parser.add_argument("--size", default="1280x720", help="مقاس الإطار مثل 1080x1920. الافتراضي 1280x720")
    parser.add_argument("--per-image", type=float, default=None, help="مدة كل صورة بالثواني. الافتراضي: قسمة الصوت على الصور")
    parser.add_argument("--fps", type=int, default=30, help="عدد الإطارات في الثانية. الافتراضي 30")
    args = parser.parse_args()

    try:
        from moviepy import (
            AudioFileClip,
            ColorClip,
            CompositeVideoClip,
            ImageClip,
            concatenate_videoclips,
        )
    except ImportError:
        print("مكتبة moviepy غير مثبتة. شغّل: pip install moviepy", file=sys.stderr)
        return 1

    if not os.path.isdir(args.images):
        print(f"لا يوجد مجلد صور: {args.images}", file=sys.stderr)
        return 1
    if not os.path.isfile(args.audio):
        print(f"لا يوجد ملف صوت: {args.audio}", file=sys.stderr)
        return 1

    files = sorted(
        os.path.join(args.images, f)
        for f in os.listdir(args.images)
        if f.lower().endswith(IMAGE_EXTS)
    )
    if not files:
        print("المجلد لا يحتوي صورًا.", file=sys.stderr)
        return 1

    width, height = (int(x) for x in args.size.lower().split("x"))
    audio = AudioFileClip(args.audio)
    per_image = args.per_image if args.per_image else audio.duration / len(files)

    print(f"{len(files)} صورة، مدة الصوت {audio.duration:.1f} ثانية، كل صورة {per_image:.1f} ثانية")

    clips = []
    for path in files:
        img = ImageClip(path).with_duration(per_image)
        # نلائم الصورة مع الإطار مع الحفاظ على نسبتها
        if img.w / img.h > width / height:
            img = img.resized(width=width)
        else:
            img = img.resized(height=height)
        background = ColorClip(size=(width, height), color=(0, 0, 0)).with_duration(per_image)
        clips.append(
            CompositeVideoClip([background, img.with_position("center")], size=(width, height))
        )

    video = concatenate_videoclips(clips, method="compose")

    # لو الصوت أطول من مجموع الصور، نقصّه على طول الفيديو
    if audio.duration > video.duration:
        audio = audio.subclipped(0, video.duration)

    video = video.with_audio(audio)

    print("جارٍ كتابة الفيديو ...")
    video.write_videofile(args.out, fps=args.fps, codec="libx264", audio_codec="aac")
    print(f"تم: {args.out}")
    print("الخطوة التالية: استخرج الترجمة بـ transcribe_whisper.py أو احرق ترجمة جاهزة.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
