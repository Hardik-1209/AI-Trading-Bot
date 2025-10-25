# 🚀 Complete Deployment Guide

This guide covers deploying both the backend and frontend of your trading bot.

## 📋 Prerequisites

- **GitHub Account** - For code hosting
- **Railway Account** - For backend deployment
- **Vercel/Netlify Account** - For frontend deployment
- **Groq API Key** - For AI trading decisions

## 🎯 Deployment Strategy

```
Backend (Railway) ←→ Frontend (Vercel/Netlify)
     ↓                    ↓
https://your-app.railway.app  https://your-frontend.vercel.app
```

## 🖥️ Step 1: Backend Deployment (Railway)

### 1.1 Prepare Your Repository

```bash
# Test deployment readiness
python test_deployment.py

# Push to GitHub
git add .
git commit -m "Prepare for Railway deployment"
git push origin main
```

### 1.2 Deploy to Railway

1. **Go to Railway:**
   - Visit [railway.app](https://railway.app)
   - Sign in with GitHub

2. **Create New Project:**
   - Click "New Project"
   - Select "Deploy from GitHub repo"
   - Choose your trading bot repository

3. **Set Environment Variables:**
   - Go to your project settings
   - Add these variables:
   ```
   GROQ_API_KEY=your_groq_api_key_here
   GROQ_MODEL=llama3-70b-8192
   ```

4. **Deploy:**
   - Railway will automatically detect your Python app
   - Your backend will be deployed and get a URL like:
   `https://your-app-name.railway.app`

### 1.3 Test Backend

```bash
# Test health endpoint
curl https://your-app.railway.app/api/health

# Test trading decision
curl -X POST https://your-app.railway.app/api/trade-decision

# Test market data
curl https://your-app.railway.app/api/market-data
```

## 🎨 Step 2: Frontend Deployment

### 2.1 Prepare Frontend

```bash
# Navigate to frontend directory
cd frontend

# Run deployment script with your Railway URL
./deploy.sh https://your-app.railway.app
```

### 2.2 Deploy to Vercel (Recommended)

1. **Go to Vercel:**
   - Visit [vercel.com](https://vercel.com)
   - Sign in with GitHub

2. **Create New Project:**
   - Click "New Project"
   - Import your repository
   - Set root directory to `frontend`

3. **Configure Environment Variables:**
   - Go to Project Settings → Environment Variables
   - Add: `REACT_APP_API_URL=https://your-app.railway.app`

4. **Deploy:**
   - Click "Deploy"
   - Your frontend will be deployed to a URL like:
   `https://your-project.vercel.app`

### 2.3 Alternative: Deploy to Netlify

1. **Go to Netlify:**
   - Visit [netlify.com](https://netlify.com)
   - Sign in with GitHub

2. **Create New Site:**
   - Click "New site from Git"
   - Choose your repository
   - Set build settings:
     - Build command: `npm run build`
     - Publish directory: `build`
     - Base directory: `frontend`

3. **Set Environment Variables:**
   - Go to Site Settings → Environment Variables
   - Add: `REACT_APP_API_URL=https://your-app.railway.app`

4. **Deploy:**
   - Click "Deploy site"

## 🔧 Step 3: Configuration

### Environment Variables Summary

**Backend (Railway):**
```
GROQ_API_KEY=your_groq_api_key_here
GROQ_MODEL=llama3-70b-8192
```

**Frontend (Vercel/Netlify):**
```
REACT_APP_API_URL=https://your-app.railway.app
```

### URLs to Remember

- **Backend API**: `https://your-app.railway.app`
- **Frontend**: `https://your-project.vercel.app`
- **Health Check**: `https://your-app.railway.app/api/health`

## 🧪 Step 4: Testing

### Test Backend Endpoints

```bash
# Health check
curl https://your-app.railway.app/api/health

# Market data
curl https://your-app.railway.app/api/market-data

# Trading decision
curl -X POST https://your-app.railway.app/api/trade-decision

# Portfolio
curl https://your-app.railway.app/api/portfolio

# Auto trader status
curl https://your-app.railway.app/api/auto-trader/status
```

### Test Frontend

1. **Visit your frontend URL**
2. **Check browser console** for any errors
3. **Test trading features:**
   - Click "Get Manual Trade Decision"
   - Check portfolio section
   - Test auto trader controls

### Test Integration

1. **Frontend should connect to backend**
2. **No CORS errors** in browser console
3. **Trading decisions should work**
4. **Portfolio data should display**

## 🔍 Troubleshooting

### Backend Issues

1. **Build Fails:**
   - Check Railway logs
   - Verify `requirements.txt` is correct
   - Check Python version in `runtime.txt`

2. **App Won't Start:**
   - Check environment variables are set
   - Verify `Procfile` is correct
   - Check Railway logs for startup errors

3. **API Errors:**
   - Verify `GROQ_API_KEY` is correct
   - Check Groq API quota
   - Test with curl commands

### Frontend Issues

1. **Build Fails:**
   - Check Node.js version (use 16+)
   - Verify all dependencies in `package.json`
   - Check build logs

2. **API Connection Fails:**
   - Verify `REACT_APP_API_URL` is correct
   - Check Railway backend is running
   - Test backend URL directly

3. **CORS Errors:**
   - Backend CORS is already configured
   - Check Railway backend logs
   - Verify backend URL is correct

## 📊 Monitoring

### Railway Dashboard

- **Logs**: Real-time application logs
- **Metrics**: CPU, memory usage
- **Deployments**: Track deployment history
- **Variables**: Manage environment variables

### Vercel/Netlify Dashboard

- **Deployments**: Track frontend deployments
- **Analytics**: Performance metrics
- **Functions**: Serverless functions (if used)

## 🔄 Continuous Deployment

### Automatic Deployments

- **Railway**: Deploys on every push to main branch
- **Vercel**: Deploys on every push to main branch
- **Netlify**: Deploys on every push to main branch

### Manual Deployments

```bash
# Backend
railway up

# Frontend (Vercel)
vercel --prod

# Frontend (Netlify)
netlify deploy --prod
```

## 🎉 Success Indicators

✅ **Backend Successful When:**
- Railway shows green "Deployed" status
- Health check returns `{"status": "healthy"}`
- Trading decision endpoint works
- Portfolio endpoint shows data

✅ **Frontend Successful When:**
- Frontend loads without errors
- API calls work (no CORS errors)
- Trading decisions can be fetched
- Portfolio data displays correctly

✅ **Integration Successful When:**
- Frontend connects to backend
- All features work together
- No console errors
- Trading bot is fully functional

## 🚀 Next Steps

After successful deployment:

1. **Test all features** thoroughly
2. **Monitor performance** in dashboards
3. **Set up alerts** (optional)
4. **Configure custom domains** (optional)
5. **Share your trading bot** with others

## 📞 Support

### Getting Help

- **Backend Issues**: Check Railway logs and [DEPLOYMENT.md](DEPLOYMENT.md)
- **Frontend Issues**: Check [frontend/DEPLOYMENT.md](frontend/DEPLOYMENT.md)
- **Integration Issues**: Test endpoints with curl commands

### Useful Commands

```bash
# Test backend
curl https://your-app.railway.app/api/health

# View Railway logs
railway logs

# View Vercel logs
vercel logs

# Test frontend build locally
cd frontend && npm run build
```

---

## 🎯 Quick Deployment Checklist

- [ ] Backend deployed to Railway
- [ ] Environment variables set in Railway
- [ ] Backend endpoints tested
- [ ] Frontend deployed to Vercel/Netlify
- [ ] Environment variables set in frontend
- [ ] Frontend connects to backend
- [ ] All features tested
- [ ] No errors in console
- [ ] Trading bot is functional

**Your trading bot is now live! 🚀📈**

**Backend**: `https://your-app.railway.app`
**Frontend**: `https://your-project.vercel.app` 