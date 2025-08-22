#!/bin/bash

echo "🚀 KS Associates - Hostinger Deployment Script"
echo "==============================================="

# Update system
echo "📦 Updating system packages..."
sudo apt update && sudo apt upgrade -y

# Install Python and pip
echo "🐍 Installing Python..."
sudo apt install python3 python3-pip python3-venv -y

# Install Node.js and npm
echo "📦 Installing Node.js..."
curl -fsSL https://deb.nodesource.com/setup_18.x | sudo -E bash -
sudo apt-get install -y nodejs

# Install MongoDB
echo "🍃 Installing MongoDB..."
wget -qO - https://www.mongodb.org/static/pgp/server-6.0.asc | sudo apt-key add -
echo "deb [ arch=amd64,arm64 ] https://repo.mongodb.org/apt/ubuntu focal/mongodb-org/6.0 multiverse" | sudo tee /etc/apt/sources.list.d/mongodb-org-6.0.list
sudo apt-get update
sudo apt-get install -y mongodb-org

# Start MongoDB
sudo systemctl start mongod
sudo systemctl enable mongod

# Install Nginx
echo "🌐 Installing Nginx..."
sudo apt install nginx -y

# Install PM2 globally
echo "⚙️ Installing PM2..."
sudo npm install -g pm2

# Create application directory
echo "📁 Setting up application..."
sudo mkdir -p /var/www/ksassociates
sudo chown -R $USER:$USER /var/www/ksassociates

# Copy files (you'll need to upload these first)
echo "📋 Copy your files to /var/www/ksassociates/"
echo "   - Backend files to /var/www/ksassociates/backend/"
echo "   - Frontend build to /var/www/ksassociates/frontend/"

echo "✅ Basic setup complete!"
echo "Next steps:"
echo "1. Upload your application files"
echo "2. Configure environment variables"
echo "3. Start the services"
echo "4. Configure domain and SSL"