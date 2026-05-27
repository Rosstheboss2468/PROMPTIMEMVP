# OpenClaw Multi-Agent Deployment Method
**Complete Step-by-Step Guide for Contabo Server Deployment**

---

## 📋 Pre-Deployment Checklist

Before starting, ensure you have:

- [ ] Contabo VPS server provisioned
- [ ] Server IP address
- [ ] Root password (or admin credentials)
- [ ] SSH client installed (Windows: built-in OpenSSH, macOS/Linux: native)
- [ ] Deployment script downloaded (`deploy-openclaw.sh`)

---

## 🚀 Deployment Process

### Phase 1: Initial Server Access

#### Option A: SSH Connection (Preferred)

1. **Test SSH connectivity:**
   ```bash
   ssh root@167.86.78.16
   ```

2. **If connection refused:**
   - Wait 5-10 minutes (server might still be provisioning)
   - Try again
   - If still fails, proceed to Option B

#### Option B: VNC Console (Fallback)

1. **Access Contabo Control Panel:**
   - Go to: https://my.contabo.com/
   - Login with your credentials

2. **Navigate to your server:**
   - Click on "Your Services" or "Cloud VPS"
   - Select your server from the list

3. **Open VNC Console:**
   - Look for: "Console", "noVNC", "Remote Console", or "Web Console" button
   - Click to open in new window/tab

4. **Login to server:**
   ```
   Username: root
   Password: [your root password]
   ```

5. **Enable SSH (if not working):**
   ```bash
   # Install and start SSH
   apt update
   apt install -y openssh-server
   systemctl start sshd
   systemctl enable sshd
   
   # Allow through firewall
   ufw allow 22/tcp
   ```

---

### Phase 2: Fix Network Issues (If Needed)

If you get "No internet connection" error:

#### Step 1: Check Network Status
```bash
# View network interfaces
ip addr show

# View routing table
ip route show

# Test connectivity
ping -c 4 8.8.8.8
```

#### Step 2: Restart Networking
```bash
# Restart network service
systemctl restart networking

# Or NetworkManager
systemctl restart NetworkManager

# Check status
systemctl status networking
```

#### Step 3: Reboot (If Above Doesn't Work)
```bash
reboot
```

Wait 2 minutes, reconnect via VNC, and test again:
```bash
ping -c 4 8.8.8.8
```

#### Step 4: Manual Network Configuration (Last Resort)

Get network details from Contabo control panel, then:

```bash
# Edit netplan configuration
nano /etc/netplan/01-netcfg.yaml
```

Use this template (adjust values from Contabo panel):
```yaml
network:
  version: 2
  renderer: networkd
  ethernets:
    eth0:  # or ens3, check with: ip addr show
      addresses:
        - YOUR_IP/24  # e.g., 167.86.78.16/24
      gateway4: YOUR_GATEWAY  # e.g., 167.86.78.1
      nameservers:
        addresses:
          - 8.8.8.8
          - 8.8.4.4
```

Apply configuration:
```bash
netplan apply
```

Test:
```bash
ping -c 4 8.8.8.8
```

---

### Phase 3: Upload Deployment Script

#### Method 1: SCP Upload (From Local Machine)

**Windows PowerShell / macOS / Linux Terminal:**
```bash
scp deploy-openclaw.sh root@YOUR_SERVER_IP:/root/
```

Enter password when prompted.

#### Method 2: Direct Creation (In VNC Console)

If SCP fails, create the file directly on the server:

```bash
# Create new file
nano /root/deploy-openclaw.sh

# Paste entire script content
# (Copy from deploy-openclaw.sh file)

# Save and exit:
# Ctrl+X, then Y, then Enter
```

#### Method 3: Download from URL (If Hosted)

```bash
# If you've uploaded the script to GitHub or Pastebin
curl -o /root/deploy-openclaw.sh https://YOUR_URL/deploy-openclaw.sh

# Or with wget
wget -O /root/deploy-openclaw.sh https://YOUR_URL/deploy-openclaw.sh
```

---

### Phase 4: Run Deployment

```bash
# Navigate to script location
cd /root

# Verify script exists
ls -la deploy-openclaw.sh

# Make executable
chmod +x deploy-openclaw.sh

# Run deployment
./deploy-openclaw.sh
```

**Deployment Time:** Approximately 5-10 minutes

#### What You'll See:

