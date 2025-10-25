# 🚀 Railway Deployment Guide

## Prerequisites

1. **GitHub Account** - Your code must be in a GitHub repository
2. **Railway Account** - Sign up at [railway.app](https://railway.app)
3. **Groq API Key** - Get from [console.groq.com](https://console.groq.com)

## Step 1: Prepare Your Repository

1. **Push your code to GitHub:**
```bash
git add .
git commit -m "Prepare for Railway deployment"
git push origin main
```

2. **Ensure these files are in your repository:**
- `Procfile`
- `railway.json`
- `requirements.txt`
- `runtime.txt`
- `backend/app.py`
- `backend/models/paper_trade.py`
- `backend/auto_trader.py`

## Step 2: Deploy to Railway

### Option A: Deploy via Railway Dashboard

1. **Go to Railway Dashboard:**
   - Visit [railway.app](https://railway.app)
   - Sign in with your GitHub account

2. **Create New Project:**
   - Click "New Project"
   - Select "Deploy from GitHub repo"
   - Choose your trading bot repository

3. **Configure Environment Variables:**
   - Go to your project settings
   - Add these environment variables:
   ```
   GROQ_API_KEY=your_groq_api_key_here
   GROQ_MODEL=llama3-70b-8192
   ```

4. **Deploy:**
   - Railway will automatically detect your Python app
   - It will install dependencies from `requirements.txt`
   - Your app will be deployed and get a public URL

### Option B: Deploy via Railway CLI

1. **Install Railway CLI:**
```bash
npm install -g @railway/cli
```

2. **Login to Railway:**
```bash
railway login
```

3. **Initialize and Deploy:**
```bash
railway init
railway up
```

4. **Set Environment Variables:**
```bash
railway variables set GROQ_API_KEY=your_groq_api_key_here
railway variables set GROQ_MODEL=llama3-70b-8192
```

## Step 3: Configure Your App

### Environment Variables to Set:

| Variable | Value | Description |
|----------|-------|-------------|
| `GROQ_API_KEY` | `your_api_key` | Your Groq API key |
| `GROQ_MODEL` | `llama3-70b-8192` | AI model to use |
| `PORT` | `5000` | Port (Railway sets this automatically) |

### Optional Variables:

| Variable | Value | Description |
|----------|-------|-------------|
| `MIN_INTERVAL_MINUTES` | `5` | Auto trader check interval |
| `MAX_TRADES_PER_DAY` | `10` | Daily trade limit |
| `RAILWAY_URL` | `https://your-app.railway.app` | Your Railway app URL |

## Step 4: Test Your Deployment

1. **Check Health Endpoint:**
```bash
curl https://your-app.railway.app/api/health
```

2. **Test Trading Decision:**
```bash
curl -X POST https://your-app.railway.app/api/trade-decision
```

3. **Test Market Data:**
```bash
curl https://your-app.railway.app/api/market-data
```

## Step 5: Update Frontend (Optional)

If you want to deploy the frontend too:

1. **Update API URL in frontend:**
```javascript
// In frontend/src/components/TradeBot.js
const API_BASE_URL = 'https://your-app.railway.app/api';
```

2. **Deploy frontend to Vercel/Netlify:**
   - Push frontend to separate repository
   - Deploy to Vercel or Netlify
   - Update CORS settings if needed

## Step 6: Monitor Your App

### Railway Dashboard Features:
- **Logs** - View real-time application logs
- **Metrics** - Monitor CPU, memory usage
- **Deployments** - Track deployment history
- **Variables** - Manage environment variables

### Useful Commands:
```bash
# View logs
railway logs

# Check status
railway status

# Redeploy
railway up

# Open app
railway open
```

## Troubleshooting

### Common Issues:

1. **Build Fails:**
   - Check `requirements.txt` has all dependencies
   - Ensure Python version in `runtime.txt` is supported

2. **App Won't Start:**
   - Check logs in Railway dashboard
   - Verify environment variables are set
   - Ensure `Procfile` is correct

3. **API Errors:**
   - Verify `GROQ_API_KEY` is set correctly
   - Check if Groq API is working
   - Test with curl commands

4. **CORS Issues:**
   - Frontend can't connect to backend
   - Update CORS settings in `app.py`

### Getting Help:
- Check Railway logs in dashboard
- Use `railway logs` command
- Verify all environment variables are set
- Test endpoints with curl

## Cost Considerations

Railway pricing:
- **Free Tier**: $5 credit monthly
- **Pro Plan**: Pay-as-you-use
- **Team Plan**: $20/month per user

Your trading bot should run well within the free tier for development/testing.

## Security Notes

1. **Never commit API keys** to your repository
2. **Use environment variables** for all sensitive data
3. **Enable Railway's security features** if available
4. **Monitor your app** for unusual activity

## Next Steps

After deployment:
1. Test all endpoints work correctly
2. Set up monitoring and alerts
3. Configure auto-scaling if needed
4. Set up custom domain (optional)
5. Deploy frontend for full UI access

Your trading bot is now live and accessible from anywhere! 🎉 