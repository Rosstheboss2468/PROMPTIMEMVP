# Vercel Deployment - Step by Step

## Prerequisites
✅ Your code is pushed to GitHub (if not, see Step 1 below)

---

## Step 1: Push to GitHub (If Not Done Yet)

### A. Create GitHub Repository
1. Go to **github.com** and sign in
2. Click the **"+"** icon (top right) → **"New repository"**
3. Repository name: `promptime-mvp`
4. Make it **Public** (or Private if you have GitHub Pro)
5. **DO NOT** check "Add a README file" or any other options
6. Click **"Create repository"**

### B. Push Your Code
Open PowerShell/Terminal in your project folder and run:

```bash
cd "c:\Users\ross\Documents\Promptime\promptime-mvp"

# Check what files will be committed
git status

# Add all files
git add .

# Commit
git commit -m "Ready for Vercel deployment"

# Add GitHub as remote (replace YOUR_USERNAME with your actual GitHub username)
git remote add origin https://github.com/YOUR_USERNAME/promptime-mvp.git

# Push to GitHub
git branch -M main
git push -u origin main
```

**If you get "remote already exists" error:**
```bash
git remote set-url origin https://github.com/YOUR_USERNAME/promptime-mvp.git
git push -u origin main
```

---

## Step 2: Sign Up for Vercel

1. Go to **vercel.com**
2. Click **"Sign Up"** (top right)
3. Choose **"Continue with GitHub"**
4. Authorize Vercel to access your GitHub account
5. Complete the sign-up process

---

## Step 3: Deploy Your Project

### A. Import Your Repository
1. In Vercel dashboard, click **"Add New..."** → **"Project"**
2. You'll see a list of your GitHub repositories
3. Find **"promptime-mvp"** and click **"Import"**

### B. Configure Project Settings
Vercel will auto-detect it's a Next.js project. You should see:

- **Framework Preset:** Next.js (auto-detected) ✅
- **Root Directory:** `./` (leave as is)
- **Build Command:** `npm run build` (auto-filled) ✅
- **Output Directory:** `.next` (auto-filled) ✅
- **Install Command:** `npm install` (auto-filled) ✅

**You don't need to change anything here!** Just click **"Deploy"** at the bottom.

### C. Add Environment Variable (CRITICAL!)
**BEFORE clicking Deploy**, or right after:

1. In the project configuration page, scroll down to **"Environment Variables"**
2. Click to expand it
3. Add a new variable:
   - **Name:** `OPENAI_API_KEY`
   - **Value:** Paste your actual OpenAI API key (from your `.env.local` file)
4. Click **"Add"**
5. Make sure it's added to **Production**, **Preview**, and **Development** environments

### D. Deploy!
1. Click the big **"Deploy"** button
2. Wait 1-2 minutes while Vercel builds your app
3. You'll see the build progress in real-time

---

## Step 4: Your Site is Live! 🎉

After deployment completes:
- Vercel will give you a URL like: `promptime-mvp.vercel.app`
- Click the URL to see your live site!
- Test your sign-up page and prompt optimization

---

## Step 5: Automatic Deployments (The Magic!)

From now on:
- Every time you push code to GitHub → Vercel automatically redeploys
- Every push to `main` branch → Production deployment
- Pull requests → Preview deployments (separate URLs)

---

## Important: Environment Variables

Your `.env.local` file is **NOT** pushed to GitHub (it's in `.gitignore`).

**You MUST add environment variables in Vercel:**
1. Go to your project in Vercel dashboard
2. Click **"Settings"** tab
3. Click **"Environment Variables"** in the sidebar
4. Add: `OPENAI_API_KEY` = your API key
5. Make sure it's enabled for **Production**, **Preview**, and **Development**

---

## Troubleshooting

### Build Fails?
- Check the build logs in Vercel dashboard
- Make sure `OPENAI_API_KEY` is set in Environment Variables
- Verify all dependencies are in `package.json`

### API Routes Not Working?
- Check that `OPENAI_API_KEY` environment variable is set correctly
- Check Vercel's "Functions" tab for error logs
- Make sure the variable is enabled for Production environment

### Site Works But API Calls Fail?
- Go to Vercel dashboard → Your Project → Settings → Environment Variables
- Verify `OPENAI_API_KEY` is there and has the correct value
- Redeploy after adding/updating environment variables

---

## Quick Checklist

- [ ] Code pushed to GitHub
- [ ] Signed up for Vercel with GitHub
- [ ] Imported repository in Vercel
- [ ] Added `OPENAI_API_KEY` environment variable
- [ ] Clicked Deploy
- [ ] Site is live and working!

---

## Need to Update Your Site?

Just push to GitHub:
```bash
git add .
git commit -m "Your update message"
git push
```

Vercel will automatically redeploy! 🚀