```
========================================================================
  Pre-flight Checks
========================================================================

[INFO] ✓ Running as root
[INFO] ✓ Internet connectivity OK
[INFO] System Resources:
[INFO]   RAM: 32GB
[INFO]   Disk: 400GB

========================================================================
  System Update & Essential Tools Installation
========================================================================

[INFO] Updating package lists...
[INFO] Upgrading existing packages...
[INFO] Installing essential tools...
[INFO] ✓ Essential tools installed

========================================================================
  Docker Installation
========================================================================

[INFO] Installing Docker...
[INFO] ✓ Docker installation complete

... (continues through all phases)
```

**Do not interrupt the script while it's running!**

---

### Phase 5: Post-Deployment Configuration

When deployment completes, you'll see:

```
╔═══════════════════════════════════════════════════════════════╗
║                                                               ║
║         OpenClaw Multi-Agent System                           ║
║         Successfully Deployed!                                ║
║                                                               ║
╚═══════════════════════════════════════════════════════════════╝

Next Steps:
─────────────────────────────────────────────────────────────────
1. ⚠️  IMPORTANT: Add your OAuth token to .env file
```

#### Step 1: Get OAuth Token

**Option A: On the Server**
```bash
# Install Claude Code CLI
npm install -g @anthropic-ai/claude-code

# Login (opens browser)
claude-code auth login

# Extract token
cat ~/.config/claude-code/auth.json | jq -r '.access_token'
```

**Option B: On Your Local Machine**
```bash
# Install on your computer
npm install -g @anthropic-ai/claude-code

# Login
claude-code auth login

# Get token
cat ~/.config/claude-code/auth.json | jq -r '.access_token'

# Copy this token to paste on server
```

#### Step 2: Add Token to Configuration

```bash
# Edit environment file
nano /opt/openclaw/.env
```

Find this line:
```
CLAUDE_CODE_OAUTH_TOKEN=PASTE_YOUR_OAUTH_TOKEN_HERE
```

Replace `PASTE_YOUR_OAUTH_TOKEN_HERE` with your actual token.

**Save:**
- Press `Ctrl+X`
- Press `Y` to confirm
- Press `Enter`

#### Step 3: Restart Services

```bash
cd /opt/openclaw
docker compose restart
```

Wait 30 seconds for services to restart.

---

### Phase 6: Verify Installation

#### Run Health Check

```bash
/opt/openclaw/scripts/health-check.sh
```

**Expected Output:**
```
===================================
  OpenClaw Health Check
  [Current Date/Time]
===================================

Container Status:
-----------------------------------
NAME                    STATUS              
openclaw-nginx          Up X minutes
agent-1-devops          Up X minutes
agent-2-security        Up X minutes
openclaw-postgres       Up X minutes
openclaw-redis          Up X minutes
openclaw-minio          Up X minutes

Database Status:
-----------------------------------
✓ PostgreSQL: OK

Redis Status:
-----------------------------------
✓ Redis: OK

MinIO Status:
-----------------------------------
✓ MinIO: OK
```

#### Test Web Access

**From your web browser, visit:**

- Main dashboard: `http://YOUR_SERVER_IP/`
- DevOps Agent: `http://YOUR_SERVER_IP/agent-1/`
- Security Agent: `http://YOUR_SERVER_IP/agent-2/`
- Health check: `http://YOUR_SERVER_IP/health`
- MinIO console: `http://YOUR_SERVER_IP:9001`

You should see responses from all endpoints.

#### View Credentials

```bash
cat /opt/openclaw/CREDENTIALS.txt
```

**Keep this information secure!**

---

### Phase 7: Install Skills in Agents

#### Agent 1: DevOps Agent

```bash
# Enter agent container
docker exec -it agent-1-devops bash

# Install DevOps skills
npx clawdhub@latest install github
npx clawdhub@latest install github-pr
npx clawdhub@latest install docker
npx clawdhub@latest install kubernetes
npx clawdhub@latest install vercel
npx clawdhub@latest install slack
npx clawdhub@latest install discord

# Exit container
exit
```

#### Agent 2: Security Agent

```bash
# Enter agent container
docker exec -it agent-2-security bash

# Install security skills
npx clawdhub@latest install shannon-pentester
npx clawdhub@latest install code-quality-checker
npx clawdhub@latest install security-audit
npx clawdhub@latest install github
npx clawdhub@latest install jira

# Exit container
exit
```

#### Install Shared Skills (Optional)

```bash
# Skills available to all agents
cd /opt/openclaw/skills/shared

# Example: n8n workflow library
npx clawdhub@latest install n8n-workflow-library
```

---

## 🛠️ Common Issues & Solutions

### Issue 1: SSH Connection Refused

**Symptoms:**
```
ssh: connect to host X.X.X.X port 22: Connection refused
```

**Solutions:**

