#!/bin/bash

echo "🚀 Render Deployment Script for Trading Bot"
echo "============================================"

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
required_files=("render.yaml" "requirements.txt" "backend/app.py" "backend/models/paper_trade.py")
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
git commit -m "Prepare for Render deployment" || {
    echo "ℹ️ No changes to commit"
}

git push origin main || {
    echo "❌ Failed to push to GitHub"
    exit 1
}

echo "✅ Code pushed to GitHub"

echo ""
echo "🚀 Ready to deploy to Render!"
echo ""
echo "Next steps:"
echo ""
echo "1. Go to https://render.com"
echo "2. Sign up with GitHub"
echo "3. Click 'New +' → 'Web Service'"
echo "4. Connect your GitHub repository"
echo "5. Configure the service:"
echo "   - Name: trading-bot-backend"
echo "   - Environment: Python"
echo "   - Build Command: pip install -r requirements.txt"
echo "   - Start Command: python backend/app.py"
echo "6. Set environment variables:"
echo "   - GROQ_API_KEY=your_groq_api_key_here"
echo "   - GROQ_MODEL=llama3-70b-8192"
echo "7. Click 'Create Web Service'"
echo ""
echo "📖 For detailed instructions, see RENDER_DEPLOYMENT.md"
echo "🎉 Your trading bot will be deployed to Render!" 