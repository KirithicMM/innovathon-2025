# Innavathon 2025 - Complete Project

## 📁 Folder Structure

```
innavathon-2025/
├── index.html              # Main HTML file
├── assets/
│   ├── css/
│   │   └── style.css      # All CSS styles
│   ├── js/
│   │   └── main.js        # JavaScript & GSAP animations
│   └── images/
│       └── logo.png       # Add your logo here (60x60px recommended)
├── backend/
│   ├── main.py            # FastAPI backend
│   ├── requirements.txt   # Python dependencies
│   ├── .env.example       # Environment variables template
│   └── innavathon.db     # SQLite database (auto-created)
└── README.md              # This file
```

## 🚀 Quick Start

### Frontend Setup

1. **Add your logo:**
   - Place your logo image at: `assets/images/logo.png`
   - Recommended size: 60x60 pixels

2. **Run the website:**
   
   **Option A - Python:**
   ```bash
   python -m http.server 8080
   ```
   
   **Option B - Node.js:**
   ```bash
   npx http-server -p 8080
   ```
   
   **Option C - VS Code:**
   - Install "Live Server" extension
   - Right-click `index.html` → "Open with Live Server"

3. **Open in browser:**
   ```
   http://localhost:8080
   ```

### Backend Setup

1. **Navigate to backend folder:**
   ```bash
   cd backend
   ```

2. **Create virtual environment:**
   ```bash
   # Windows
   python -m venv venv
   venv\Scripts\activate

   # Linux/Mac
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Get Web3Forms API Key:**
   - Visit: https://web3forms.com/
   - Sign up for free
   - Create a new form
   - Copy your Access Key

5. **Create `.env` file:**
   ```bash
   # Copy the example file
   cp .env.example .env
   
   # Edit .env and add your Web3Forms key:
   WEB3FORMS_ACCESS_KEY=your_actual_key_here
   ```

6. **Run the server:**
   ```bash
   python main.py
   ```
   
   API will be available at: `http://localhost:8000`

## 📊 API Endpoints

- `GET /` - API info
- `POST /api/register` - Register a team
- `GET /api/registrations/count` - Get total registrations
- `GET /api/registrations/stats` - Get detailed statistics
- `GET /api/health` - Health check
- `GET /docs` - Interactive API documentation (Swagger UI)

## 🎨 Customization

### Change Event Date
In `assets/js/main.js` (line 44):
```javascript
const targetDate = new Date("December 31, 2025 23:59:59").getTime();
```

### Update Colors
In `assets/css/style.css` (line 8-15):
```css
:root {
  --primary-color: #6a1b9a;
  --secondary-color: #8e24aa;
  --accent-color: #ab47bc;
  /* ... modify these values ... */
}
```

### Update Contact Info
In `index.html` - Contact section (around line 390)

## 📧 Email Notifications

The system sends two emails on each registration:
1. **Admin notification** - To your Web3Forms registered email
2. **Participant confirmation** - To the registrant's email

Customize email templates in `backend/main.py`:
- Admin email: `send_to_web3forms()` function (line 140)
- Participant email: `send_confirmation_email()` function (line 200)

## 🗄️ View Database

**Option 1 - Python:**
```python
import sqlite3
conn = sqlite3.connect('backend/innavathon.db')
cursor = conn.cursor()
cursor.execute("SELECT * FROM registrations")
for row in cursor.fetchall():
    print(row)
conn.close()
```

**Option 2 - DB Browser:**
- Download: https://sqlitebrowser.org/
- Open `backend/innavathon.db`

## 🐛 Troubleshooting

### Frontend Issues
- **Countdown not working:** Check browser console for JavaScript errors
- **Animations not working:** Verify GSAP CDN links are loading

### Backend Issues
- **ModuleNotFoundError:** Run `pip install -r requirements.txt`
- **Port already in use:** Change port in `main.py` or kill the process
- **Database errors:** Delete `innavathon.db` and restart server

### Email Issues
- **Not receiving emails:** 
  - Verify Web3Forms key in `.env`
  - Check spam folder
  - Check Web3Forms dashboard for errors

## 📦 Production Deployment

### Frontend
- **Netlify/Vercel:** Connect GitHub repo and deploy
- **GitHub Pages:** Enable in repository settings

### Backend
- **Railway.app:** Import repo, add environment variables
- **Heroku:** `heroku create` && `git push heroku main`
- **DigitalOcean/AWS:** Deploy with Gunicorn

## 📝 Features

✅ Modern, responsive design
✅ GSAP animations
✅ Countdown timer
✅ Registration form with validation
✅ Email notifications (admin + participant)
✅ SQLite database
✅ FastAPI backend with REST API
✅ Statistics dashboard endpoints
✅ Mobile-friendly navigation
✅ Cross-browser compatible

## 📞 Support

Email: info@combosquare.in
Phone: +91 98765 43210

## 📄 License

© 2025 Innavathon | Conducted by ComboSquare

---

**Created with ❤️ for Innavathon 2025**
