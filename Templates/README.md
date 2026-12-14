# Templates — قوالب جاهزة للتشغيل

كل قالب هنا يعمل بأمر واحد. لا تحتاج تعديل الكود، فقط مرّر أسماء الملفات.

| القالب | ماذا يفعل | يحتاج |
|---|---|---|
| `transcribe_whisper.py` | يستخرج النص وملف ترجمة SRT من أي صوت أو فيديو | `pip install faster-whisper` + FFmpeg |
| `burn_subtitles_ffmpeg.sh` | يحرق ملف الترجمة على الفيديو | FFmpeg |
| `slideshow_moviepy.py` | يبني فيديو من صور ثابتة وتعليق صوتي | `pip install moviepy` + FFmpeg |
| `remove_background_rembg.py` | يزيل خلفية صورة أو مجلد صور كامل | `pip install rembg pillow` |
| `tts_piper.sh` | يحوّل ملف نص إلى صوت WAV | `pip install piper-tts` + صوت Piper |

## التثبيت مرة واحدة

```bash
pip install -r requirements.txt
```

ثم ثبّت FFmpeg بشكل منفصل (انظر `README.md` الرئيسي).

## الترتيب الذي نعمل به عادة

1. **الصوت أولًا.** سجّل التعليق أو ولّده بـ `tts_piper.sh`.
2. **الصور.** ولّدها في `Visuals`، وأزل خلفيتها بـ `remove_background_rembg.py` إن احتجت.
3. **الفيديو.** اجمع الصور والصوت بـ `slideshow_moviepy.py`.
4. **الترجمة.** استخرجها من الفيديو بـ `transcribe_whisper.py`.
5. **المراجعة.** افتح ملف `.srt` وصحّحه يدويًا. الترجمة الآلية تحتاج مراجعة بشرية دائمًا.
6. **الحرق.** `burn_subtitles_ffmpeg.sh` لإخراج الفيديو النهائي.

## أمثلة كاملة

```bash
# 1) نص إلى صوت
bash Templates/tts_piper.sh script.txt voice.wav

# 2) صور + صوت = فيديو عمودي
python Templates/slideshow_moviepy.py --images photos/ --audio voice.wav --out video.mp4 --size 1080x1920

# 3) ترجمة الفيديو
python Templates/transcribe_whisper.py --input video.mp4 --language ar --model medium

# 4) بعد تصحيح video.srt يدويًا
bash Templates/burn_subtitles_ffmpeg.sh video.mp4 video.srt video_final.mp4

# 5) إزالة خلفية كل صور مجلد
python Templates/remove_background_rembg.py --input photos/ --output-dir photos_clean/
```

## ملاحظات مهمة

- **الأول تشغيل دائمًا أبطأ.** النماذج تُنزَّل مرة واحدة، ثم تعمل بلا إنترنت.
- **الملفات كبيرة.** فيديو واحد بجودة عالية قد يستهلك مئات الميجابايت. احذف الملفات الوسيطة بعد الانتهاء.
- **لا ترفع ملفاتك الشخصية إلى هذا المستودع.** مجلد المخرجات مستثنى في `.gitignore`.
- **الأوامر تفترض أنك في جذر المستودع.** أي أن `Templates/...` مسار صحيح من مكانك الحالي.
