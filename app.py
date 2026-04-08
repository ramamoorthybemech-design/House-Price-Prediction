from flask import Flask, render_template, request, jsonify
import joblib
import numpy as np
import pandas as pd
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

app = Flask(__name__)

# Load trained model
model = joblib.load('house_predict.pkl')

FEATURES = ['OverallQual', 'GrLivArea', 'GarageArea', 'TotalBsmtSF',
            'YearBuilt', 'LotArea', 'GarageCars', 'FullBath']

# USD to INR rate (approximate)
USD_TO_INR = 83.5

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.get_json()
        features = [
            float(data['OverallQual']),
            float(data['GrLivArea']),
            float(data['GarageArea']),
            float(data['TotalBsmtSF']),
            float(data['YearBuilt']),
            float(data['LotArea']),
            float(data['GarageCars']),
            float(data['FullBath'])
        ]
        input_df = pd.DataFrame([features], columns=FEATURES)
        prediction_usd = float(model.predict(input_df)[0])
        prediction_inr = prediction_usd * USD_TO_INR

        return jsonify({
            'success': True,
            'prediction_usd': round(prediction_usd, 2),
            'prediction_inr': round(prediction_inr, 2),
            'formatted_usd': f"${prediction_usd:,.0f}",
            'formatted_inr': f"₹{prediction_inr:,.0f}"
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/contact', methods=['POST'])
def contact():
    try:
        data = request.get_json()
        name = data.get('name', '')
        email = data.get('email', '')
        phone = data.get('phone', '')
        message = data.get('message', '')

        # Email content
        body = f"""
New Contact Form Submission - Real Estate by Ramamoorthy

Name: {name}
Email: {email}
Phone: {phone}

Message:
{message}
        """

        msg = MIMEMultipart()
        msg['From'] = 'ramamoorthybemech@gmail.com'
        msg['To'] = 'ramamoorthybemech@gmail.com'
        msg['Subject'] = f'New Inquiry from {name} - Real Estate by Ramamoorthy'
        msg.attach(MIMEText(body, 'plain'))

        # NOTE: For production, configure your Gmail App Password below
        # server = smtplib.SMTP_SSL('smtp.gmail.com', 465)
        # server.login('ramamoorthybemech@gmail.com', 'YOUR_APP_PASSWORD')
        # server.sendmail(msg['From'], msg['To'], msg.as_string())
        # server.quit()

        return jsonify({'success': True, 'message': 'Message sent successfully!'})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/stats')
def stats():
    """Return price statistics for charts"""
    df = pd.read_csv('house_price.csv')
    neighborhoods = df.groupby('Neighborhood')['SalePrice'].mean().sort_values(ascending=False).head(10)
    quality_price = df.groupby('OverallQual')['SalePrice'].mean()
    year_built = df.groupby('YearBuilt')['SalePrice'].mean()

    return jsonify({
        'neighborhoods': {
            'labels': neighborhoods.index.tolist(),
            'values': [round(v) for v in neighborhoods.values.tolist()]
        },
        'quality_price': {
            'labels': quality_price.index.tolist(),
            'values': [round(v) for v in quality_price.values.tolist()]
        },
        'year_built': {
            'labels': year_built.index.tolist()[-30:],
            'values': [round(v) for v in year_built.values.tolist()[-30:]]
        },
        'price_range': {
            'min': int(df['SalePrice'].min()),
            'max': int(df['SalePrice'].max()),
            'mean': int(df['SalePrice'].mean()),
            'median': int(df['SalePrice'].median()),
            'total_listings': len(df)
        }
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000)
