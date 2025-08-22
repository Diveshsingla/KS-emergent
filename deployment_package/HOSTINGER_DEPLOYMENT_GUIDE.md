# 🚀 KS Associates - Complete Hostinger Deployment Guide

## 📋 **Step-by-Step Hostinger Deployment**

### **Step 1: Purchase Hostinger VPS**

1. **Go to Hostinger.com** → VPS Hosting
2. **Choose a VPS plan** (minimum VPS 1 - 1GB RAM, 20GB SSD)
3. **Select Ubuntu 20.04 or 22.04** as operating system
4. **Purchase domain** (optional - you can use existing domain)
5. **Complete payment and wait for server setup**

### **Step 2: Access Your VPS**

1. **Get SSH credentials** from Hostinger panel
2. **Connect via SSH**:
   ```bash
   ssh root@your-server-ip
   ```
3. **Update root password** (if needed)

### **Step 3: Initial Server Setup**

Run the deployment script:
```bash
# Download and run the setup script
wget -O - https://raw.githubusercontent.com/your-repo/deploy.sh | bash

# Or manually:
chmod +x deploy.sh
./deploy.sh
```

### **Step 4: Manual Installation (if script fails)**

#### **4.1 Install System Dependencies**
```bash
# Update system
sudo apt update && sudo apt upgrade -y

# Install Python
sudo apt install python3 python3-pip python3-venv -y

# Install Node.js 18
curl -fsSL https://deb.nodesource.com/setup_18.x | sudo -E bash -
sudo apt-get install -y nodejs

# Install MongoDB
wget -qO - https://www.mongodb.org/static/pgp/server-6.0.asc | sudo apt-key add -
echo "deb [ arch=amd64,arm64 ] https://repo.mongodb.org/apt/ubuntu focal/mongodb-org/6.0 multiverse" | sudo tee /etc/apt/sources.list.d/mongodb-org-6.0.list
sudo apt-get update
sudo apt-get install -y mongodb-org

# Start MongoDB
sudo systemctl start mongod
sudo systemctl enable mongod

# Install Nginx
sudo apt install nginx -y
sudo systemctl start nginx
sudo systemctl enable nginx

# Install PM2
sudo npm install -g pm2
```

#### **4.2 Create Application Directory**
```bash
# Create directories
sudo mkdir -p /var/www/ksassociates/{backend,frontend}
sudo chown -R $USER:$USER /var/www/ksassociates
```

### **Step 5: Upload Your Application Files**

#### **5.1 Upload Backend Files**
```bash
# Create backend directory
cd /var/www/ksassociates/backend

# Upload these files to backend folder:
# - server.py (provided)
# - requirements.txt (provided)
# - .env (create from .env.production template)
```

#### **5.2 Upload Frontend Files**
```bash
# Upload your React build files
cd /var/www/ksassociates/frontend

# Upload the entire 'build' folder from your React app
# You can get this by running 'yarn build' in your local React project
```

**How to get your files:**
1. **On your local machine**, run: `yarn build` in the frontend directory
2. **Upload the 'build' folder** to `/var/www/ksassociates/frontend/`
3. **Upload server.py** to `/var/www/ksassociates/backend/`

### **Step 6: Setup Backend**

```bash
cd /var/www/ksassociates/backend

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install Python dependencies
pip install -r requirements.txt

# Create environment file
cp .env.production .env

# Edit environment file with your domain
nano .env
```

**Update .env file:**
```bash
MONGO_URL=mongodb://localhost:27017
DB_NAME=ksassociates
CORS_ORIGINS=https://yourdomain.com,https://www.yourdomain.com
```

### **Step 7: Configure Nginx**

```bash
# Remove default Nginx config
sudo rm /etc/nginx/sites-enabled/default

# Create new config for your site
sudo nano /etc/nginx/sites-available/ksassociates
```

**Paste this Nginx configuration:**
```nginx
server {
    listen 80;
    server_name yourdomain.com www.yourdomain.com;
    
    # Frontend
    location / {
        root /var/www/ksassociates/frontend/build;
        index index.html;
        try_files $uri $uri/ /index.html;
        
        gzip on;
        gzip_types text/plain text/css application/json application/javascript text/xml application/xml application/xml+rss text/javascript;
    }
    
    # Backend API
    location /api {
        proxy_pass http://127.0.0.1:8001;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection 'upgrade';
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        proxy_cache_bypass $http_upgrade;
    }
}
```

