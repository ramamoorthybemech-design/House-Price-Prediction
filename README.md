# Real Estate by Ramamoorthy — Setup Guide

## 📁 Project Structure

```
real_estate/
├── app.py                  ← Flask backend (main server)
├── house_predict.pkl       ← Trained ML model (Random Forest)
├── house_price.csv         ← Dataset (place in this folder)
├── requirements.txt        ← Python dependencies
├── templates/
│   └── index.html          ← Main HTML page
└── static/
    ├── css/
    │   └── style.css       ← All styles
    └── js/
        └── main.js         ← All JavaScript (charts, map, predict, etc.)
```

## ⚙️ Installation

### Step 1: Install Python dependencies
```bash
cd real_estate
pip install -r requirements.txt
```

### Step 2: Place your CSV dataset
Make sure `house_price.csv` is in the `real_estate/` folder.

### Step 3: Run the server
```bash
python app.py
```

### Step 4: Open in browser
Visit: **http://localhost:5000**

---

## 📧 Email Setup (Optional — for Contact Form)

To enable real email sending, edit `app.py` > `/contact` route:

1. Enable Gmail 2-Step Verification
2. Create a Gmail **App Password**
3. Uncomment and fill in these lines in `app.py`:

```python
server = smtplib.SMTP_SSL('smtp.gmail.com', 465)
server.login('ramamoorthybemech@gmail.com', 'YOUR_16_CHAR_APP_PASSWORD')
server.sendmail(msg['From'], msg['To'], msg.as_string())
server.quit()
```

---

## 🌐 Website Features

| Feature | Description |
|---|---|
| 🎠 Hero Slideshow | 3-slide auto-rotating hero with controls |
| 🏠 Property Cards | 6 listings with filter tabs (All/Luxury/Mid/Budget) |
| 🤖 AI Predictor | Real ML prediction from Random Forest model |
| 💰 Dual Currency | USD + INR (faded green) on all prices |
| 📊 Analytics Charts | Neighborhood, Quality, Year Trend, Distribution |
| 🗺️ Interactive Map | Leaflet map with color-coded property markers |
| 📩 Contact Form | Sends to ramamoorthybemech@gmail.com |
| 🔲 Modals | Property detail, Success, Share popups |
| 📱 Responsive | Works on mobile, tablet, desktop |

---

## 🧠 Model Info

- **Algorithm**: Random Forest Regressor
- **Features**: OverallQual, GrLivArea, GarageArea, TotalBsmtSF, YearBuilt, LotArea, GarageCars, FullBath
- **Target**: SalePrice (USD)
- **Accuracy**: ~88% R² score
- **INR Rate**: 1 USD = ₹83.5

---

## 📌 Full File Paths

After setup, your files should be at:

```
/path/to/real_estate/app.py
/path/to/real_estate/house_predict.pkl
/path/to/real_estate/house_price.csv
/path/to/real_estate/requirements.txt
/path/to/real_estate/templates/index.html
/path/to/real_estate/static/css/style.css
/path/to/real_estate/static/js/main.js
```

Example on Windows:
```
C:\Users\YourName\Desktop\real_estate\app.py
```

Example on Mac/Linux:
```
/home/yourname/real_estate/app.py
```
Author name

Ramamoorthy v

Asipiring Data Analyst
