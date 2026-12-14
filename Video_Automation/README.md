# Video_Automation — تجميع الفيديو والترجمة

هنا تتحول الصور والصوت إلى فيديو واحد، وتُضاف الترجمة وتُحرق على الصورة.

## تجميع الفيديو

### FFmpeg
- **ماذا يفعل:** المحرّك الذي يقوم بكل شيء في الصوت والفيديو: قص، دمج، ضغط، تحويل صيغ، إضافة ترجمة، استخراج صوت. بلا واجهة، بالأوامر.
- **الرخصة:** حر (LGPL/GPL حسب نسخة البناء)
- **الرابط:** https://github.com/FFmpeg/FFmpeg
- **التثبيت:** ويندوز من https://ffmpeg.org/download.html (وأضف مجلده إلى PATH)، ماك `brew install ffmpeg`، لينكس `sudo apt install ffmpeg`
- **الاستخدام:** هو الأداة الوحيدة التي تحتاجها في معظم خطوات الفيديو، وهو أساس MoviePy أيضًا.
- **القالب:** `Templates/burn_subtitles_ffmpeg.sh`

### MoviePy
- **ماذا يفعل:** مكتبة Python لتركيب الفيديو بالكود: صور تتحول إلى مشاهد، صوت يُضاف، مشاهد تُلصق، نص يُكتب.
- **الرخصة:** MIT
- **الرابط:** https://github.com/Zulko/moviepy
- **التثبيت:** `pip install moviepy`
- **الاستخدام:** الأسهل لمن يريد فيديو من صور ثابتة وتعليق صوتي بلا فتح برنامج مونتاج.
- **القالب:** `Templates/slideshow_moviepy.py`
- **تنبيه:** MoviePy 2 صدر بواجهة برمجية جديدة. القالب مكتوب لها. لو كانت نسختك 1.x، بدّل `with_duration` بـ `set_duration` و`resized` بـ `resize`.

## الترجمة

### SubtitleEdit
- **ماذا يفعل:** برنامج لتحرير ملفات الترجمة: تصحيح النص، ضبط التوقيت، ترجمة، تقسيم الأسطر الطويلة.
- **الرخصة:** MIT
- **الرابط:** https://github.com/SubtitleEdit/subtitleedit
- **التثبيت:** نزّل الملف التنفيذي من صفحة الإصدارات في المستودع (يعمل على ويندوز).
- **الاستخدام:** افتح ملف `.srt` الذي خرج من Whisper، وصحّح الأخطاء والتوقيت يدويًا قبل الحرق. الترجمة الآلية تحتاج مراجعة بشرية دائمًا.

### WhisperX
- **ماذا يفعل:** يعطيك توقيتًا دقيقًا لكل كلمة، فتظهر الترجمة متزامنة مع الصوت بدل كتل طويلة.
- **الرخصة:** BSD-2-Clause
- **الرابط:** https://github.com/m-bain/whisperX
- **التثبيت:** موضّح في `Audio/README.md`.

## إضافة أخرى مفيدة

### yt-dlp
- **ماذا يفعل:** ينزّل فيديو أو صوتًا من مواقع كثيرة، لتحصل على مادة مرجعية أو مقطع تحتاج تقطيعه.
- **الرخصة:** Unlicense (ملك عام)
- **الرابط:** https://github.com/yt-dlp/yt-dlp
- **التثبيت:** `pip install -U yt-dlp`
- **الاستخدام:** `yt-dlp -f "bv*+ba/b" <URL>`
- **تنبيه:** استخدمه فقط فيما يحق لك تنزيله.

## الطريقة المختصرة من الصفر إلى فيديو

```bash
# 1) صور + تعليق صوتي = فيديو
python Templates/slideshow_moviepy.py --images photos/ --audio voice.wav --out video.mp4

# 2) استخراج الترجمة من الفيديو نفسه
python Templates/transcribe_whisper.py --input video.mp4 --language ar

# 3) راجع الترجمة يدويًا في SubtitleEdit، ثم احرقها على الفيديو
bash Templates/burn_subtitles_ffmpeg.sh video.mp4 video.srt video_final.mp4
```
