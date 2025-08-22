module.exports = {
  apps: [{
    name: 'ks-associates-api',
    script: 'uvicorn',
    args: 'server:app --host 0.0.0.0 --port 8001',
    cwd: '/var/www/ksassociates/backend',
    instances: 1,
    autorestart: true,
    watch: false,
    max_memory_restart: '1G',
    env: {
      NODE_ENV: 'production',
      MONGO_URL: 'mongodb://localhost:27017',
      DB_NAME: 'ksassociates',
      CORS_ORIGINS: 'https://yourdomain.com,https://www.yourdomain.com'
    },
    error_file: '/var/log/pm2/ks-associates-api-error.log',
    out_file: '/var/log/pm2/ks-associates-api-out.log',
    log_file: '/var/log/pm2/ks-associates-api.log'
  }]
}