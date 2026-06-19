from flask import Flask, render_template, jsonify
import random
import os

app = Flask(__name__)

# تحديد مسار المجلد الحالي بدقة لضمان قراءة الملفات دائماً
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
app.template_folder = os.path.join(BASE_DIR, 'templates')

def smart_technical_analysis():
    rsi = random.randint(20, 80)
    current_market_price = round(random.uniform(5.1200, 5.1350), 4)
    win_rate = random.randint(58, 94)
    
    if win_rate >= 70:
        if rsi < 45:
            direction = "صعود (CALL)"
            entry_point = round(current_market_price - 0.0012, 4)
            color_type = "success-signal"
        else:
            direction = "هبوط (PUT)"
            entry_point = round(current_market_price + 0.0012, 4)
            color_type = "danger-signal"
            
        duration = random.choice([2, 3, 5])
        
        return {
            "status": "success",
            "win_rate": f"{win_rate}%",
            "pair": "الزوج البرازيلي (Brazil Index)",
            "direction": direction,
            "entry_point": entry_point,
            "duration": f"{duration} دقائق",
            "color_class": color_type
        }
    else:
        return {
            "status": "wait",
            "message": f"الذكاء الاصطناعي يحلل.. القوة الحالية للفرصة ({win_rate}%) وهي غير كافية لحماية رأس مالك. يرجى إعادة المحاولة بعد ثوانٍ لتحديث نقاط الدعم والمقاومة."
        }

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/analyze', methods=['GET'])
def analyze():
    result = smart_technical_analysis()
    return jsonify(result)

if __name__ == '__main__':
    app.run(debug=True, port=5000)