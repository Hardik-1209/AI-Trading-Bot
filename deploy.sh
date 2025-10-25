#!/bin/bash

echo "🚀 Railway Deployment Script for Trading Bot"
echo "============================================="

# Check if git is installed
if ! command -v git &> /dev/null; then
    echo "❌ Git is not installed. Please install Git first."
    exit 1
fi

# Check if we're in a git repository
if ! git rev-parse --git-dir > /dev/null 2>&1; then
    echo "❌ Not in a git repository. Please initialize git first:"
    echo "   git init"
    echo "   git add ."
    echo "   git commit -m 'Initial commit'"
    exit 1
fi

# Check if we have a remote repository
if ! git remote get-url origin &> /dev/null; then
    echo "❌ No remote repository found. Please add your GitHub repository:"
    echo "   git remote add origin https://github.com/yourusername/your-repo.git"
    exit 1
fi

echo "✅ Git repository found"

# Check if all required files exist
required_files=("Procfile" "railway.json" "requirements.txt" "runtime.txt" "backend/app.py")
missing_files=()

for file in "${required_files[@]}"; do
    if [ ! -f "$file" ]; then
        missing_files+=("$file")
    fi
done

if [ ${#missing_files[@]} -ne 0 ]; then
    echo "❌ Missing required files:"
    for file in "${missing_files[@]}"; do
        echo "   - $file"
    done
    exit 1
fi

echo "✅ All required files found"

# Push to GitHub
echo "📤 Pushing to GitHub..."
git add .
git commit -m "Prepare for Railway deployment" || {
    echo "❌ No changes to commit"
}

git push origin main || {
    echo "❌ Failed to push to GitHub"
    exit 1
}

echo "✅ Code pushed to GitHub"

# Check if Railway CLI is installed
if command -v railway &> /dev/null; then
    echo "✅ Railway CLI found"
    echo ""
    echo "🚀 Ready to deploy! Run these commands:"
    echo ""
    echo "1. Login to Railway:"
    echo "   railway login"
    echo ""
    echo "2. Initialize and deploy:"
    echo "   railway init"
    echo "   railway up"
    echo ""
    echo "3. Set environment variables:"
    echo "   railway variables set GROQ_API_KEY=your_groq_api_key_here"
    echo "   railway variables set GROQ_MODEL=llama3-70b-8192"
    echo ""
    echo "4. Open your app:"
    echo "   railway open"
else
    echo "ℹ️ Railway CLI not found. You can:"
    echo ""
    echo "Option 1: Install Railway CLI"
    echo "   npm install -g @railway/cli"
    echo ""
    echo "Option 2: Deploy via Railway Dashboard"
    echo "   1. Go to https://railway.app"
    echo "   2. Sign in with GitHub"
    echo "   3. Create new project"
    echo "   4. Select your repository"
    echo "   5. Set environment variables"
fi

echo ""
echo "📖 For detailed instructions, see DEPLOYMENT.md"
echo "🎉 Your trading bot is ready for deployment!" 