1. **Wait 5-10 minutes** - server might still be provisioning
2. **Use VNC console** to access server directly
3. **Enable SSH manually:**
   ```bash
   apt install -y openssh-server
   systemctl start sshd
   systemctl enable sshd
   ufw allow 22/tcp
   ```

### Issue 2: No Internet Connection

**Symptoms:**
```
[ERROR] No internet connection
```

**Solutions:**

1. **Restart networking:**
   ```bash
   systemctl restart networking
   ```

2. **Reboot server:**
   ```bash
   reboot
   ```

3. **Check network configuration** (see Phase 2)

### Issue 3: Docker Compose Fails to Start

**Symptoms:**
```
Error: Cannot connect to Docker daemon
```

**Solutions:**

```bash
# Start Docker service
systemctl start docker
systemctl enable docker

# Verify Docker is running
docker --version
docker ps
```

### Issue 4: Permission Denied on Scripts

**Symptoms:**
```
bash: ./deploy-openclaw.sh: Permission denied
```

**Solution:**
```bash
chmod +x deploy-openclaw.sh
chmod +x /opt/openclaw/scripts/*.sh
```

### Issue 5: OAuth Token Invalid

**Symptoms:**
```
Authentication failed
Invalid token
```

**Solutions:**

1. **Refresh token:**
   ```bash
   claude-code auth login
   cat ~/.config/claude-code/auth.json | jq -r '.access_token'
   ```

2. **Update .env file:**
   ```bash
   nano /opt/openclaw/.env
   # Paste new token
   ```

3. **Restart services:**
   ```bash
   docker compose restart
   ```

### Issue 6: Out of Memory

**Symptoms:**
```
Container killed (OOMKilled)
```

**Solutions:**

1. **Check memory usage:**
   ```bash
   free -h
   docker stats
   ```

2. **Add swap space:**
   ```bash
   fallocate -l 8G /swapfile
   chmod 600 /swapfile
   mkswap /swapfile
   swapon /swapfile
   echo '/swapfile none swap sw 0 0' >> /etc/fstab
   ```

3. **Reduce resource limits** in `docker-compose.yml`

### Issue 7: Port Already in Use

**Symptoms:**
```
Error: bind: address already in use
```

**Solutions:**

```bash
# Find what's using the port (e.g., port 80)
lsof -i :80
netstat -tulpn | grep :80

# Kill the process or stop the service
systemctl stop nginx  # if nginx is running outside Docker
systemctl stop apache2  # if Apache is running
```

---

## 📊 System Management

### Essential Commands

#### Service Management

```bash
# Start all services
cd /opt/openclaw
docker compose up -d

# Stop all services
docker compose down

# Restart all services
docker compose restart

# Restart specific service
docker compose restart agent-1-devops

# View service status
docker compose ps

# View resource usage
docker stats
```

#### Log Management

```bash
# View all logs
docker compose logs -f

# View specific agent logs
docker logs -f agent-1-devops
docker logs -f agent-2-security

# View last 100 lines
docker logs --tail=100 agent-1-devops

# Save logs to file
docker compose logs > /opt/openclaw/logs/full-logs.txt
```

#### Container Access

```bash
# Enter DevOps agent
docker exec -it agent-1-devops bash

# Enter Security agent
docker exec -it agent-2-security bash

# Enter PostgreSQL
docker exec -it openclaw-postgres psql -U openclaw -d openclaw

# Enter Redis
docker exec -it openclaw-redis redis-cli -a YOUR_REDIS_PASSWORD

# Exit any container
exit
```

#### Health & Monitoring

```bash
# Run health check
/opt/openclaw/scripts/health-check.sh

# Check disk usage
df -h /opt/openclaw

# Check system resources
htop

# View network connections
netstat -tulpn

# Check firewall status
ufw status verbose
```

#### Backup & Restore

```bash
# Manual backup
/opt/openclaw/scripts/backup.sh

# List backups
ls -lh /opt/openclaw/backups/

# Restore from backup (example)
cd /opt/openclaw
docker compose down
# Restore database
gunzip < backups/YYYY-MM-DD/postgres.sql.gz | \
  docker exec -i openclaw-postgres psql -U openclaw openclaw
# Restore workspaces
tar -xzf backups/YYYY-MM-DD/agent-workspaces.tar.gz -C /
docker compose up -d
```

#### Updates & Maintenance

```bash
# Update system packages
apt update && apt upgrade -y

# Update Docker images
cd /opt/openclaw
docker compose pull
docker compose up -d

# Clean up unused Docker resources
docker system prune -a

# View Docker disk usage
docker system df
```

---

## 🔒 Security Best Practices

