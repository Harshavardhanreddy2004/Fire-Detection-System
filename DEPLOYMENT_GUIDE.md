# 🚀 DEPLOYMENT GUIDE - FIRE DETECTION SYSTEM

## FREE DEPLOYMENT OPTIONS

### ✅ **Option 1: PythonAnywhere (RECOMMENDED - Easiest)**

**Steps:**

1. **Sign Up**
   - Go to https://www.pythonanywhere.com/
   - Click "Sign Up for free account"
   - Create account with email

2. **Create Web App**
   - Dashboard → New Web App → Django
   - Python 3.x → Blank Django project

3. **Upload Code**
   - Go to Files tab
   - Upload your entire project folder
   - Or use Git Console to clone from GitHub

4. **Configure WSGI**
   - Edit WSGI configuration file
   - Point to your Django settings

5. **Update Settings.py**
   ```python
   # In fire_detection_backend/settings.py
   ALLOWED_HOSTS = ['yourusername.pythonanywhere.com', 'localhost']
   DEBUG = False  # Production mode
   STATIC_ROOT = '/home/yourusername/mysite/static'
   ```

6. **Run Migrations**
   ```bash
   python manage.py migrate
   ```

7. **Reload Web App**
   - Click Reload button in Web app tab
   - Access: https://yourusername.pythonanywhere.com/

---

### ✅ **Option 2: Render (Modern & Free)**

**Steps:**

1. **Push to GitHub**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git push -u origin main
   ```

2. **Connect to Render**
   - Go to https://render.com/
   - Click "New +" → "Web Service"
   - Connect GitHub repository
   - Select your project

3. **Configure**
   - **Build Command**: `pip install -r requirements.txt && python manage.py migrate`
   - **Start Command**: `gunicorn fire_detection_backend.wsgi:application`
   - **Environment Variables**: Add SECRET_KEY, DEBUG=False

4. **Deploy**
   - Click Deploy
   - Your app will be live at: https://your-app-name.onrender.com

**Note**: Add to requirements.txt:
```
gunicorn==21.2.0
whitenoise==6.6.0
```

---

### ✅ **Option 3: Railway (Simple & Generous)**

**Steps:**

1. **Push to GitHub** (same as above)

2. **Connect to Railway**
   - Go to https://railway.app/
   - Click "New Project" → "Deploy from GitHub"
   - Select your repo

3. **Add Environment Variables**
   - Go to Variables tab
   - Add: `SECRET_KEY`, `DEBUG=false`, `DATABASE_URL`

4. **Deploy**
   - Railway auto-deploys when you push to GitHub
   - View logs in Dashboard

---

### ✅ **Option 4: Oracle Cloud (Truly Free Forever)**

**Advantages:**
- 2 free ARM-based VMs (always)
- Free MySQL/PostgreSQL database
- 1TB monthly bandwidth
- **Truly free** (not time-limited)

**Setup** (More technical):
1. Create Oracle Cloud account
2. Create Compute Instance (Ubuntu)
3. SSH into instance
4. Clone your GitHub repo
5. Install Python, MySQL client
6. Run your Django app with Gunicorn + Nginx
7. Domain: Use free DNS or GitHub Pages

---

## 🛠️ **Final Steps for ANY Platform**

### **1. Update requirements.txt**
Add production dependencies:
```
Gunicorn==21.2.0
whitenoise==6.6.0
psycopg2-binary==2.9.9  # For PostgreSQL
```

### **2. Update settings.py for Production**
```python
# Fire_detection_backend/settings.py

# Only for production
if os.environ.get('DEBUG') != 'True':
    DEBUG = False
    ALLOWED_HOSTS = ['yourdomain.com', 'www.yourdomain.com']
    STATIC_FILES_STORAGE = 'whitenoise.storage.CompressedManifestStaticFilesStorage'
    SECURE_SSL_REDIRECT = True
    SESSION_COOKIE_SECURE = True
    CSRF_COOKIE_SECURE = True
```

### **3. Create .env file (Don't commit to GitHub)**
```
SECRET_KEY=your-production-secret-key
DEBUG=False
ALLOWED_HOSTS=yourdomain.com
EMAIL_HOST_PASSWORD=your-app-password
DATABASE_URL=your-database-url
```

### **4. Create Procfile** (for Render/Heroku)
```
web: gunicorn fire_detection_backend.wsgi:application
```

### **5. Create runtime.txt** (for specific Python version)
```
python-3.11.7
```

---

## 📊 **Comparison Table**

| Platform | Free Tier | Database | Best For | Effort |
|----------|-----------|----------|----------|--------|
| PythonAnywhere | Yes | MySQL/PostgreSQL | Django developers | ⭐ Easy |
| Render | Yes | PostgreSQL | Modern apps | ⭐⭐ Medium |
| Railway | $5/month | Multiple | Startups | ⭐⭐ Medium |
| Heroku | No (paid only) | PostgreSQL | Legacy projects | ⭐⭐⭐ Hard |
| Oracle Cloud | Yes | MySQL | Long-term | ⭐⭐⭐ Hard |
| Replit | Yes | SQLite | Quick tests | ⭐ Easy |

---

## ⚠️ **Important Notes**

1. **AI Model (YOLOv8)**
   - Model file (yolov8n.pt) must be included
   - Size: ~11MB
   - May need separate storage for large models if platform has limits

2. **Video/Media Storage**
   - Free platforms have limited storage (usually 512MB-5GB)
   - For production: Use AWS S3, Google Cloud Storage free tier, or Cloudinary

3. **Database Limits**
   - PythonAnywhere: 5MB free PostgreSQL
   - Render: 3 connections, limited storage
   - Railway: $5 free database storage

4. **Email Alerts**
   - Use environment variables for Gmail credentials
   - Never commit credentials to GitHub

5. **Static Files**
   - Configure STATIC_ROOT and STATIC_URL properly
   - Use WhiteNoise for serving static files

---

## 🚀 **Quick Start (PythonAnywhere)**

```bash
# 1. Create account
# 2. Upload files via Dashboard
# 3. Create web app
# 4. Run migrations
# 5. Update settings.py with your domain
# 6. Reload web app
# 7. Access your app!
```

---

## 📝 **Next Steps**

1. Choose a platform (PythonAnywhere easiest for Django)
2. Update `settings.py` with production configuration
3. Add `requirements.txt` with production dependencies
4. Push to GitHub (if platform requires it)
5. Follow platform's deployment instructions
6. Test your deployed application
7. Configure domain (optional)

---

**Need help with a specific platform? Ask!**
