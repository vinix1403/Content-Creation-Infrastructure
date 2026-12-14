# Audio — الصوت

هذا المجلد يغطي ثلاث مهام: تحويل النص إلى صوت، تنظيف الصوت، وتحويل الكلام إلى نص.

## أولًا: تحويل النص إلى صوت

### Piper (piper1-gpl)
- **ماذا يفعل:** يحوّل النص إلى كلام بشري طبيعي داخل جهازك، بسرعة عالية حتى على معالج عادي.
- **الرخصة:** GPL-3.0
- **الرابط:** https://github.com/OHF-Voice/piper1-gpl
- **التثبيت:** `pip install piper-tts`
- **الاستخدام:** نزّل صوتًا عربيًا أولًا، ثم حوّل النص:
  ```bash
  python3 -m piper_tts.download_voices ar_JO-kareem-medium
  python3 -m piper_tts -m ar_JO-kareem-medium -f out.wav --input-file script.txt
  ```
  قائمة الأصوات تضم العربية تحت `ar` في https://huggingface.co/rhasspy/piper-voices
- **ملاحظة:** المستودع القديم `rhasspy/piper` توقف عن التحديث، وهذا هو خليفته الرسمي.

### espeak-ng
- **ماذا يفعل:** محوّل نص إلى كلام قديم وخفيف جدًا، يعمل على أي جهاز تقريبًا. صوته آلي وليس طبيعيًا، لكنه مفيد للتجربة السريعة ولغات كثيرة.
- **الرخصة:** GPL-3.0
- **الرابط:** https://github.com/espeak-ng/espeak-ng
- **التثبيت:** `sudo apt install espeak-ng` (ويندوز وماك: من صفحة الإصدارات في المستودع)
- **الاستخدام:** `espeak-ng -v ar -f script.txt -w out.wav`

### Kokoro
- **ماذا يفعل:** نموذج صوت حديث، صوته من أفضل ما يوجد مجانًا، وحجمه صغير.
- **الرخصة:** Apache-2.0
- **الرابط:** https://github.com/hexgrad/kokoro
- **التثبيت:** اتبع خطوات المستودع (Python). التحديثات فيه متباعدة، لكنه يعمل.
- **ملاحظة مهمة:** أصواته الحالية للغات أخرى غير العربية. للنص العربي استخدم Piper أو espeak-ng.

## ثانيًا: تنظيف الصوت

### Audacity
- **ماذا يفعل:** برنامج تحرير صوت كامل: تقطيع، إزالة ضجيج، موازنة مستوى الصوت، تصدير WAV أو MP3.
- **الرخصة:** GPL-2.0 أو أحدث
- **الرابط:** https://github.com/audacity/audacity
- **التثبيت:** من https://www.audacityteam.org/download/ أو `sudo apt install audacity`
- **الاستخدام:** ابدأ بـ Effect ← Noise Reduction: اختر ثانية من الصمت في التسجيل، ثم طبّق التنظيف.

### Pedalboard
- **ماذا يفعل:** مكتبة Python لمؤثرات الصوت. تفعل بالكود ما تفعله في Audacity: تصفية، ضغط، موازنة، ورجوع الصدى.
- **الرخصة:** GPL-3.0
- **الرابط:** https://github.com/spotify/pedalboard
- **التثبيت:** `pip install pedalboard`
- **الاستخدام:** مفيد إذا أردت تنظيف عشرات الملفات مرة واحدة بدل ملف ملف.

### RNNoise
- **ماذا يفعل:** يزيل ضجيج الخلفية من الكلام (مروحة، شارع، همهمة) اعتمادًا على شبكة عصبية صغيرة وسريعة.
- **الرخصة:** BSD-3-Clause
- **الرابط:** https://github.com/xiph/rnnoise
- **التثبيت:** مكتبة C، تُبنى من المصدر حسب تعليمات المستودع. استخدمها إذا كان التنظيف في Audacity غير كافٍ.

## ثالثًا: تحويل الكلام إلى نص

### Whisper (openai/whisper)
- **ماذا يفعل:** يستخرج النص من ملف صوت أو فيديو، ويدعم العربية. يعطيك ملف نص وملف ترجمة زمنية (SRT).
- **الرخصة:** MIT
- **الرابط:** https://github.com/openai/whisper
- **التثبيت:** `pip install -U openai-whisper` (يحتاج FFmpeg)
- **الاستخدام:** `whisper my_audio.mp3 --language Arabic --model medium`
- **ملاحظة:** النموذج `large` أدق مع العربية، و`small` أسرع. ابدأ بـ `medium`.

### faster-whisper
- **ماذا يفعل:** نفس Whisper لكن أسرع بكثير وبذاكرة أقل، مبني على CTranslate2.
- **الرخصة:** MIT
- **الرابط:** https://github.com/SYSTRAN/faster-whisper
- **التثبيت:** `pip install faster-whisper`
- **الاستخدام:** هو المحرّك الذي يستخدمه القالب `Templates/transcribe_whisper.py`، لأنه الأسرع على المعالج العادي.

### whisper.cpp
- **ماذا يفعل:** نفس Whisper مكتوبًا بـ C++، يعمل بلا Python، ومحسّن للمعالج وكرت الرسومات.
- **الرخصة:** MIT
- **الرابط:** https://github.com/ggml-org/whisper.cpp
- **التثبيت:** اتبع خطوات cmake في المستودع.
- **الاستخدام:** مناسب لو أردت تشغيل الترجمة على جهاز ضعيف أو داخل برنامج آخر.

### WhisperX
- **ماذا يفعل:** Whisper مع توقيت لكل كلمة، وفصل المتحدثين. هذا ما تحتاجه لترجمة تظهر كلمة بكلمة بدقة.
- **الرخصة:** BSD-2-Clause
- **الرابط:** https://github.com/m-bain/whisperX
- **التثبيت:** اتبع خطوات المستودع (Python و PyTorch).
- **الاستخدام:** استخدمه عندما تكون الترجمة التلقائية العادية غير متزامنة مع الصوت.

## القوالب المرتبطة

- `Templates/transcribe_whisper.py`: يستخرج النص والترجمة من أي ملف صوت أو فيديو.
- `Templates/tts_piper.sh`: يحوّل ملف نص إلى ملف WAV بصوت Piper.
