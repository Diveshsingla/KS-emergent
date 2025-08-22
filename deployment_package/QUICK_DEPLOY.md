# 🚀 KS Associates - Quick Deploy Checklist

## ✅ **Pre-Deployment Checklist**

### **1. Hostinger Account Setup**
- [ ] Purchase VPS hosting (minimum 1GB RAM)
- [ ] Choose Ubuntu 20.04/22.04
- [ ] Get SSH credentials from panel
- [ ] Purchase/configure domain name

### **2. Files to Upload**
- [ ] `server.py` → `/var/www/ksassociates/backend/`
- [ ] `requirements.txt` → `/var/www/ksassociates/backend/`
- [ ] React `build` folder → `/var/www/ksassociates/frontend/`
- [ ] `ecosystem.config.js` → `/var/www/ksassociates/backend/`
- [ ] `.env` file → `/var/www/ksassociates/backend/`

### **3. Server Setup Commands**
```bash
# 1. Connect to server
ssh root@your-server-ip

# 2. Run auto-install
curl -sSL https://raw.githubusercontent.com/yourusername/ks-associates-deploy/main/install.sh | bash

# 3. Upload files (use FileZilla or SCP)
scp -r build/ root@your-server-ip:/var/www/ksassociates/frontend/
scp server.py root@your-server-ip:/var/www/ksassociates/backend/

# 4. Setup backend
cd /var/www/ksassociates/backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# 5. Configure environment
nano .env  # Update with your domain

# 6. Start services
pm2 start ecosystem.config.js
pm2 save
pm2 startup

# 7. Setup domain & SSL
sudo certbot --nginx -d yourdomain.com -d www.yourdomain.com
```

## 🔗 **Key URLs After Setup**
- **Website**: https://yourdomain.com
- **API**: https://yourdomain.com/api/
- **Admin**: https://yourdomain.com/api/service-inquiries

## 📞 **Support Commands**
```bash
# Check status
pm2 status
sudo systemctl status nginx mongod

# View logs
pm2 logs ks-associates-api
sudo tail -f /var/log/nginx/error.log

# Restart services
pm2 restart ks-associates-api
sudo systemctl restart nginx
```

## 💡 **Important Notes**
- Replace `yourdomain.com` with your actual domain
- Update CORS_ORIGINS in .env file
- Test forms after deployment
- Setup regular backups for MongoDB
- Monitor server resources usage

## 🎯 **Deployment Time: 30-60 minutes**