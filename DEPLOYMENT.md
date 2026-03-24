# Legal Buddy - Deployment Guide

## 🚀 Production Deployment

This guide covers deploying Legal Buddy to production environments.

## Deployment Options

### Option 1: PythonAnywhere (Easiest)

**Steps:**
1. Sign up at [pythonanywhere.com](https://www.pythonanywhere.com)
2. Upload your code
3. Set up virtual environment
4. Configure web app
5. Set environment variables

**Advantages:**
- Easy setup
- Free tier available
- Automatic SSL
- No server management

### Option 2: Heroku

**Setup:**
```bash
# Install Heroku CLI
# Create Procfile
echo "web: cd backend && gunicorn app:create_app('production')" > Procfile

# Create requirements.txt (already done)

# Deploy
heroku create your-app-name
heroku config:set GOOGLE_API_KEY=your_key
git push heroku main
```

**Advantages:**
- Git-based deployment
- Automatic scaling
- Built-in monitoring

### Option 3: AWS (Scalable)

**Using Elastic Beanstalk:**
```bash
pip install awsebcli-ce
eb init
eb create legal-buddy-env
eb setenv GOOGLE_API_KEY=your_key
eb deploy
```

**Advantages:**
- Highly scalable
- Multiple regions
- Enterprise features

### Option 4: DigitalOcean (Cost-Effective)

**Steps:**
1. Create droplet (Ubuntu 22.04)
2. SSH into server
3. Install Python, pip, nginx
4. Upload code
5. Configure with systemd

```bash
# On server
sudo apt update && sudo apt upgrade
sudo apt install python3-pip python3-venv nginx
git clone your-repo
cd your-repo/backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
gunicorn app:create_app('production')
```

### Option 5: Docker (Containerized)

**Create Dockerfile:**
```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY backend/requirements.txt .
RUN pip install -r requirements.txt

COPY backend/ .

ENV FLASK_ENV=production
ENV GOOGLE_API_KEY=${GOOGLE_API_KEY}

CMD ["gunicorn", "app:create_app('production')"]
```

**Deploy:**
```bash
docker build -t legal-buddy .
docker run -e GOOGLE_API_KEY=your_key -p 5000:5000 legal-buddy
```

## Pre-Deployment Checklist

### Security
- [ ] Remove DEBUG mode (`FLASK_ENV=production`)
- [ ] Set strong SECRET_KEY
- [ ] Enable HTTPS/SSL
- [ ] Add authentication
- [ ] Validate all inputs
- [ ] Sanitize error messages

### Performance
- [ ] Use production WSGI server (Gunicorn)
- [ ] Add database for persistence
- [ ] Implement caching
- [ ] Add monitoring/logging
- [ ] Set up CDN for static files
- [ ] Configure rate limiting

### Configuration
- [ ] Update `.env` with production keys
- [ ] Configure CORS properly
- [ ] Set appropriate log levels
- [ ] Configure file upload limits

## Production Configuration

### Update backend/config.py

```python
class ProductionConfig(Config):
    DEBUG = False
    TESTING = False
    SESSION_COOKIE_SECURE = True
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = 'Lax'
    PERMANENT_SESSION_LIFETIME = 3600
```

### Use Gunicorn WSGI Server

```bash
pip install gunicorn
gunicorn --workers 4 --timeout 60 app:create_app()
```

### Nginx Configuration

```nginx
upstream flask_app {
    server 127.0.0.1:5000;
}

server {
    listen 80;
    server_name yourdomain.com;
    
    location / {
        proxy_pass http://flask_app;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
    
    location /static/ {
        alias /path/to/frontend/static/;
        expires 30d;
    }
}
```

## Database Integration (Optional)

### Add SQLAlchemy

```bash
pip install flask-sqlalchemy
```

```python
# backend/app.py
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

# In create_app():
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL')
db.init_app(app)
```

## Monitoring & Logging

### Add Sentry for Error Tracking

```bash
pip install sentry-sdk[flask]
```

```python
import sentry_sdk
sentry_sdk.init(
    dsn="your-sentry-dsn",
    traces_sample_rate=1.0
)
```

### Configure Logging

```python
import logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
```

## Environment Variables for Production

```bash
# Required
GOOGLE_API_KEY=your_production_key
FLASK_ENV=production
SECRET_KEY=your_production_secret

# Optional
DATABASE_URL=postgresql://user:pass@localhost/db
SENTRY_DSN=your_sentry_url
LOG_LEVEL=INFO
MAX_CONTENT_LENGTH=52428800  # 50MB
```

## Scaling Considerations

### Vertical Scaling
- Increase server resources (CPU, RAM)
- Use higher-tier Gunicorn workers

### Horizontal Scaling
- Load balancer (Nginx, HAProxy)
- Multiple app servers
- Shared database
- Message queue for async tasks

### Database
- Add caching layer (Redis)
- Database replication
- Regular backups

## Backup & Disaster Recovery

```bash
# Backup documents
tar -czf backup-documents.tar.gz backend/documents/

# Database backup
pg_dump your_db > backup.sql

# Store in S3/GCS
gsutil cp backup* gs://your-bucket/
```

## SSL/HTTPS Setup

### Using Let's Encrypt (Free)

```bash
sudo apt install certbot python3-certbot-nginx
sudo certbot certonly --nginx -d yourdomain.com
```

### Auto-renewal

```bash
sudo certbot renew --dry-run
```

## Performance Optimization

### Caching
```python
from flask_caching import Cache

cache = Cache(app, config={'CACHE_TYPE': 'simple'})

@app.route('/api/documents/<doc_id>')
@cache.cached(timeout=3600)
def get_document(doc_id):
    ...
```

### Compression
```python
from flask_compress import Compress
Compress(app)
```

### CDN Integration
- Cloudflare: Easy integration, free tier
- AWS CloudFront: Advanced features
- BunnyCDN: Cost-effective

## Health Checks & Monitoring

### Status Endpoint
```python
@app.route('/health')
def health():
    return {'status': 'healthy'}, 200
```

### Uptime Monitoring
- UptimeRobot (free)
- Pingdom
- New Relic

## Maintenance

### Regular Tasks
- Monitor API usage
- Review error logs
- Update dependencies monthly
- Test backups
- Review security

### Updates
```bash
# Check outdated packages
pip list --outdated

# Update packages
pip install --upgrade -r requirements.txt

# Test before deploying
python -m pytest
```

## Rollback Procedure

```bash
# Keep previous versions
git tag v1.0.0
git tag v1.0.1

# Rollback if needed
git checkout v1.0.0
git push --force
```

## Troubleshooting Deployment

| Issue | Solution |
|-------|----------|
| 502 Bad Gateway | Check Gunicorn status, increase workers |
| Slow uploads | Increase timeout, check network |
| High memory usage | Reduce Gunicorn workers, add caching |
| API errors | Check logs, verify API key, rate limits |

## Support & Monitoring

- **Logs**: Check application logs regularly
- **Metrics**: Monitor CPU, memory, disk usage
- **Alerts**: Set up notifications for errors
- **Support**: Document troubleshooting procedures

---

**Ready to deploy? Choose your platform and follow the steps above!**
