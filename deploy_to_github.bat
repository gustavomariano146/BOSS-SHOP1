@echo off
echo ========================================
echo BOSS SHOPP - Deploy to GitHub
echo ========================================

echo Initializing Git repository...
git init

echo Adding all files...
git add .

echo Creating initial commit...
git commit -m "Initial commit - Boss Shopp E-commerce Platform"

echo Adding remote repository...
git remote add origin https://github.com/gustavomariano146/boss-shop.git

echo Pushing to GitHub...
git branch -M main
git push -u origin main

echo ========================================
echo Deploy completed!
echo ========================================
echo Your project is now available at:
echo https://github.com/gustavomariano146/boss-shop
echo 
echo To deploy on Render:
echo 1. Go to https://render.com
echo 2. Connect your GitHub account
echo 3. Create a new Web Service
echo 4. Select the boss-shop repository
echo 5. Render will automatically use the render.yaml configuration
echo ========================================

pause