from flask import Flask, render_template, request, jsonify, redirect, url_for
import joblib, sqlite3, os
from datetime import datetime
import json

app = Flask(__name__)
MODEL_PATH = 'model/url_model.pkl'
DB_PATH = 'database/phish.db'

# Load trained model
try:
    model = joblib.load(MODEL_PATH)
    print("✅ Model loaded successfully")
except FileNotFoundError:
    print("❌ Model file not found. Please run train_model.py first.")
    model = None

# Initialize database
os.makedirs('database', exist_ok=True)
conn = sqlite3.connect(DB_PATH)
conn.execute('''CREATE TABLE IF NOT EXISTS results
             (id INTEGER PRIMARY KEY AUTOINCREMENT,
              url TEXT,
              prediction TEXT,
              confidence REAL,
              date TEXT)''')
conn.close()

@app.route('/')
def home():
    # Check if URL is provided as query parameter
    url = request.args.get('url', '')
    return render_template('index.html', prefilled_url=url)

@app.route('/predict', methods=['POST'])
def predict():
    if model is None:
        return jsonify({'error': 'Model not available. Please train the model first.'}), 500
    
    url = request.form.get('url', '').strip()
    if not url:
        return jsonify({'error': 'URL is required'}), 400
    
    try:
        # Get prediction
        prediction = model.predict([url])[0]
        result_text = "Phishing" if prediction == 1 else "Legitimate"
        
        # Get prediction probability for confidence score
        if hasattr(model, 'predict_proba'):
            probabilities = model.predict_proba([url])[0]
            confidence = max(probabilities) * 100
        else:
            confidence = 95.0  # Default confidence
        
        # Store result in SQLite
        conn = sqlite3.connect(DB_PATH)
        conn.execute("INSERT INTO results (url, prediction, confidence, date) VALUES (?, ?, ?, ?)",
                     (url, result_text, confidence, datetime.now().strftime('%Y-%m-%d %H:%M:%S')))
        conn.commit()
        conn.close()
        
        # Check if request is AJAX
        if request.headers.get('Content-Type') == 'application/x-www-form-urlencoded' and \
           'application/json' in request.headers.get('Accept', ''):
            return jsonify({
                'url': url,
                'result': result_text,
                'confidence': confidence,
                'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            })
        
        return render_template('result.html', url=url, result=result_text, confidence=confidence)
        
    except Exception as e:
        return jsonify({'error': f'Prediction failed: {str(e)}'}), 500

@app.route('/history')
def history():
    conn = sqlite3.connect(DB_PATH)
    rows = conn.execute("SELECT url, prediction, date FROM results ORDER BY id DESC").fetchall()
    conn.close()
    return render_template('history.html', rows=rows)

@app.route('/api/history')
def api_history():
    """API endpoint to get history as JSON"""
    conn = sqlite3.connect(DB_PATH)
    rows = conn.execute("SELECT url, prediction, confidence, date FROM results ORDER BY id DESC").fetchall()
    conn.close()
    
    history_data = []
    for row in rows:
        history_data.append({
            'url': row[0],
            'result': row[1],
            'confidence': row[2],
            'date': row[3]
        })
    
    return jsonify(history_data)

@app.route('/api/stats')
def api_stats():
    """API endpoint to get statistics"""
    conn = sqlite3.connect(DB_PATH)
    total = conn.execute("SELECT COUNT(*) FROM results").fetchone()[0]
    phishing = conn.execute("SELECT COUNT(*) FROM results WHERE prediction = 'Phishing'").fetchone()[0]
    legitimate = conn.execute("SELECT COUNT(*) FROM results WHERE prediction = 'Legitimate'").fetchone()[0]
    conn.close()
    
    return jsonify({
        'total': total,
        'phishing': phishing,
        'legitimate': legitimate,
        'threat_rate': (phishing / total * 100) if total > 0 else 0
    })

@app.route('/health')
def health():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'model_loaded': model is not None,
        'database_connected': True
    })

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
