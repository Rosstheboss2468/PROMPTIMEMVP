# Deployment Guide for Promptime.ai

## Step 1: Push to GitHub First ✅

Yes, you need to push to GitHub first! Here's how:

### A. Create a GitHub Repository

1. Go to [github.com](https://github.com) and sign in
2. Click the "+" icon in the top right → "New repository"
3. Name it: `promptime-mvp` (or whatever you want)
4. **Don't** initialize with README, .gitignore, or license (you already have these)
5. Click "Create repository"

### B. Push Your Code to GitHub

Run these commands in your terminal (from your project directory):

```bash
# Make sure you're in the project directory
cd "c:\Users\ross\Documents\Promptime\promptime-mvp"

# Check if git is initialized (it should be)
git status

# Add all your files
git add .

# Commit your changes
git commit -m "Initial commit: Promptime MVP with sign-up feature"

# Add your GitHub repository as remote (replace YOUR_USERNAME with your GitHub username)
git remote add origin https://github.com/YOUR_USERNAME/promptime-mvp.git

# Push to GitHub
git branch -M main
git push -u origin main
```

**Note:** If you get an error about the remote already existing, you can update it:
```bash
git remote set-url origin https://github.com/YOUR_USERNAME/promptime-mvp.git
```

---

## Step 2: Deploy to Vercel (Recommended - Easiest for Next.js)

Vercel is made by the creators of Next.js and is the easiest option:

### A. Sign Up / Sign In
1. Go to [vercel.com](https://vercel.com)
2. Click "Sign Up" and choose "Continue with GitHub"
3. Authorize Vercel to access your GitHub account

### B. Deploy Your Project
1. Click "Add New..." → "Project"
2. Find your `promptime-mvp` repository and click "Import"
3. Vercel will auto-detect it's a Next.js project
4. **Important:** Add your environment variable:
   - Go to "Environment Variables"
   - Add: `OPENAI_API_KEY` = your actual OpenAI API key
5. Click "Deploy"

### C. Your Site is Live! 🎉
- Vercel will give you a URL like: `promptime-mvp.vercel.app`
- Every time you push to GitHub, Vercel automatically redeploys!

---

## Step 3: Alternative Hosting Options

### Option 2: Netlify
1. Go to [netlify.com](https://netlify.com) and sign up with GitHub
2. Click "Add new site" → "Import an existing project"
3. Select your GitHub repo
4. Build command: `npm run build`
5. Publish directory: `.next`
6. Add environment variable: `OPENAI_API_KEY`

### Option 3: Railway
1. Go to [railway.app](https://railway.app) and sign up with GitHub
2. Click "New Project" → "Deploy from GitHub repo"
3. Select your repository
4. Add environment variable: `OPENAI_API_KEY`
5. Railway will auto-detect Next.js and deploy

### Option 4: Render
1. Go to [render.com](https://render.com) and sign up
2. Click "New" → "Web Service"
3. Connect your GitHub repo
4. Build command: `npm install && npm run build`
5. Start command: `npm start`
6. Add environment variable: `OPENAI_API_KEY`

---

## Important Notes

### Environment Variables
Your `.env.local` file is NOT pushed to GitHub (it's in `.gitignore`). You MUST add your environment variables in your hosting platform's dashboard:

- **Variable Name:** `OPENAI_API_KEY`
- **Value:** Your actual OpenAI API key

### Custom Domain (Optional)
After deployment, you can add a custom domain:
- Vercel: Settings → Domains → Add your domain
- Other platforms have similar options

### Free Tier Limits
- **Vercel:** Free tier is generous for MVPs
- **Netlify:** 100GB bandwidth/month free
- **Railway:** $5 credit/month (then pay-as-you-go)
- **Render:** Free tier with limitations

---

## Quick Checklist

- [ ] Code pushed to GitHub
- [ ] Repository is public (or you've given hosting platform access)
- [ ] Environment variable `OPENAI_API_KEY` added to hosting platform
- [ ] Site is deployed and accessible
- [ ] Test the sign-up feature works
- [ ] Test the prompt optimization feature works

---

## Troubleshooting

**"Build failed"**
- Check that all dependencies are in `package.json`
- Make sure `OPENAI_API_KEY` is set in environment variables

**"API route not working"**
- Verify environment variables are set correctly
- Check the hosting platform's logs for errors

**"Module not found"**
- Make sure `node_modules` is in `.gitignore` (it should be)
- The hosting platform will run `npm install` automatically

---

## Need Help?
- Vercel Docs: https://vercel.com/docs
- Next.js Deployment: https://nextjs.org/docs/deployment

