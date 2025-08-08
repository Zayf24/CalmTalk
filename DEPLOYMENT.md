# 🚀 Deployment Guide for CalmTalk

This guide will help you deploy CalmTalk to production environments.

## 📋 Prerequisites

- Python 3.8 or higher
- Git
- A web server (Nginx, Apache)
- A production database (PostgreSQL recommended)
- A domain name (optional but recommended)

## 🏗️ Production Setup

### 1. Environment Variables

Create a `.env` file in your project root:

```bash
# Django Settings
DEBUG=False
SECRET_KEY=your-super-secret-key-here
ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com

# Database
DATABASE_URL=postgresql://user:password@localhost:5432/calmtalk_db

# Static Files
STATIC_ROOT=/path/to/static/files
MEDIA_ROOT=/path/to/media/files

# Email (for password reset, notifications)
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password

# Security
CSRF_TRUSTED_ORIGINS=https://yourdomain.com
SECURE_SSL_REDIRECT=True
SESSION_COOKIE_SECURE=True
CSRF_COOKIE_SECURE=True
```

### 2. Database Setup

#### PostgreSQL (Recommended)

```bash
# Install PostgreSQL
sudo apt-get update
sudo apt-get install postgresql postgresql-contrib

# Create database and user
sudo -u postgres psql
CREATE DATABASE calmtalk_db;
CREATE USER calmtalk_user WITH PASSWORD 'your_password';
GRANT ALL PRIVILEGES ON DATABASE calmtalk_db TO calmtalk_user;
\q
```

Update `settings.py` for production:

```python
import dj_database_url

DATABASES = {
    'default': dj_database_url.config(
        default=os.environ.get('DATABASE_URL')
    )
}
```

### 3. Static Files Configuration

```bash
# Collect static files
python manage.py collectstatic

# Configure your web server to serve static files
```

### 4. Web Server Configuration

#### Nginx Configuration

Create `/etc/nginx/sites-available/calmtalk`:

```nginx
server {
    listen 80;
    server_name yourdomain.com www.yourdomain.com;
    
    # Redirect HTTP to HTTPS
    return 301 https://$server_name$request_uri;
}

server {
    listen 443 ssl http2;
    server_name yourdomain.com www.yourdomain.com;
    
    # SSL Configuration
    ssl_certificate /path/to/your/certificate.crt;
    ssl_certificate_key /path/to/your/private.key;
    
    # Security headers
    add_header X-Frame-Options "SAMEORIGIN" always;
    add_header X-XSS-Protection "1; mode=block" always;
    add_header X-Content-Type-Options "nosniff" always;
    add_header Referrer-Policy "no-referrer-when-downgrade" always;
    add_header Content-Security-Policy "default-src 'self' http: https: data: blob: 'unsafe-inline'" always;
    
    # Static files
    location /static/ {
        alias /path/to/your/staticfiles/;
        expires 1y;
        add_header Cache-Control "public, immutable";
    }
    
    # Media files
    location /media/ {
        alias /path/to/your/media/;
        expires 1y;
        add_header Cache-Control "public, immutable";
    }
    
    # Django application
    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

Enable the site:

```bash
sudo ln -s /etc/nginx/sites-available/calmtalk /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl reload nginx
```

### 5. Application Server Setup

#### Using Gunicorn

```bash
# Install Gunicorn
pip install gunicorn

# Create systemd service
sudo nano /etc/systemd/system/calmtalk.service
```

Service file content:

```ini
[Unit]
Description=CalmTalk Django Application
After=network.target

[Service]
User=www-data
Group=www-data
WorkingDirectory=/path/to/your/calmtalk
Environment="PATH=/path/to/your/venv/bin"
ExecStart=/path/to/your/venv/bin/gunicorn --workers 3 --bind 127.0.0.1:8000 Test_1.wsgi:application
ExecReload=/bin/kill -s HUP $MAINPID
Restart=always

[Install]
WantedBy=multi-user.target
```

Start the service:

```bash
sudo systemctl daemon-reload
sudo systemctl start calmtalk
sudo systemctl enable calmtalk
```

## 🌐 Cloud Deployment Options

### Heroku

1. **Install Heroku CLI**
2. **Create `Procfile`**:
   ```
   web: gunicorn Test_1.wsgi --log-file -
   ```
3. **Deploy**:
   ```bash
   heroku create your-calmtalk-app
   heroku config:set DEBUG=False
   heroku config:set SECRET_KEY=your-secret-key
   git push heroku main
   heroku run python manage.py migrate
   heroku run python manage.py collectstatic
   ```

### DigitalOcean App Platform

1. Connect your GitHub repository
2. Configure environment variables
3. Set build command: `pip install -r requirements.txt`
4. Set run command: `gunicorn Test_1.wsgi:application`

### AWS Elastic Beanstalk

1. Install EB CLI
2. Initialize EB application:
   ```bash
   eb init -p python-3.8 calmtalk
   eb create calmtalk-production
   ```
3. Configure environment variables
4. Deploy: `eb deploy`

## 🔒 Security Checklist

- [ ] Set `DEBUG=False` in production
- [ ] Use strong `SECRET_KEY`
- [ ] Configure `ALLOWED_HOSTS`
- [ ] Enable HTTPS/SSL
- [ ] Set secure cookie settings
- [ ] Configure CSRF protection
- [ ] Set up proper file permissions
- [ ] Regular security updates
- [ ] Database backups
- [ ] Monitor logs for suspicious activity

## 📊 Monitoring & Maintenance

### Log Management

```bash
# View application logs
sudo journalctl -u calmtalk -f

# View Nginx logs
sudo tail -f /var/log/nginx/access.log
sudo tail -f /var/log/nginx/error.log
```

### Database Backups

```bash
# PostgreSQL backup
pg_dump calmtalk_db > backup_$(date +%Y%m%d_%H%M%S).sql

# Restore backup
psql calmtalk_db < backup_file.sql
```

### Performance Optimization

1. **Database Optimization**:
   ```bash
   python manage.py dbshell
   # Run ANALYZE and VACUUM commands
   ```

2. **Caching**:
   - Install Redis: `sudo apt-get install redis-server`
   - Configure Django cache settings

3. **CDN for Static Files**:
   - Use CloudFlare or AWS CloudFront
   - Configure static file serving

## 🚨 Troubleshooting

### Common Issues

1. **Static files not loading**:
   - Check `STATIC_ROOT` path
   - Verify Nginx configuration
   - Run `python manage.py collectstatic`

2. **Database connection errors**:
   - Verify database credentials
   - Check database service status
   - Test connection manually

3. **Permission errors**:
   - Check file ownership: `sudo chown -R www-data:www-data /path/to/project`
   - Verify directory permissions

4. **SSL certificate issues**:
   - Use Let's Encrypt for free certificates
   - Verify certificate paths in Nginx config

### Performance Monitoring

```bash
# Monitor system resources
htop
df -h
free -h

# Monitor application performance
python manage.py shell
# Use Django Debug Toolbar in development
```

## 📞 Support

For deployment issues:
1. Check Django documentation
2. Review server logs
3. Test locally first
4. Use staging environment for testing

---

**Remember**: Always test your deployment in a staging environment before going live!
