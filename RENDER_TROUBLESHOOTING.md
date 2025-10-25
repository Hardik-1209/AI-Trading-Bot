# 🔧 Render Deployment Troubleshooting

This guide helps fix common deployment issues on Render.

## 🚨 Common Build Errors

### 1. Python Version Compatibility Issues

**Error:** `pandas` or `numpy` build fails with Python 3.13
```
error: too few arguments to function '_PyLong_AsByteArray'
```

**Solution:**
- Use Python 3.11.7 (already configured in `render.yaml`)
- Use compatible package versions in `requirements-minimal.txt`
- Make sure `runtime.txt` specifies `python-3.11.7`

### 2. Package Installation Failures

**Error:** `pip install` fails during build

**Solutions:**
1. **Use minimal requirements:**
   ```bash
   pip install -r requirements-minimal.txt
   ```

2. **Install packages one by one:**
   ```bash
   pip install flask==2.3.3
   pip install flask-cors==4.0.0
   pip install groq==0.4.2
   # ... etc
   ```

3. **Use pre-built wheels:**
   ```bash
   pip install --only-binary=all -r requirements-minimal.txt
   ```

### 3. Memory Issues

**Error:** Build fails due to insufficient memory

**Solutions:**
- Use smaller package versions
- Remove unnecessary dependencies
- Use `requirements-minimal.txt`

### 4. Timeout Issues

**Error:** Build times out after 15 minutes

**Solutions:**
- Use faster package versions
- Remove heavy dependencies
- Use pre-built wheels

## 🛠️ Quick Fixes

### Option 1: Use Minimal Requirements (Recommended)

1. **Update render.yaml:**
   ```yaml
   buildCommand: pip install -r requirements-minimal.txt
   ```

2. **Use requirements-minimal.txt** (already created)

3. **Redeploy** on Render

### Option 2: Manual Package Installation

1. **Create a custom build script:**
   ```bash
   #!/bin/bash
   pip install flask==2.3.3
   pip install flask-cors==4.0.0
   pip install groq==0.4.2
   pip install ccxt==4.1.77
   pip install ta==0.10.2
   pip install pandas==1.5.3
   pip install numpy==1.24.3
   pip install python-dotenv==1.0.0
   pip install schedule==1.2.0
   pip install requests==2.31.0
   ```

2. **Update render.yaml:**
   ```yaml
   buildCommand: chmod +x build.sh && ./build.sh
   ```

### Option 3: Alternative Package Versions

If pandas still fails, try these versions:

```txt
pandas==1.4.4
numpy==1.21.6
```

## 🔍 Debugging Steps

### 1. Check Build Logs

In Render dashboard:
1. Go to your service
2. Click "Logs" tab
3. Look for error messages
4. Check the build process

### 2. Test Locally

```bash
# Test with same Python version
python3.11 -m pip install -r requirements-minimal.txt
python3.11 backend/app.py
```

### 3. Check Package Compatibility

```bash
# Check if packages are compatible
pip check
```

## 📋 Environment Variables

Make sure these are set in Render:

| Variable | Value | Required |
|----------|-------|----------|
| `GROQ_API_KEY` | `your_api_key` | ✅ Yes |
| `GROQ_MODEL` | `llama3-70b-8192` | ❌ No (default) |
| `PYTHON_VERSION` | `3.11.7` | ❌ No (default) |
| `PYTHONUNBUFFERED` | `1` | ❌ No (default) |

## 🚀 Alternative Deployment Options

If Render continues to have issues:

### 1. Railway (Paid - $5/month)
- More reliable builds
- Better Python support
- Faster deployments

### 2. Fly.io (Free tier)
- Good Python support
- More control over build process
- Requires more setup

### 3. Heroku (Paid - $7/month)
- Classic Python hosting
- Very reliable
- Good documentation

## 📞 Getting Help

### Render Support
- **Documentation:** [docs.render.com](https://docs.render.com)
- **Community:** [community.render.com](https://community.render.com)
- **Status:** [status.render.com](https://status.render.com)

### Common Issues Forum
- Check if others have similar issues
- Look for workarounds
- Report bugs if needed

## ✅ Success Checklist

Before deploying:

- [ ] `runtime.txt` specifies `python-3.11.7`
- [ ] `requirements-minimal.txt` has compatible versions
- [ ] `render.yaml` uses correct build command
- [ ] Environment variables are set
- [ ] All required files are committed to GitHub
- [ ] Local test passes: `python test_deployment.py`

## 🔄 Redeployment

After fixing issues:

1. **Commit changes:**
   ```bash
   git add .
   git commit -m "Fix Render deployment issues"
   git push origin main
   ```

2. **Redeploy on Render:**
   - Go to your service dashboard
   - Click "Manual Deploy"
   - Or wait for automatic deployment

3. **Monitor logs:**
   - Watch build process
   - Check for new errors
   - Verify service starts correctly

---

**Need more help?** Check the logs in Render dashboard and look for specific error messages. 