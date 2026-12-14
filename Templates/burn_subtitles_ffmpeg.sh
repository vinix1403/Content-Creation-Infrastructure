#!/usr/bin/env bash
# حرق الترجمة على الفيديو باستخدام FFmpeg.
#
# الاستخدام:
#   bash burn_subtitles_ffmpeg.sh video.mp4 video.srt video_final.mp4
#   bash burn_subtitles_ffmpeg.sh video.mp4 video.srt video_final.mp4 "Noto Naskh Arabic"
#
# الوسيط الثالث اختياري: اسم الخط. الافتراضي DejaVu Sans لأنه موجود على معظم
# الأنظمة ويدعم العربية. على ويندوز جرّب "Arial" أو "Tahoma" أو "Noto Naskh Arabic".
#
# ملاحظات عربية:
#   - ملف الترجمة يجب أن يكون بترميز UTF-8 وإلا ظهرت رموز غريبة.
#   - الحرق (burn) يعني أن الترجمة تصبح جزءًا من الصورة، فلا يمكن إطفاؤها.
#     لو أردت ترجمة يمكن إطفاؤها، استخدم -c:s mov_text بدل هذا الأمر (انظر آخر الملف).
#   - على ويندوز، المسار داخل الفلتر يحتاج شرطة مائلة أمام النقطتين: C\:/path/subs.srt

set -euo pipefail

if [ "$#" -lt 3 ]; then
  echo "الاستخدام: bash burn_subtitles_ffmpeg.sh <الفيديو> <الترجمة.srt> <الخرج.mp4> [اسم الخط]" >&2
  exit 1
fi

VIDEO="$1"
SUBS="$2"
OUT="$3"
FONT="${4:-DejaVu Sans}"

if [ ! -f "$VIDEO" ]; then echo "لا يوجد ملف فيديو: $VIDEO" >&2; exit 1; fi
if [ ! -f "$SUBS" ]; then echo "لا يوجد ملف ترجمة: $SUBS" >&2; exit 1; fi
if ! command -v ffmpeg >/dev/null 2>&1; then
  echo "FFmpeg غير مثبت. راجع Video_Automation/README.md" >&2
  exit 1
fi

# نمط الترجمة: خط واضح، حدود سوداء تُقرأ على أي خلفية، ومسافة من أسفل الصورة.
STYLE="FontName=${FONT},FontSize=22,PrimaryColour=&H00FFFFFF,OutlineColour=&H00000000,BorderStyle=1,Outline=2,Shadow=0,Alignment=2,MarginV=36"

echo "جارٍ حرق الترجمة ... (قد يستغرق وقتًا بطول الفيديو)"
ffmpeg -y -i "$VIDEO" \
  -vf "subtitles=${SUBS}:force_style='${STYLE}'" \
  -c:v libx264 -preset medium -crf 20 \
  -c:a copy \
  "$OUT"

echo "تم: $OUT"

# بديل: ترجمة قابلة للإطفاء داخل ملف MKV (بلا حرق):
# ffmpeg -y -i "$VIDEO" -i "$SUBS" -c copy -c:s srt "$OUT.mkv"
