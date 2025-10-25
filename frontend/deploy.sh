#!/bin/bash

echo "🎨 Frontend Deployment Script"
echo "============================="

# Check if we're in the frontend directory
if [ ! -f "package.json" ]; then
    echo "❌ Not in frontend directory. Please run this script from the frontend folder."
    exit 1
fi

# Check if backend URL is provided
if [ -z "$1" ]; then
    echo "❌ Please provide your Railway backend URL:"
    echo "   ./deploy.sh https://your-app.railway.app"
    exit 1
fi

BACKEND_URL=$1

echo "✅ Backend URL: $BACKEND_URL"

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

echo "✅ Git repository found"

# Check if all required files exist
required_files=("package.json" "public/index.html" "src/App.js" "src/components/TradeBot.js")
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

# Create .env.local with backend URL
echo "🔧 Creating environment file..."
echo "REACT_APP_API_URL=$BACKEND_URL" > .env.local
echo "✅ Created .env.local with backend URL"

# Install dependencies
echo "📦 Installing dependencies..."
npm install

if [ $? -ne 0 ]; then
    echo "❌ Failed to install dependencies"
    exit 1
fi

echo "✅ Dependencies installed"

# Build the project
echo "🔨 Building project..."
npm run build

if [ $? -ne 0 ]; then
    echo "❌ Build failed"
    exit 1
fi

echo "✅ Build successful"

# Push to GitHub
echo "📤 Pushing to GitHub..."
git add .
git commit -m "Prepare for frontend deployment" || {
    echo "ℹ️ No changes to commit"
}

git push origin main || {
    echo "❌ Failed to push to GitHub"
    exit 1
}

echo "✅ Code pushed to GitHub"

echo ""
echo "🚀 Frontend is ready for deployment!"
echo ""
echo "Choose your deployment platform:"
echo ""
echo "1. Vercel (Recommended):"
echo "   - Go to https://vercel.com"
echo "   - Sign in with GitHub"
echo "   - Create new project from your repository"
echo "   - Set environment variable: REACT_APP_API_URL=$BACKEND_URL"
echo ""
echo "2. Netlify:"
echo "   - Go to https://netlify.com"
echo "   - Sign in with GitHub"
echo "   - Create new site from Git"
echo "   - Set build command: npm run build"
echo "   - Set publish directory: build"
echo "   - Set environment variable: REACT_APP_API_URL=$BACKEND_URL"
echo ""
echo "3. Railway:"
echo "   - Add new service to your Railway project"
echo "   - Choose GitHub repository"
echo "   - Set root directory: frontend"
echo "   - Set build command: npm run build"
echo "   - Set start command: npx serve -s build -l \$PORT"
echo "   - Set environment variable: REACT_APP_API_URL=$BACKEND_URL"
echo ""
echo "📖 For detailed instructions, see frontend/DEPLOYMENT.md"
echo "🎉 Your frontend is ready to deploy!" 