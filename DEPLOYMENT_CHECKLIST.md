# 📋 DEPLOYMENT CHECKLIST

## Pre-Deployment (Local Testing)

- [ ] Test locally: `python manage.py runserver`
- [ ] Clear debug mode: `DEBUG = False` in settings.py
- [ ] Update ALLOWED_HOSTS with your domain
- [ ] Collect static files: `python manage.py collectstatic --noinput`
- [ ] Run migrations: `python manage.py migrate`
- [ ] Create production secret key
- [ ] Update .env file with production values
- [ ] Test email functionality with Gmail app password
- [ ] Ensure all dependencies in requirements.txt

## Platform Selection

### 🟢 Recommended: PythonAnywhere (Easiest)
- [ ] Sign up at https://www.pythonanywhere.com/
- [ ] Create free account
- [ ] Create new Django web app
- [ ] Select Python 3.x version
- [ ] Upload project files via Files tab
- [ ] Or use Git console to clone from GitHub

### 🟢 Alternative: Render
- [ ] Push code to GitHub
- [ ] Sign up at https://render.com/
- [ ] Create new Web Service
- [ ] Connect GitHub repository
- [ ] Configure build and start commands
- [ ] Add environment variables
- [ ] Deploy

### 🟢 Alternative: Railway
- [ ] Push code to GitHub
- [ ] Sign up at https://railway.app/
- [ ] Create new project from GitHub
- [ ] Add environment variables
- [ ] Deploy (auto-deploys on push)

## Configuration Steps

### Step 1: Update settings.py
```python
# Copy this to fire_detection_backend/settings.py (production section)
ALLOWED_HOSTS = ['yourdomain.pythonanywhere.com', 'yourdomain.com']
DEBUG = os.environ.get('DEBUG', 'False') == 'True'
SECRET_KEY = os.environ.get('SECRET_KEY')
STATIC_ROOT = os.path.join(BASE_DIR, 'static')
```

### Step 2: Prepare Environment
- [ ] Copy .env.example to .env
- [ ] Fill in all values (SECRET_KEY, email, etc.)
- [ ] Add .env to .gitignore (already done)
- [ ] Never commit .env to GitHub

### Step 3: Install Production Dependencies
```bash
pip install -r requirements-prod.txt
```

### Step 4: Update Database
```bash
python manage.py migrate --settings=fire_detection_backend.settings
```

### Step 5: Collect Static Files
```bash
python manage.py collectstatic --noinput
```

## Platform-Specific Steps

### PythonAnywhere
- [ ] Dashboard → Web → New Web App
- [ ] Select Fire Detection System from list
- [ ] Edit WSGI configuration file
- [ ] Set Python path to your project
- [ ] Set Django settings module: `fire_detection_backend.settings`
- [ ] Run: `python manage.py migrate`
- [ ] Click "Reload" web app button
- [ ] Visit: https://yourusername.pythonanywhere.com

### Render
- [ ] Add Procfile (already created)
- [ ] Add runtime.txt (already created)
- [ ] Build Command: `pip install -r requirements-prod.txt && python manage.py migrate`
- [ ] Start Command: `gunicorn fire_detection_backend.wsgi:application`
- [ ] Environment Variables:
  - DEBUG=False
  - SECRET_KEY=<your-key>
  - EMAIL_HOST_PASSWORD=<app-password>
  - ALLOWED_HOSTS=yourdomain.onrender.com

### Railway
- [ ] Add Procfile (already created)
- [ ] Environment Variables tab:
  - DEBUG=False
  - SECRET_KEY=<your-key>
  - All email settings
- [ ] Auto-deploys on GitHub push

## Post-Deployment

- [ ] Test home page loads
- [ ] Test dashboard access
- [ ] Test API endpoints: /api/incidents, /api/cameras
- [ ] Verify static files load (CSS, JS)
- [ ] Test email alerts (if applicable)
- [ ] Check logs for errors
- [ ] Set up custom domain (optional)
- [ ] Enable HTTPS (automatic on most platforms)

## Troubleshooting

### "Module not found" error
```bash
pip install -r requirements-prod.txt
```

### Static files not loading
```bash
python manage.py collectstatic --noinput --clear
```

### Database migration error
```bash
python manage.py migrate --run-syncdb
```

### Email not sending
- Verify Gmail app password (not regular password)
- Check EMAIL_HOST_PASSWORD in .env
- Ensure SMTP settings are correct

### Port already in use
- Change port in runserver command
- Or kill existing process

## Important Notes

⚠️ **Security**
- Never commit .env file
- Use strong SECRET_KEY
- Use app passwords (not real password) for Gmail
- Enable HTTPS/SSL
- Set DEBUG=False in production

⚠️ **Storage Limits**
- Free tiers: 512MB-5GB storage
- Upload model file (yolov8n.pt) if not included
- Consider cloud storage for media files

⚠️ **Performance**
- Free tier may be slow initially (cold start)
- Upgrade plan if needed
- Use database backups

## Free Tier Limits

| Platform | Storage | Bandwidth | CPU | Duration |
|----------|---------|-----------|-----|----------|
| PythonAnywhere | Unlimited* | Unlimited* | Shared | Always |
| Render | 500MB | Limited | Shared | Always |
| Railway | 5GB | Shared | Shared | $5 credit/month |
| Oracle Cloud | Much more | 1TB/month | 2 vCPUs | Always |
| Replit | 500MB | Unlimited | Shared | Always |

*Limits apply per account

## Next Steps

1. Choose platform
2. Run this checklist step-by-step
3. Deploy!
4. Monitor logs for issues
5. Scale up if needed

---

**Need help? Check DEPLOYMENT_GUIDE.md for detailed instructions for each platform.**
