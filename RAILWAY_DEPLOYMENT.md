# Railway Deployment Guide

Complete guide to deploying your Job Recommender API on Railway.

## 🚂 Quick Deployment

### Step 1: Push to GitHub

Make sure your code is on GitHub first:

```bash
git add .
git commit -m "Add Railway deployment config"
git push
```

### Step 2: Deploy to Railway

1. Go to https://railway.app
2. Click **New Project**
3. Select **Deploy from GitHub repo**
4. Choose your `job-recommender` repository
5. Railway will automatically detect the Dockerfile

### Step 3: Set Environment Variables ⚠️ CRITICAL

**Your deployment will fail without these!**

1. In Railway dashboard, click on your service
2. Go to the **Variables** tab
3. Click **+ New Variable** and add:

```
OPENAI_API_KEY=sk-your_actual_openai_api_key_here
FIRECRAWL_API_KEY=fc-your_actual_firecrawl_api_key_here
```

4. Railway will automatically redeploy with the new variables

### Step 4: Verify Deployment

1. Wait for deployment to complete (2-3 minutes)
2. Click on your service to get the public URL
3. Visit `https://your-app.railway.app/health`
4. Check API docs at `https://your-app.railway.app/docs`

## 🔧 Troubleshooting

### Error: "api_key client option must be set"

**Problem**: Environment variables not set in Railway

**Solution**:
1. Go to Railway dashboard → Your Service → Variables
2. Add `OPENAI_API_KEY` and `FIRECRAWL_API_KEY`
3. Save and redeploy

### Error: "Module not found"

**Problem**: Dependencies not installed

**Solution**:
```bash
# Ensure requirements.txt is up to date
pip freeze > requirements.txt
git add requirements.txt
git commit -m "Update requirements"
git push
```

### Error: "Port binding failed"

**Problem**: Railway uses dynamic ports

**Solution**: Update `Dockerfile` CMD to use Railway's PORT variable:

```dockerfile
CMD ["sh", "-c", "uvicorn app:app --host 0.0.0.0 --port ${PORT:-8000}"]
```

This is already configured in `railway.json`.

### Deployment Taking Too Long

**Problem**: Cold starts with large dependencies

**Solution**: 
- Railway's first deployment takes 3-5 minutes
- Subsequent deployments are faster (cached layers)
- Check logs: Railway dashboard → Deployments → View Logs

## 📊 Monitoring

### View Logs

```bash
# Via Railway CLI
railway logs

# Or in dashboard
Railway → Your Service → Deployments → Logs
```

### Check Metrics

1. Railway dashboard → Your Service → Metrics
2. Monitor CPU, Memory, Network usage
3. Set up alerts for failures

## 💰 Pricing

Railway's free tier includes:
- $5 credit per month
- Up to 500 hours of usage
- Automatic sleep after 30 minutes of inactivity

**Estimated costs for this app:**
- Minimal - mostly pays OpenAI and Firecrawl per request
- Railway hosting: ~$1-5/month (depending on usage)

## 🔒 Security Best Practices

### ✅ What's Already Protected

1. **.env file NOT in Git** - API keys safe
2. **Environment variables** - Set in Railway, not in code
3. **Non-root Docker user** - Security hardened
4. **Health checks** - Automatic monitoring

### 🔐 Additional Security

#### 1. Use Railway's Secret Management

Railway automatically encrypts environment variables.

#### 2. Rotate API Keys Regularly

Every 90 days:
1. Generate new OpenAI API key
2. Generate new Firecrawl API key
3. Update in Railway Variables
4. Delete old keys

#### 3. Enable CORS Restrictions (Production)

Edit `app.py`:

```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://yourdomain.com"],  # Your frontend URL
    allow_credentials=True,
    allow_methods=["POST"],
    allow_headers=["*"],
)
```

## 🚀 Custom Domain (Optional)

### Add Custom Domain

1. Railway dashboard → Your Service → Settings
2. Click **Generate Domain** or **Add Custom Domain**
3. If custom domain:
   - Add CNAME record: `your-app.railway.app`
   - Wait for DNS propagation (5-30 minutes)

### Enable HTTPS

Railway automatically provides free SSL certificates via Let's Encrypt.

## 📈 Scaling

### Vertical Scaling

Railway dashboard → Service → Settings → Resources:
- Adjust memory (up to 8GB)
- Adjust CPU (up to 8 vCPU)

### Horizontal Scaling

For multiple replicas:
1. Railway dashboard → Service → Settings
2. Enable **Multiple Replicas**
3. Set number of instances

**Note**: Your app is stateless, so it scales horizontally easily!

## 🔄 CI/CD (Automatic Deployments)

Railway automatically deploys on every push to main:

```bash
# Make changes locally
git add .
git commit -m "Update feature"
git push

# Railway automatically:
# 1. Detects push
# 2. Builds Docker image
# 3. Runs health checks
# 4. Deploys if successful
```

### Disable Auto-Deploy (Optional)

Railway dashboard → Service → Settings → Deploy Triggers
- Toggle off "Auto Deploy"

## 🧪 Testing Production

### Test Health Endpoint

```bash
curl https://your-app.railway.app/health
```

### Test Job Search

```bash
curl -X POST "https://your-app.railway.app/search-jobs" \
  -H "Content-Type: application/json" \
  -d '{
    "resume": "Data Scientist with Python experience",
    "num_jobs": 3,
    "num_recommendations": 2
  }'
```

### Use Test Script with Production URL

Edit `test_api.py`:

```python
# Change API_URL to your Railway URL
API_URL = "https://your-app.railway.app"
```

Then run:
```bash
python test_api.py
```

## 📝 Railway CLI Commands

```bash
# Login
railway login

# Link to project
railway link

# View logs
railway logs

# Set variables
railway variables set KEY=value

# Run command in Railway environment
railway run python test_api.py

# Open dashboard
railway open

# Deploy manually
railway up
```

## 🎯 Production Checklist

Before going live:

- [ ] Environment variables set in Railway
- [ ] Health endpoint returns 200
- [ ] API docs accessible at `/docs`
- [ ] Test with real resume data
- [ ] Monitor logs for errors
- [ ] Set up error alerting
- [ ] Configure custom domain (optional)
- [ ] Restrict CORS to your domain
- [ ] Set up monitoring/analytics
- [ ] Document API for users

## 🆘 Getting Help

### Railway Support

- Documentation: https://docs.railway.app
- Discord: https://discord.gg/railway
- Status: https://status.railway.app

### Check Deployment Status

```bash
# Via CLI
railway status

# Via browser
https://railway.app/dashboard
```

### Common Railway Issues

1. **Build fails**: Check `railway logs` for errors
2. **Deploy fails**: Verify Dockerfile and dependencies
3. **Runtime errors**: Check environment variables
4. **Slow response**: Check Railway metrics (might need scaling)

## 📚 Additional Resources

- [Railway Docs](https://docs.railway.app)
- [FastAPI Deployment](https://fastapi.tiangolo.com/deployment/)
- [Docker Best Practices](https://docs.docker.com/develop/dev-best-practices/)

---

## 🎉 Success!

Your API should now be live at:
```
https://your-app-name.railway.app
```

Test it:
- Health: `https://your-app-name.railway.app/health`
- Docs: `https://your-app-name.railway.app/docs`

Happy deploying! 🚀