### 1. Regular Updates

```bash
# Schedule monthly updates
crontab -e

# Add this line for automatic security updates
0 3 1 * * apt update && apt upgrade -y
```

### 2. OAuth Token Rotation

Rotate your OAuth token every 90 days:

```bash
# Get new token
claude-code auth login

# Update configuration
nano /opt/openclaw/.env

# Restart services
docker compose restart
```

### 3. Backup Schedule

```bash
# Schedule daily backups at 2 AM
crontab -e

# Add this line
0 2 * * * /opt/openclaw/scripts/backup.sh
```

### 4. Monitor Logs

```bash
# Check for errors daily
grep -i error /opt/openclaw/logs/*.log

# Check for failed login attempts
grep -i "failed" /var/log/auth.log
```

### 5. Firewall Rules

```bash
# Verify firewall is active
ufw status

# Only these ports should be open:
# 22 (SSH), 80 (HTTP), 443 (HTTPS), 9001 (MinIO Console)
```

### 6. Change Default Passwords

```bash
# Change root password
passwd

# Rotate database passwords
nano /opt/openclaw/.env
# Update POSTGRES_PASSWORD, REDIS_PASSWORD, MINIO_ROOT_PASSWORD
docker compose down
docker compose up -d
```

---

## 📈 Scaling & Expansion

### Adding More Agents

1. **Edit docker-compose.yml:**

```yaml
agent-3-custom:
  image: ubuntu:22.04
  container_name: agent-3-custom
  restart: unless-stopped
  environment:
    - AGENT_NAME=Custom Agent
    - AGENT_ID=agent-3
    # ... copy from existing agents
  volumes:
    - ./agents/agent-3-custom/workspace:/workspace
    - ./agents/agent-3-custom/skills:/skills
    - ./skills/shared:/skills/shared:ro
  # ... rest of config
```

2. **Create directories:**

```bash
mkdir -p /opt/openclaw/agents/agent-3-custom/{workspace,skills,config,logs}
```

3. **Update Nginx config:**

```nginx
# Add to /opt/openclaw/nginx/conf.d/default.conf
upstream agent-3-custom {
    server agent-3-custom:8000;
}

location /agent-3/ {
    proxy_pass http://agent-3-custom/;
    # ... copy proxy settings from other agents
}
```

4. **Start new agent:**

```bash
cd /opt/openclaw
docker compose up -d
./scripts/setup-agent.sh agent-3-custom
```

### Upgrading Server Resources

If you need more power:

1. Upgrade your Contabo VPS plan
2. Adjust resource limits in `docker-compose.yml`
3. Restart services

---

## 📚 Quick Reference

### File Locations

```
/opt/openclaw/                    # Main installation
├── .env                          # Environment configuration
├── docker-compose.yml            # Service definitions
├── CREDENTIALS.txt               # Generated passwords
├── QUICK_START.md               # Quick reference guide
├── agents/                       # Agent containers
│   ├── agent-1-devops/          # DevOps agent
│   └── agent-2-security/        # Security agent
├── config/                       # Configuration files
│   └── postgres/                # Database init scripts
├── data/                         # Persistent data
│   ├── postgres/                # Database files
│   ├── redis/                   # Redis data
│   └── minio/                   # Object storage
├── logs/                         # Application logs
├── nginx/                        # Web server config
├── scripts/                      # Management scripts
│   ├── health-check.sh          # System health check
│   ├── backup.sh                # Backup utility
│   └── setup-agent.sh           # Agent setup
├── skills/                       # Skills directory
│   └── shared/                  # Shared skills
└── backups/                      # Backup storage
```

### Important URLs

- Main: `http://YOUR_IP/`
- Agent 1: `http://YOUR_IP/agent-1/`
- Agent 2: `http://YOUR_IP/agent-2/`
- Health: `http://YOUR_IP/health`
- MinIO: `http://YOUR_IP:9001`

### Default Credentials

All passwords stored in: `/opt/openclaw/CREDENTIALS.txt`

---

## 🆘 Getting Help

### Logs to Check

```bash
# Deployment logs
cat /var/log/openclaw-install.log

# Application logs
ls -lh /opt/openclaw/logs/

# Container logs
docker compose logs

# System logs
journalctl -u docker
```

### Diagnostic Information

When reporting issues, include:

```bash
# System info
uname -a
df -h
free -h

# Docker info
docker --version
docker compose version
docker compose ps

# Network info
ip addr show
ip route show
```

---

**Last Updated:** February 2026  
**Script Version:** 1.0  
**Target OS:** Ubuntu 22.04 / 24.04 LTS
