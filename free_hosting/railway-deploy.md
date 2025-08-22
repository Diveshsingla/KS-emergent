# 🚂 Railway Free Deployment Guide

## Step 1: Prepare Your Code for Railway

### Create Railway Configuration Files

**1. Create `railway.json`:**
```json
{
  "$schema": "https://railway.app/railway.schema.json",
  "build": {
    "builder": "NIXPACKS"
  },
  "deploy": {
    "numReplicas": 1,
    "sleepApplication": false
  }
}
```

**2. Create `Procfile`:**
```
web: cd backend && uvicorn server:app --host 0.0.0.0 --port $PORT
```

**3. Update `requirements.txt`:**
```
fastapi==0.104.1
uvicorn[standard]==0.24.0
motor==3.3.2
pymongo==4.6.0
python-dotenv==1.0.0
python-multipart==0.0.6
pydantic==2.5.0
starlette==0.27.0
```

**4. Create `runtime.txt`:**
```
python-3.11.0
```

## Step 2: Setup Railway Account

1. **Go to Railway.app**
2. **Sign up** with GitHub account (free)
3. **Get $5 monthly credit** (plenty for small sites)

## Step 3: Create New Project

1. **Click "New Project"**
2. **Choose "Deploy from GitHub repo"**
3. **Connect your GitHub account**
4. **Select your repository**

## Step 4: Configure Environment Variables

In Railway dashboard:
```
MONGO_URL=mongodb+srv://railway:password@cluster.mongodb.net/ksassociates
DB_NAME=ksassociates
CORS_ORIGINS=https://your-app.railway.app,https://yourdomain.com
PORT=8001
```

## Step 5: Add MongoDB Service

1. **In Railway dashboard** → Add service
2. **Choose MongoDB**
3. **Get connection string** from MongoDB service
4. **Update MONGO_URL** environment variable

## Step 6: Deploy Frontend

**Option A: Same Repository (Monorepo)**
- Add build commands to handle both frontend and backend

**Option B: Separate Deployment**
- Create separate Railway service for frontend
- Use built React files

## Step 7: Custom Domain (Optional)

1. **In Railway dashboard** → Settings
2. **Add custom domain**
3. **Update DNS** with CNAME record
4. **SSL automatically configured**

## Benefits:
✅ **$5/month free credit** (enough for legal site)
✅ **MongoDB included**
✅ **Custom domain**
✅ **Automatic SSL**
✅ **No sleep/downtime**

## Limitations:
⚠️ **$5 credit limit** (monitor usage)
⚠️ **Need GitHub repository**