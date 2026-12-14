#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
إزالة خلفية الصور باستخدام rembg، لصورة واحدة أو لمجلد كامل.

الاستخدام:
    python remove_background_rembg.py --input photo.jpg
    python remove_background_rembg.py --input photos/ --output-dir clean/
    python remove_background_rembg.py --input photos/ --output-dir clean/ --bg white

المخرجات: ملفات PNG بخلفية شفافة.

التثبيت:
    pip install rembg pillow

ملاحظة: أول تشغيل ينزّل نموذجًا صغيرًا (نحو 170 ميجابايت) من الإنترنت.
لا يحتاج حسابًا ولا مفتاح API. بعد ذلك يعمل بلا إنترنت.
"""

import argparse
import os
import sys

IMAGE_EXTS = (".jpg", ".jpeg", ".png", ".webp", ".bmp")


def main() -> int:
    parser = argparse.ArgumentParser(description="إزالة خلفية الصور.")
    parser.add_argument("--input", required=True, help="ملف صورة أو مجلد صور")
    parser.add_argument("--output-dir", default=None, help="مجلد المخرجات. الافتراضي: مجلد باسم clean بجانب المدخل")
    parser.add_argument(
        "--bg",
        default=None,
        help="لون خلفية بديل بدل الشفافية: white أو black أو رمز لون مثل #102030",
    )
    args = parser.parse_args()

    try:
        from PIL import Image
        from rembg import remove
    except ImportError:
        print("مكتبة ناقصة. شغّل: pip install rembg pillow", file=sys.stderr)
        return 1

    if os.path.isdir(args.input):
        files = sorted(
            os.path.join(args.input, f)
            for f in os.listdir(args.input)
            if f.lower().endswith(IMAGE_EXTS)
        )
    elif os.path.isfile(args.input):
        files = [args.input]
    else:
        print(f"لا يوجد مسار بهذا الاسم: {args.input}", file=sys.stderr)
        return 1

    if not files:
        print("لا توجد صور في هذا المسار.", file=sys.stderr)
        return 1

    out_dir = args.output_dir or os.path.join(
        args.input if os.path.isdir(args.input) else os.path.dirname(os.path.abspath(args.input)),
        "clean",
    )
    os.makedirs(out_dir, exist_ok=True)

    for i, path in enumerate(files, start=1):
        name = os.path.splitext(os.path.basename(path))[0] + ".png"
        dst = os.path.join(out_dir, name)
        print(f"[{i}/{len(files)}] {os.path.basename(path)}")
        image = Image.open(path)
        result = remove(image)

        if args.bg:
            color = {"white": (255, 255, 255, 255), "black": (0, 0, 0, 255)}.get(
                args.bg.lower(), args.bg
            )
            background = Image.new("RGBA", result.size, color)
            background.alpha_composite(result.convert("RGBA"))
            result = background.convert("RGB")

        result.save(dst)

    print(f"تم. الصور في: {out_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
