# 🚀 Render Deployment Guide

This guide covers deploying your trading bot backend to Render.com (free tier).

## 📋 Prerequisites

1. **GitHub Account** - Your code must be in a GitHub repository
2. **Render Account** - Sign up at [render.com](https://render.com)
3. **Groq API Key** - Get from [console.groq.com](https://console.groq.com)

## 🎯 Why Render?

### **Free Tier Benefits:**
- ✅ **750 hours/month** (enough for 24/7 operation)
- ✅ **512MB RAM** (sufficient for trading bot)
- ✅ **Shared CPU** (good performance)
- ✅ **Automatic deployments** from GitHub
- ✅ **Custom domains** with SSL
- ✅ **Health checks** and monitoring
- ✅ **Logs and metrics**

### **Perfect for Trading Bots:**
- **Always on** - No sleep mode like some free tiers
- **Reliable** - Good uptime and performance
- **Scalable** - Easy to upgrade if needed
- **Cost-effective** - Free for development and small projects

## 🚀 Step 1: Prepare Your Repository

### 1.1 Test Deployment Readiness

```bash
# Test if everything is ready
python test_deployment.py
```

### 1.2 Push to GitHub

```bash
# Add all files
git add .

# Commit changes
git commit -m "Prepare for Render deployment"

# Push to GitHub
git push origin main
```

### 1.3 Required Files

Ensure these files are in your repository:
- `render.yaml` - Render configuration
- `requirements.txt` - Python dependencies
- `backend/app.py` - Main Flask application
- `backend/models/paper_trade.py` - Paper trading model
- `backend/auto_trader.py` - Auto trading system

## 🚀 Step 2: Deploy to Render

### 2.1 Create Render Account

1. **Go to Render:**
   - Visit [render.com](https://render.com)
   - Click "Get Started for Free"
   - Sign up with your GitHub account

### 2.2 Create Web Service

1. **In Render Dashboard:**
   - Click "New +"
   - Select "Web Service"

2. **Connect Repository:**
   - Choose "Connect a repository"
   - Select your trading bot repository
   - Click "Connect"

3. **Configure Service:**
   - **Name**: `trading-bot-backend`
   - **Environment**: `Python`
   - **Region**: Choose closest to you
   - **Branch**: `main`
   - **Root Directory**: Leave empty (uses root)
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `python backend/app.py`

### 2.3 Set Environment Variables

1. **Go to Environment Variables section**
2. **Add these variables:**

| Variable | Value | Description |
|----------|-------|-------------|
| `GROQ_API_KEY` | `your_groq_api_key_here` | Your Groq API key |
| `GROQ_MODEL` | `llama3-70b-8192` | AI model to use |
| `PYTHON_VERSION` | `3.11.7` | Python version |

### 2.4 Deploy

1. **Click "Create Web Service"**
2. **Render will automatically:**
   - Clone your repository
   - Install dependencies
   - Build your application
   - Start the service

3. **Wait for deployment** (usually 2-5 minutes)

## 🧪 Step 3: Test Your Deployment

### 3.1 Check Service Status

- Go to your service dashboard
- Status should show "Live" (green)
- Check logs for any errors

### 3.2 Test Endpoints

Your service will get a URL like: `https://your-app-name.onrender.com`

```bash
# Test health endpoint
curl https://your-app-name.onrender.com/api/health

# Test market data
curl https://your-app-name.onrender.com/api/market-data

# Test trading decision
curl -X POST https://your-app-name.onrender.com/api/trade-decision
```

### 3.3 Expected Responses

**Health Check:**
```json
{
  "status": "healthy",
  "message": "Trading bot is running"
}
```

**Market Data:**
```json
{
  "symbol": "SOL/USDT",
  "current_price": 23.45,
  "rsi": 65.32,
  "macd": 0.123456,
  "trend": "Uptrend"
}
```

## 🔧 Step 4: Configure Frontend

### 4.1 Update Frontend Environment

After backend is deployed, update your frontend:

```bash
cd frontend
./deploy.sh https://your-app-name.onrender.com
```

### 4.2 Deploy Frontend to Vercel

1. **Go to Vercel:**
   - Visit [vercel.com](https://vercel.com)
   - Create new project from your repository

2. **Configure:**
   - Root directory: `frontend`
   - Environment variable: `REACT_APP_API_URL=https://your-app-name.onrender.com`

## 📊 Monitoring & Management

### Render Dashboard Features

- **Logs**: Real-time application logs
- **Metrics**: CPU, memory usage
- **Deployments**: Automatic and manual deployments
- **Environment Variables**: Secure variable management
- **Custom Domains**: Add your own domain

### Useful Commands

```bash
# View logs (if you have Render CLI)
render logs

# Check service status
curl https://your-app-name.onrender.com/api/health

# Test all endpoints
curl https://your-app-name.onrender.com/api/market-data
curl -X POST https://your-app-name.onrender.com/api/trade-decision
curl https://your-app-name.onrender.com/api/portfolio
```

## 🔍 Troubleshooting

### Common Issues

1. **Build Fails:**
   - Check `requirements.txt` has all dependencies
   - Verify Python version compatibility
   - Check build logs in Render dashboard

2. **Service Won't Start:**
   - Verify start command: `python backend/app.py`
   - Check environment variables are set
   - Review logs for startup errors

3. **API Errors:**
   - Verify `GROQ_API_KEY` is set correctly
   - Check Groq API quota and limits
   - Test with curl commands

4. **Timeout Issues:**
   - Free tier has request timeouts
   - Consider upgrading for production use
   - Optimize API response times

### Getting Help

- **Render Logs**: Check service logs in dashboard
- **Build Logs**: Check build process logs
- **Environment Variables**: Verify all variables are set
- **GitHub Repository**: Ensure all files are committed

## 💰 Pricing & Limits

### Free Tier Limits

- **750 hours/month** (31 days × 24 hours = 744 hours)
- **512MB RAM**
- **Shared CPU**
- **Request timeouts** (30 seconds)
- **Sleep after inactivity** (15 minutes)

### Paid Plans

- **Starter**: $7/month - 1GB RAM, dedicated CPU
- **Standard**: $25/month - 2GB RAM, better performance
- **Pro**: $50/month - 4GB RAM, high performance

## 🔄 Continuous Deployment

### Automatic Deployments

- **GitHub Integration**: Deploys on every push to main branch
- **Manual Deployments**: Available from dashboard
- **Rollback**: Easy rollback to previous deployments

### Deployment Process

1. **Push to GitHub** → Automatic trigger
2. **Render clones** your repository
3. **Installs dependencies** from `requirements.txt`
4. **Builds application** using your start command
5. **Deploys** to live environment
6. **Health check** confirms service is running

## 🎉 Success Indicators

✅ **Deployment Successful When:**
- Render shows "Live" status
- Health check returns `{"status": "healthy"}`
- All API endpoints respond correctly
- Trading decisions are generated
- Portfolio data is accessible

## 🚀 Next Steps

After successful deployment:

1. **Test all features** thoroughly
2. **Monitor performance** in Render dashboard
3. **Set up alerts** (optional)
4. **Configure custom domain** (optional)
5. **Deploy frontend** to Vercel/Netlify
6. **Share your trading bot** with others

## 📞 Support

### Getting Help

- **Render Documentation**: [docs.render.com](https://docs.render.com)
- **Community Forum**: [community.render.com](https://community.render.com)
- **Status Page**: [status.render.com](https://status.render.com)

### Useful Resources

- **Python on Render**: [render.com/docs/deploy-python](https://render.com/docs/deploy-python)
- **Environment Variables**: [render.com/docs/environment-variables](https://render.com/docs/environment-variables)
- **Custom Domains**: [render.com/docs/custom-domains](https://render.com/docs/custom-domains)

---

**Your trading bot is now deployed on Render! 🚀📈**

**Backend URL**: `https://your-app-name.onrender.com`
**Frontend URL**: `https://your-project.vercel.app` 