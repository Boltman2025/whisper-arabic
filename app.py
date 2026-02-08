from flask import Flask, request, jsonify
import whisper
import os

app = Flask(__name__)

@app.route('/')
def home():
    return "🎧 خدمة تحويل الصوت إلى نص تعمل!"

@app.route('/transcribe', methods=['POST'])
def transcribe():
    file = request.files['file']
    
    # حفظ الملف
    file.save("temp_audio.mp3")
    
    # تحميل النموذج
    model = whisper.load_model("tiny")  # سريع للاختبار
    
    # التحويل
    result = model.transcribe("temp_audio.mp3", language="ar")
    
    # حذف الملف المؤقت
    os.remove("temp_audio.mp3")
    
    return jsonify({
        "text": result["text"],
        "success": True
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)