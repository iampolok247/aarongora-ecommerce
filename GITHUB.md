# GitHub Repository Setup & Deployment Guide

## Step 1: Create GitHub Repository

1. Go to [GitHub](https://github.com)
2. Click the "+" icon in the top right corner
3. Select "New repository"
4. Repository name: `aarongora-ecommerce`
5. Description: "Modern e-commerce platform with Django, MongoDB, and React"
6. Choose visibility (Public or Private)
7. Do NOT initialize with README (we already have one)
8. Click "Create repository"

## Step 2: Push to GitHub

Once the repository is created, run these commands in your terminal:

```bash
cd /Users/jrpolok/Aarongora

# Add the remote repository (replace YOUR_USERNAME with your GitHub username)
git remote add origin https://github.com/YOUR_USERNAME/aarongora-ecommerce.git

# Verify the remote was added
git remote -v

# Push to GitHub
git branch -M main
git push -u origin main
```

## Step 3: Repository Structure on GitHub

Your repository will have the following structure:

```
aarongora-ecommerce/
├── README.md                    # Project overview
├── SETUP.md                     # Detailed setup instructions
├── STRUCTURE.md                 # Project structure documentation
├── GITHUB.md                    # This file
├── quickstart.sh                # Quick setup script
├── .gitignore                   # Git ignore rules
├── backend/                     # Django backend
└── frontend/                    # React frontend
```

## Step 4: Set Up GitHub Actions (Optional)

Create `.github/workflows/django-tests.yml` for automated testing:

```yaml
name: Django Tests

on:
  push:
    branches: [ main ]
  pull_request:
    branches: [ main ]

jobs:
  test:
    runs-on: ubuntu-latest
    
    services:
      mongodb:
        image: mongo:6.0
        ports:
          - 27017:27017
    
    steps:
    - uses: actions/checkout@v2
    
    - name: Set up Python
      uses: actions/setup-python@v2
      with:
        python-version: 3.10
    
    - name: Install dependencies
      run: |
        cd backend
        python -m pip install --upgrade pip
        pip install -r requirements.txt
    
    - name: Run tests
      run: |
        cd backend
        python manage.py test
```

## Step 5: Protect Your Secrets

### Important Security Notes:

1. **Never commit these files:**
   - `backend/.env`
   - `frontend/.env.local`
   - `backend/venv/`
   - `frontend/node_modules/`

2. **Already protected in `.gitignore`:**
   - All environment files
   - Virtual environments
   - Database files
   - Media uploads

3. **For production deployment, use environment variables:**
   - GitHub Secrets (for CI/CD)
   - Server environment variables
   - Cloud provider's secret management

## Step 6: Collaborate with Team

### Branch Strategy:

```bash
# Create a new feature branch
git checkout -b feature/user-authentication

# Make changes and commit
git add .
git commit -m "Add user authentication feature"

# Push to GitHub
git push origin feature/user-authentication

# Create Pull Request on GitHub
```

### Recommended Branches:
- `main` - Production-ready code
- `develop` - Development branch
- `feature/*` - Feature branches
- `bugfix/*` - Bug fix branches
- `hotfix/*` - Urgent fixes

## Step 7: Deploy to Production

### Option 1: Deploy to Heroku

**Backend:**
```bash
# Install Heroku CLI
brew tap heroku/brew && brew install heroku

# Login
heroku login

# Create app
heroku create aarongora-backend

# Add MongoDB Atlas addon
heroku addons:create mongolab:sandbox

# Set environment variables
heroku config:set SECRET_KEY=your-secret-key
heroku config:set DEBUG=False

# Deploy
git push heroku main
```

**Frontend:**
```bash
# Build frontend
cd frontend
npm run build

# Deploy to Netlify, Vercel, or GitHub Pages
```

### Option 2: Deploy to AWS

1. **Backend (EC2 + MongoDB Atlas):**
   - Set up EC2 instance
   - Install Python, Nginx, Gunicorn
   - Configure MongoDB Atlas
   - Set up SSL with Let's Encrypt

2. **Frontend (S3 + CloudFront):**
   - Build React app
   - Upload to S3
   - Configure CloudFront for CDN
   - Set up custom domain

### Option 3: Deploy to DigitalOcean

1. Create Droplet
2. Install dependencies
3. Configure MongoDB
4. Set up Nginx reverse proxy
5. Configure SSL certificates

## Step 8: Environment Variables for Production

### Backend Production `.env`:
```bash
SECRET_KEY=your-super-secret-production-key
DEBUG=False
ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com

MONGO_DB_NAME=aarongora_prod
MONGO_HOST=your-mongo-atlas-url
MONGO_USER=prod_user
MONGO_PASSWORD=secure-password

JWT_SECRET_KEY=jwt-production-secret
JWT_ACCESS_TOKEN_LIFETIME=30
JWT_REFRESH_TOKEN_LIFETIME=720

CORS_ALLOWED_ORIGINS=https://yourdomain.com,https://www.yourdomain.com
```

### Frontend Production `.env.local`:
```bash
REACT_APP_API_URL=https://api.yourdomain.com
REACT_APP_NAME=Aarongora
```

## Step 9: Continuous Deployment

### With GitHub Actions:

```yaml
name: Deploy to Production

on:
  push:
    branches: [ main ]

jobs:
  deploy:
    runs-on: ubuntu-latest
    
    steps:
    - uses: actions/checkout@v2
    
    - name: Deploy to server
      uses: appleboy/ssh-action@master
      with:
        host: ${{ secrets.HOST }}
        username: ${{ secrets.USERNAME }}
        key: ${{ secrets.SSH_KEY }}
        script: |
          cd /var/www/aarongora
          git pull origin main
          cd backend && source venv/bin/activate
          pip install -r requirements.txt
          python manage.py migrate
          sudo systemctl restart gunicorn
          cd ../frontend && npm install
          npm run build
```

## Step 10: Monitoring and Maintenance

### Set up monitoring:
1. **Application Monitoring:**
   - Sentry for error tracking
   - Google Analytics for user analytics
   - New Relic for performance

2. **Server Monitoring:**
   - UptimeRobot for uptime monitoring
   - CloudWatch (AWS) or similar

3. **Database Monitoring:**
   - MongoDB Atlas monitoring
   - Regular backups

### Regular Maintenance:
```bash
# Update dependencies
cd backend && pip list --outdated
pip install -U package_name

cd frontend && npm outdated
npm update

# Run security audits
npm audit fix

# Database backups
mongodump --uri="mongodb://..." --out=/backup/$(date +%Y%m%d)
```

## Step 11: Documentation

### Keep README updated with:
- Latest feature additions
- API endpoint changes
- Deployment instructions
- Known issues and solutions
- Contributing guidelines

### Use GitHub Wiki for:
- Detailed API documentation
- User guides
- Admin panel guide
- Seller panel guide

## Step 12: Release Management

### Version Tagging:
```bash
# Tag a release
git tag -a v1.0.0 -m "Initial release"
git push origin v1.0.0

# Create GitHub Release
# Go to Releases → Draft a new release
# Select tag, add release notes, attach binaries if needed
```

## Helpful GitHub Commands

```bash
# Clone repository
git clone https://github.com/YOUR_USERNAME/aarongora-ecommerce.git

# Pull latest changes
git pull origin main

# Create branch
git checkout -b feature/new-feature

# Stage changes
git add .

# Commit changes
git commit -m "Descriptive commit message"

# Push to GitHub
git push origin branch-name

# Merge branch
git checkout main
git merge feature/new-feature

# Delete branch
git branch -d feature/new-feature
git push origin --delete feature/new-feature

# View commit history
git log --oneline --graph --all

# Undo last commit (keep changes)
git reset --soft HEAD~1

# Discard local changes
git checkout -- filename
```

## Support and Community

- **Issues:** Use GitHub Issues for bug reports and feature requests
- **Discussions:** Use GitHub Discussions for questions and ideas
- **Pull Requests:** Welcome contributions following the contributing guidelines
- **Wiki:** Check the Wiki for detailed documentation

---

**Happy coding and deploying! 🚀**
