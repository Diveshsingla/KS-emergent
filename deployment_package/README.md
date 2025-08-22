# KS Associates - Hostinger Deployment Guide

## Files in this Package:
- `frontend/` - Built React application (production-ready)
- `backend/` - FastAPI server files
- `requirements.txt` - Python dependencies
- `package.json` - Frontend dependencies
- `deploy.sh` - Deployment script
- `nginx.conf` - Web server configuration
- `hostinger-setup.md` - Complete setup instructions

## Server Requirements:
- Ubuntu 20.04+ VPS
- Python 3.8+
- Node.js 16+
- MongoDB
- Nginx
- PM2 (Process Manager)

## Quick Deploy Command:
```bash
chmod +x deploy.sh
./deploy.sh
```