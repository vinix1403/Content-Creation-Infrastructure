#!/usr/bin/env bash
# تحويل ملف نص إلى صوت WAV باستخدام Piper.
#
# الاستخدام:
#   bash tts_piper.sh script.txt voice.wav
#   bash tts_piper.sh script.txt voice.wav ar_JO-kareem-medium
#
# التثبيت:
#   pip install piper-tts
#
# تحميل صوت عربي (مرة واحدة، نحو 60 ميجابايت، يُحفظ في المجلد الحالي):
#   python3 -m piper_tts.download_voices ar_JO-kareem-medium
# قائمة الأصوات الكاملة: https://huggingface.co/rhasspy/piper-voices
#
# نصيحة: اكتب النص بجمل قصيرة، وضع نقطة في نهاية كل جملة. Piper يقرأ
# النقطة كوقفة، فتخرج الجملة مفهومة أكثر.

set -euo pipefail

if [ "$#" -lt 2 ]; then
  echo "الاستخدام: bash tts_piper.sh <ملف النص> <ملف الصوت.wav> [اسم الصوت]" >&2
  exit 1
fi

TEXT="$1"
OUT="$2"
VOICE="${3:-ar_JO-kareem-medium}"

if [ ! -f "$TEXT" ]; then echo "لا يوجد ملف نص: $TEXT" >&2; exit 1; fi
if ! python3 -c "import piper_tts" >/dev/null 2>&1; then
  echo "piper غير مثبت. شغّل: pip install piper-tts" >&2
  exit 1
fi

echo "جارٍ توليد الصوت بالصوت: $VOICE"
python3 -m piper_tts -m "$VOICE" -f "$OUT" --input-file "$TEXT"
echo "تم: $OUT"

# لإخراج أسرع أو أبطأ: --length-scale 1.1 (أبطأ) أو 0.9 (أسرع)
# لو الأصوات في مجلد آخر: --data-dir models