**Enable the site:**
```bash
# Enable site
sudo ln -s /etc/nginx/sites-available/ksassociates /etc/nginx/sites-enabled/

# Test configuration
sudo nginx -t

# Restart Nginx
sudo systemctl restart nginx
```

### **Step 8: Start the Backend with PM2**

```bash
cd /var/www/ksassociates/backend

# Create PM2 config
nano ecosystem.config.js
```

**Paste PM2 configuration:**
```javascript
module.exports = {
  apps: [{
    name: 'ks-associates-api',
    script: 'venv/bin/uvicorn',
    args: 'server:app --host 0.0.0.0 --port 8001',
    cwd: '/var/www/ksassociates/backend',
    instances: 1,
    autorestart: true,
    watch: false,
    max_memory_restart: '1G',
    env: {
      NODE_ENV: 'production'
    }
  }]
}
```

**Start the application:**
```bash
# Start with PM2
pm2 start ecosystem.config.js

# Save PM2 configuration
pm2 save

# Setup PM2 to start on boot
pm2 startup
# Follow the command it shows you
```

### **Step 9: Configure Domain**

#### **9.1 Update Domain DNS**
1. **Go to your domain registrar** (Hostinger, GoDaddy, etc.)
2. **Update DNS records:**
   - **A Record**: `@` → `your-server-ip`
   - **A Record**: `www` → `your-server-ip`

#### **9.2 Update Nginx Configuration**
```bash
# Edit Nginx config with your actual domain
sudo nano /etc/nginx/sites-available/ksassociates

# Replace 'yourdomain.com' with your actual domain
# Restart Nginx
sudo systemctl restart nginx
```

### **Step 10: Setup SSL Certificate (HTTPS)**

```bash
# Install Certbot
sudo apt install certbot python3-certbot-nginx -y

# Get SSL certificate
sudo certbot --nginx -d yourdomain.com -d www.yourdomain.com

# Test automatic renewal
sudo certbot renew --dry-run
```

### **Step 11: Final Testing**

1. **Visit your website**: `https://yourdomain.com`
2. **Test forms**: Go to Services page and submit inquiry
3. **Check backend**: Visit `https://yourdomain.com/api/` 
4. **Monitor logs**: `pm2 logs ks-associates-api`

---

## 🔧 **Troubleshooting**

### **Common Issues:**

#### **Backend not starting:**
```bash
cd /var/www/ksassociates/backend
source venv/bin/activate
python server.py  # Test manually
pm2 logs ks-associates-api  # Check logs
```

#### **Frontend not loading:**
```bash
sudo nginx -t  # Test Nginx config
sudo systemctl restart nginx
ls -la /var/www/ksassociates/frontend/build/  # Check files exist
```

#### **Database connection error:**
```bash
sudo systemctl status mongod  # Check MongoDB status
sudo systemctl restart mongod  # Restart if needed
```

#### **CORS errors:**
- Check `.env` file has correct domain
- Restart backend: `pm2 restart ks-associates-api`

### **Useful Commands:**
```bash
# Check all services
sudo systemctl status nginx
sudo systemctl status mongod
pm2 status

# Restart services
pm2 restart ks-associates-api
sudo systemctl restart nginx

# View logs
pm2 logs ks-associates-api
sudo tail -f /var/log/nginx/error.log
```

---

## 💰 **Estimated Monthly Costs**

- **Hostinger VPS 1**: ~$4-6/month
- **Domain name**: ~$10-15/year
- **SSL Certificate**: Free (Let's Encrypt)
- **Total**: ~$5-7/month

---

## 🎯 **What You Get**

✅ **Full website functionality**
✅ **Custom domain** (www.ksassociates.com)
✅ **HTTPS/SSL security**
✅ **Contact forms working**
✅ **Database storage**
✅ **Professional email setup** (optional)
✅ **Full control over server**

Your KS Associates legal services website will be fully functional with all forms, database storage, and professional presentation!