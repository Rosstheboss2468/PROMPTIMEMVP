#!/bin/bash
# ============================================================================
# OpenClaw Multi-Agent Deployment Script
# Server: 167.86.78.16 (Contabo)
# ============================================================================

set -e  # Exit on error

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Logging functions
log_info() {
    echo -e "${GREEN}[INFO]${NC} $1"
}

log_warn() {
    echo -e "${YELLOW}[WARN]${NC} $1"
}

log_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

log_section() {
    echo ""
    echo "========================================================================"
    echo "  $1"
    echo "========================================================================"
    echo ""
}

# ============================================================================
# Configuration
# ============================================================================

SERVER_IP="167.86.78.16"
INSTALL_DIR="/opt/openclaw"
DOMAIN=""  # Leave empty if no domain yet

# ============================================================================
# Pre-flight Checks
# ============================================================================

log_section "Pre-flight Checks"

# Check if running as root
if [ "$EUID" -ne 0 ]; then 
    log_error "Please run as root (use: sudo su)"
    exit 1
fi

log_info "✓ Running as root"

# Check internet connectivity
if ping -c 1 8.8.8.8 &> /dev/null; then
    log_info "✓ Internet connectivity OK"
else
    log_error "No internet connection"
    exit 1
fi

# Check system resources
TOTAL_RAM=$(free -g | awk '/^Mem:/{print $2}')
TOTAL_DISK=$(df -BG / | awk 'NR==2 {print $2}' | sed 's/G//')

log_info "System Resources:"
log_info "  RAM: ${TOTAL_RAM}GB"
log_info "  Disk: ${TOTAL_DISK}GB"

if [ "$TOTAL_RAM" -lt 14 ]; then
    log_warn "RAM is less than 14GB. Performance may be affected."
fi

if [ "$TOTAL_DISK" -lt 50 ]; then
    log_warn "Disk space is less than 50GB. You may need more storage."
fi

# ============================================================================
# System Update & Essential Tools
# ============================================================================

log_section "System Update & Essential Tools Installation"

log_info "Updating package lists..."
apt update -qq

log_info "Upgrading existing packages..."
apt upgrade -y -qq

log_info "Installing essential tools..."
apt install -y -qq \
    curl \
    wget \
    git \
    vim \
    nano \
    htop \
    tmux \
    ufw \
    fail2ban \
    unzip \
    jq \
    build-essential \
    libssl-dev \
    libffi-dev \
    software-properties-common

log_info "✓ Essential tools installed"

# ============================================================================
# Docker Installation
# ============================================================================

log_section "Docker Installation"

if command -v docker &> /dev/null; then
    log_info "Docker already installed, skipping..."
else
    log_info "Installing Docker..."
    curl -fsSL https://get.docker.com -o get-docker.sh
    sh get-docker.sh
    rm get-docker.sh
    
    log_info "Enabling Docker service..."
    systemctl enable docker
    systemctl start docker
fi

log_info "Docker version:"
docker --version

log_info "Installing Docker Compose plugin..."
apt install -y docker-compose-plugin

log_info "Docker Compose version:"
docker compose version

log_info "✓ Docker installation complete"

# ============================================================================
# Node.js Installation (for skills and OAuth)
# ============================================================================

log_section "Node.js Installation"

if command -v node &> /dev/null; then
    log_info "Node.js already installed: $(node --version)"
else
    log_info "Installing Node.js 20.x..."
    curl -fsSL https://deb.nodesource.com/setup_20.x | bash -
    apt install -y nodejs
fi

log_info "Node.js version: $(node --version)"
log_info "npm version: $(npm --version)"

log_info "✓ Node.js installation complete"

# ============================================================================
# Python Installation
# ============================================================================

log_section "Python Installation"

log_info "Installing Python 3 and pip..."
apt install -y python3 python3-pip python3-venv

log_info "Python version: $(python3 --version)"
log_info "pip version: $(pip3 --version)"

log_info "✓ Python installation complete"

# ============================================================================
# Firewall Configuration
# ============================================================================

log_section "Firewall Configuration"

log_info "Configuring UFW firewall..."

# Reset firewall to ensure clean state
ufw --force reset

# Default policies
ufw default deny incoming
ufw default allow outgoing

# Allow SSH (CRITICAL - don't lock yourself out!)
ufw allow 22/tcp comment 'SSH'

# Allow HTTP/HTTPS
ufw allow 80/tcp comment 'HTTP'
ufw allow 443/tcp comment 'HTTPS'

# Enable firewall
ufw --force enable

log_info "Firewall status:"
ufw status verbose

log_info "✓ Firewall configured"

# ============================================================================
# Fail2ban Configuration
# ============================================================================

log_section "Fail2ban Configuration"

log_info "Configuring Fail2ban..."

cat > /etc/fail2ban/jail.local << 'EOF'
[DEFAULT]
bantime = 3600
findtime = 600
maxretry = 5

[sshd]
enabled = true
port = 22
logpath = /var/log/auth.log
EOF

systemctl enable fail2ban
systemctl restart fail2ban

log_info "✓ Fail2ban configured"

# ============================================================================
# Create Directory Structure
# ============================================================================

log_section "Creating Directory Structure"

log_info "Creating main directory: $INSTALL_DIR"
mkdir -p "$INSTALL_DIR"
cd "$INSTALL_DIR"

log_info "Creating subdirectories..."
mkdir -p {agents,skills,data,logs,config,nginx,ssl,scripts,backups}

# Agent directories
mkdir -p agents/agent-1-devops/{workspace,skills,config,logs}
mkdir -p agents/agent-2-security/{workspace,skills,config,logs}

# Data directories
mkdir -p data/{postgres,redis,minio}

# Shared skills
mkdir -p skills/shared

log_info "Directory structure:"
tree -L 2 "$INSTALL_DIR" 2>/dev/null || ls -la "$INSTALL_DIR"

log_info "✓ Directory structure created"

# ============================================================================
# Create openclaw User
# ============================================================================

log_section "Creating System User"

if id "openclaw" &>/dev/null; then
    log_info "User 'openclaw' already exists"
else
    log_info "Creating user 'openclaw'..."
    useradd -m -s /bin/bash openclaw
    log_info "✓ User created"
fi

log_info "Setting permissions..."
chown -R openclaw:openclaw "$INSTALL_DIR"
chmod 755 "$INSTALL_DIR"
chmod 700 "$INSTALL_DIR/config"

log_info "✓ Permissions set"

# ============================================================================
# Generate Secure Passwords
# ============================================================================

log_section "Generating Secure Credentials"

log_info "Generating random passwords..."

POSTGRES_PASSWORD=$(openssl rand -base64 32 | tr -d "=+/" | cut -c1-32)
REDIS_PASSWORD=$(openssl rand -base64 32 | tr -d "=+/" | cut -c1-32)
MINIO_PASSWORD=$(openssl rand -base64 32 | tr -d "=+/" | cut -c1-32)

log_info "✓ Passwords generated"

# ============================================================================
# Create Environment File
# ============================================================================

log_section "Creating Environment Configuration"

cat > "$INSTALL_DIR/.env" << EOF
# ============================================================================
# OpenClaw Multi-Agent Environment Configuration
# Generated: $(date)
# ============================================================================

# ============================================================================
# Authentication
# ============================================================================
# IMPORTANT: Get your OAuth token by running:
#   npm install -g @anthropic-ai/claude-code
#   claude-code auth login
#   cat ~/.config/claude-code/auth.json | jq -r '.access_token'
#
# Then paste it here:
CLAUDE_CODE_OAUTH_TOKEN=PASTE_YOUR_OAUTH_TOKEN_HERE

# Or use API key as fallback:
# ANTHROPIC_API_KEY=sk-ant-api03-...

CLAUDE_CODE_MAX_OUTPUT_TOKENS=64000

# ============================================================================
# Database Configuration
# ============================================================================
POSTGRES_DB=openclaw
POSTGRES_USER=openclaw
POSTGRES_PASSWORD=${POSTGRES_PASSWORD}
POSTGRES_HOST=postgres
POSTGRES_PORT=5432

# ============================================================================
# Redis Configuration
# ============================================================================
REDIS_PASSWORD=${REDIS_PASSWORD}
REDIS_HOST=redis
REDIS_PORT=6379

# ============================================================================
# MinIO Configuration
# ============================================================================
MINIO_ROOT_USER=openclaw-admin
MINIO_ROOT_PASSWORD=${MINIO_PASSWORD}
MINIO_ENDPOINT=minio:9000

# ============================================================================
# Agent Configuration
# ============================================================================
AGENT_1_ID=agent-1-devops
AGENT_1_NAME="DevOps Agent"

AGENT_2_ID=agent-2-security
AGENT_2_NAME="Security Agent"

# ============================================================================
# Server Configuration
# ============================================================================
SERVER_IP=${SERVER_IP}
SERVER_DOMAIN=${DOMAIN}

# ============================================================================
# Optional: Webhook URLs for Notifications
# ============================================================================
# SLACK_WEBHOOK_URL=https://hooks.slack.com/services/YOUR/WEBHOOK
# DISCORD_WEBHOOK_URL=https://discord.com/api/webhooks/YOUR/WEBHOOK
EOF

chmod 600 "$INSTALL_DIR/.env"
chown openclaw:openclaw "$INSTALL_DIR/.env"

log_info "✓ Environment file created at $INSTALL_DIR/.env"
log_warn "IMPORTANT: You must edit .env and add your CLAUDE_CODE_OAUTH_TOKEN!"

# Save credentials to a secure file for admin reference
cat > "$INSTALL_DIR/CREDENTIALS.txt" << EOF
OpenClaw Credentials - KEEP SECURE!
Generated: $(date)

PostgreSQL Password: ${POSTGRES_PASSWORD}
Redis Password: ${REDIS_PASSWORD}
MinIO Password: ${MINIO_PASSWORD}

MinIO Access:
  URL: http://${SERVER_IP}:9001
  Username: openclaw-admin
  Password: ${MINIO_PASSWORD}
EOF

chmod 600 "$INSTALL_DIR/CREDENTIALS.txt"
chown root:root "$INSTALL_DIR/CREDENTIALS.txt"

log_info "✓ Credentials saved to $INSTALL_DIR/CREDENTIALS.txt"

# ============================================================================
# Create Docker Compose Configuration
# ============================================================================

log_section "Creating Docker Compose Configuration"

cat > "$INSTALL_DIR/docker-compose.yml" << 'COMPOSE_EOF'
version: '3.8'

services:
  # ==========================================================================
  # Reverse Proxy (Nginx)
  # ==========================================================================
  nginx:
    image: nginx:alpine
    container_name: openclaw-nginx
    restart: unless-stopped
    ports:
      - "80:80"
      - "443:443"
    volumes:
      - ./nginx/nginx.conf:/etc/nginx/nginx.conf:ro
      - ./nginx/conf.d:/etc/nginx/conf.d:ro
      - ./ssl:/etc/nginx/ssl:ro
      - ./logs/nginx:/var/log/nginx
    depends_on:
      - agent-1-devops
      - agent-2-security
    networks:
      - openclaw-network

  # ==========================================================================
  # Agent 1: DevOps
  # ==========================================================================
  agent-1-devops:
    image: ubuntu:22.04
    container_name: agent-1-devops
    restart: unless-stopped
    hostname: agent-1-devops
    environment:
      - AGENT_NAME=${AGENT_1_NAME}
      - AGENT_ID=${AGENT_1_ID}
      - CLAUDE_CODE_OAUTH_TOKEN=${CLAUDE_CODE_OAUTH_TOKEN}
      - CLAUDE_CODE_MAX_OUTPUT_TOKENS=${CLAUDE_CODE_MAX_OUTPUT_TOKENS}
      - POSTGRES_HOST=${POSTGRES_HOST}
      - POSTGRES_PORT=${POSTGRES_PORT}
      - POSTGRES_DB=${POSTGRES_DB}
      - POSTGRES_USER=${POSTGRES_USER}
      - POSTGRES_PASSWORD=${POSTGRES_PASSWORD}
      - REDIS_HOST=${REDIS_HOST}
      - REDIS_PORT=${REDIS_PORT}
      - REDIS_PASSWORD=${REDIS_PASSWORD}
      - MINIO_ENDPOINT=${MINIO_ENDPOINT}
      - MINIO_ROOT_USER=${MINIO_ROOT_USER}
      - MINIO_ROOT_PASSWORD=${MINIO_ROOT_PASSWORD}
    volumes:
      - ./agents/agent-1-devops/workspace:/workspace
      - ./agents/agent-1-devops/skills:/skills
      - ./skills/shared:/skills/shared:ro
      - ./agents/agent-1-devops/config:/config
      - ./logs/agent-1:/logs
    working_dir: /workspace
    command: /bin/bash -c "apt-get update && apt-get install -y curl && tail -f /dev/null"
    networks:
      - openclaw-network
    deploy:
      resources:
        limits:
          cpus: '2.0'
          memory: 4G
        reservations:
          cpus: '1.0'
          memory: 2G

  # ==========================================================================
  # Agent 2: Security
  # ==========================================================================
  agent-2-security:
    image: ubuntu:22.04
    container_name: agent-2-security
    restart: unless-stopped
    hostname: agent-2-security
    environment:
      - AGENT_NAME=${AGENT_2_NAME}
      - AGENT_ID=${AGENT_2_ID}
      - CLAUDE_CODE_OAUTH_TOKEN=${CLAUDE_CODE_OAUTH_TOKEN}
      - CLAUDE_CODE_MAX_OUTPUT_TOKENS=${CLAUDE_CODE_MAX_OUTPUT_TOKENS}
      - POSTGRES_HOST=${POSTGRES_HOST}
      - POSTGRES_PORT=${POSTGRES_PORT}
      - POSTGRES_DB=${POSTGRES_DB}
      - POSTGRES_USER=${POSTGRES_USER}
      - POSTGRES_PASSWORD=${POSTGRES_PASSWORD}
      - REDIS_HOST=${REDIS_HOST}
      - REDIS_PORT=${REDIS_PORT}
      - REDIS_PASSWORD=${REDIS_PASSWORD}
      - MINIO_ENDPOINT=${MINIO_ENDPOINT}
      - MINIO_ROOT_USER=${MINIO_ROOT_USER}
      - MINIO_ROOT_PASSWORD=${MINIO_ROOT_PASSWORD}
    volumes:
      - ./agents/agent-2-security/workspace:/workspace
      - ./agents/agent-2-security/skills:/skills
      - ./skills/shared:/skills/shared:ro
      - ./agents/agent-2-security/config:/config
      - ./logs/agent-2:/logs
    working_dir: /workspace
    command: /bin/bash -c "apt-get update && apt-get install -y curl && tail -f /dev/null"
    networks:
      - openclaw-network
    deploy:
      resources:
        limits:
          cpus: '2.0'
          memory: 4G
        reservations:
          cpus: '1.0'
          memory: 2G

  # ==========================================================================
  # PostgreSQL Database
  # ==========================================================================
  postgres:
    image: postgres:15-alpine
    container_name: openclaw-postgres
    restart: unless-stopped
    environment:
      - POSTGRES_DB=${POSTGRES_DB}
      - POSTGRES_USER=${POSTGRES_USER}
      - POSTGRES_PASSWORD=${POSTGRES_PASSWORD}
    volumes:
      - ./data/postgres:/var/lib/postgresql/data
      - ./config/postgres:/docker-entrypoint-initdb.d:ro
    networks:
      - openclaw-network
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U openclaw"]
      interval: 10s
      timeout: 5s
      retries: 5
    deploy:
      resources:
        limits:
          cpus: '1.0'
          memory: 2G

  # ==========================================================================
  # Redis Cache
  # ==========================================================================
  redis:
    image: redis:7-alpine
    container_name: openclaw-redis
    restart: unless-stopped
    command: redis-server --appendonly yes --requirepass ${REDIS_PASSWORD}
    volumes:
      - ./data/redis:/data
    networks:
      - openclaw-network
    healthcheck:
      test: ["CMD", "redis-cli", "-a", "${REDIS_PASSWORD}", "ping"]
      interval: 10s
      timeout: 5s
      retries: 5
    deploy:
      resources:
        limits:
          cpus: '0.5'
          memory: 1G

  # ==========================================================================
  # MinIO Object Storage
  # ==========================================================================
  minio:
    image: minio/minio:latest
    container_name: openclaw-minio
    restart: unless-stopped
    command: server /data --console-address ":9001"
    environment:
      - MINIO_ROOT_USER=${MINIO_ROOT_USER}
      - MINIO_ROOT_PASSWORD=${MINIO_ROOT_PASSWORD}
    volumes:
      - ./data/minio:/data
    ports:
      - "9001:9001"  # MinIO Console
    networks:
      - openclaw-network
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:9000/minio/health/live"]
      interval: 30s
      timeout: 10s
      retries: 3
    deploy:
      resources:
        limits:
          cpus: '0.5'
          memory: 1G

networks:
  openclaw-network:
    driver: bridge
COMPOSE_EOF

log_info "✓ Docker Compose configuration created"

# ============================================================================
# Create PostgreSQL Initialization Script
# ============================================================================

log_section "Creating Database Schema"

mkdir -p "$INSTALL_DIR/config/postgres"

cat > "$INSTALL_DIR/config/postgres/init.sql" << 'SQL_EOF'
-- OpenClaw Database Schema
-- Auto-generated on deployment

-- Agent sessions
CREATE TABLE IF NOT EXISTS agent_sessions (
    id SERIAL PRIMARY KEY,
    agent_id VARCHAR(50) NOT NULL,
    session_id VARCHAR(100) UNIQUE NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    status VARCHAR(20) DEFAULT 'active',
    metadata JSONB
);

-- Conversation history
CREATE TABLE IF NOT EXISTS conversations (
    id SERIAL PRIMARY KEY,
    session_id VARCHAR(100) NOT NULL,
    agent_id VARCHAR(50) NOT NULL,
    role VARCHAR(20) NOT NULL,
    content TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    tokens_used INTEGER,
    FOREIGN KEY (session_id) REFERENCES agent_sessions(session_id) ON DELETE CASCADE
);

-- Agent tasks/jobs
CREATE TABLE IF NOT EXISTS agent_tasks (
    id SERIAL PRIMARY KEY,
    agent_id VARCHAR(50) NOT NULL,
    task_type VARCHAR(50) NOT NULL,
    task_data JSONB NOT NULL,
    status VARCHAR(20) DEFAULT 'pending',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    started_at TIMESTAMP,
    completed_at TIMESTAMP,
    result JSONB,
    error_message TEXT
);

-- Skill usage tracking
CREATE TABLE IF NOT EXISTS skill_usage (
    id SERIAL PRIMARY KEY,
    agent_id VARCHAR(50) NOT NULL,
    skill_name VARCHAR(100) NOT NULL,
    execution_time_ms INTEGER,
    success BOOLEAN,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    error_message TEXT
);

-- OAuth tokens (encrypted)
CREATE TABLE IF NOT EXISTS oauth_tokens (
    id SERIAL PRIMARY KEY,
    agent_id VARCHAR(50) UNIQUE NOT NULL,
    access_token TEXT NOT NULL,
    refresh_token TEXT,
    expires_at TIMESTAMP,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Indexes for performance
CREATE INDEX idx_sessions_agent_id ON agent_sessions(agent_id);
CREATE INDEX idx_sessions_status ON agent_sessions(status);
CREATE INDEX idx_conversations_session_id ON conversations(session_id);
CREATE INDEX idx_conversations_agent_id ON conversations(agent_id);
CREATE INDEX idx_tasks_agent_id_status ON agent_tasks(agent_id, status);
CREATE INDEX idx_tasks_created_at ON agent_tasks(created_at);
CREATE INDEX idx_skill_usage_agent_skill ON skill_usage(agent_id, skill_name);
CREATE INDEX idx_skill_usage_created_at ON skill_usage(created_at);

-- Grant permissions
GRANT ALL PRIVILEGES ON ALL TABLES IN SCHEMA public TO openclaw;
GRANT ALL PRIVILEGES ON ALL SEQUENCES IN SCHEMA public TO openclaw;

-- Create view for active sessions
CREATE OR REPLACE VIEW active_sessions AS
SELECT 
    s.agent_id,
    s.session_id,
    s.created_at,
    s.updated_at,
    COUNT(c.id) as message_count,
    SUM(c.tokens_used) as total_tokens
FROM agent_sessions s
LEFT JOIN conversations c ON s.session_id = c.session_id
WHERE s.status = 'active'
GROUP BY s.agent_id, s.session_id, s.created_at, s.updated_at;

SQL_EOF

log_info "✓ Database schema created"

# ============================================================================
# Create Nginx Configuration
# ============================================================================

log_section "Creating Nginx Configuration"

mkdir -p "$INSTALL_DIR/nginx/conf.d"

cat > "$INSTALL_DIR/nginx/nginx.conf" << 'NGINX_EOF'
user nginx;
worker_processes auto;
error_log /var/log/nginx/error.log warn;
pid /var/run/nginx.pid;

events {
    worker_connections 2048;
    use epoll;
}

http {
    include /etc/nginx/mime.types;
    default_type application/octet-stream;

    log_format main '$remote_addr - $remote_user [$time_local] "$request" '
                    '$status $body_bytes_sent "$http_referer" '
                    '"$http_user_agent" "$http_x_forwarded_for"';

    access_log /var/log/nginx/access.log main;

    sendfile on;
    tcp_nopush on;
    tcp_nodelay on;
    keepalive_timeout 65;
    types_hash_max_size 2048;
    client_max_body_size 100M;

    # Gzip compression
    gzip on;
    gzip_vary on;
    gzip_proxied any;
    gzip_comp_level 6;
    gzip_types text/plain text/css text/xml text/javascript 
               application/json application/javascript application/xml+rss;

    # Rate limiting zones
    limit_req_zone $binary_remote_addr zone=api_limit:10m rate=10r/s;
    limit_req_zone $binary_remote_addr zone=login_limit:10m rate=5r/m;

    include /etc/nginx/conf.d/*.conf;
}
NGINX_EOF

# Create a basic configuration (will be replaced with SSL later)
cat > "$INSTALL_DIR/nginx/conf.d/default.conf" << EOF
# Default configuration for OpenClaw
# Server IP: ${SERVER_IP}

# Agent 1: DevOps
upstream agent-1-devops {
    server agent-1-devops:8000;
    keepalive 32;
}

# Agent 2: Security
upstream agent-2-security {
    server agent-2-security:8000;
    keepalive 32;
}

# Main server block
server {
    listen 80 default_server;
    server_name ${SERVER_IP} ${DOMAIN};

    # Security headers
    add_header X-Frame-Options "SAMEORIGIN" always;
    add_header X-Content-Type-Options "nosniff" always;
    add_header X-XSS-Protection "1; mode=block" always;
    add_header Referrer-Policy "no-referrer-when-downgrade" always;

    # Root location
    location / {
        return 200 'OpenClaw Multi-Agent System\n\nStatus: Online\nAgents: 2\n\nEndpoints:\n- /agent-1/ (DevOps Agent)\n- /agent-2/ (Security Agent)\n- /health (Health Check)\n';
        add_header Content-Type text/plain;
    }

    # Agent 1 routes
    location /agent-1/ {
        limit_req zone=api_limit burst=20 nodelay;
        
        proxy_pass http://agent-1-devops/;
        proxy_http_version 1.1;
        proxy_set_header Host \$host;
        proxy_set_header X-Real-IP \$remote_addr;
        proxy_set_header X-Forwarded-For \$proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto \$scheme;
        proxy_set_header Connection "";
        
        # WebSocket support
        proxy_set_header Upgrade \$http_upgrade;
        proxy_set_header Connection "upgrade";
        
        # Timeouts
        proxy_connect_timeout 60s;
        proxy_send_timeout 60s;
        proxy_read_timeout 60s;
    }

    # Agent 2 routes
    location /agent-2/ {
        limit_req zone=api_limit burst=20 nodelay;
        
        proxy_pass http://agent-2-security/;
        proxy_http_version 1.1;
        proxy_set_header Host \$host;
        proxy_set_header X-Real-IP \$remote_addr;
        proxy_set_header X-Forwarded-For \$proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto \$scheme;
        proxy_set_header Connection "";
        
        # WebSocket support
        proxy_set_header Upgrade \$http_upgrade;
        proxy_set_header Connection "upgrade";
        
        # Timeouts
        proxy_connect_timeout 60s;
        proxy_send_timeout 60s;
        proxy_read_timeout 60s;
    }

    # Health check endpoint
    location /health {
        access_log off;
        return 200 '{"status":"healthy","timestamp":"'\$(date -u +%Y-%m-%dT%H:%M:%SZ)'"}';
        add_header Content-Type application/json;
    }

    # Metrics endpoint (basic)
    location /metrics {
        access_log off;
        stub_status on;
    }
}
EOF

log_info "✓ Nginx configuration created"

# ============================================================================
# Create Management Scripts
# ============================================================================

log_section "Creating Management Scripts"

# Health check script
cat > "$INSTALL_DIR/scripts/health-check.sh" << 'HEALTH_EOF'
#!/bin/bash

echo "==================================="
echo "  OpenClaw Health Check"
echo "  $(date)"
echo "==================================="
echo ""

echo "Container Status:"
echo "-----------------------------------"
docker compose ps
echo ""

echo "Resource Usage:"
echo "-----------------------------------"
docker stats --no-stream --format "table {{.Name}}\t{{.CPUPerc}}\t{{.MemUsage}}\t{{.NetIO}}"
echo ""

echo "Database Status:"
echo "-----------------------------------"
docker exec openclaw-postgres pg_isready -U openclaw && echo "✓ PostgreSQL: OK" || echo "✗ PostgreSQL: FAILED"
echo ""

echo "Redis Status:"
echo "-----------------------------------"
docker exec openclaw-redis redis-cli -a "$REDIS_PASSWORD" PING 2>/dev/null && echo "✓ Redis: OK" || echo "✗ Redis: FAILED"
echo ""

echo "MinIO Status:"
echo "-----------------------------------"
curl -sf http://localhost:9000/minio/health/live > /dev/null && echo "✓ MinIO: OK" || echo "✗ MinIO: FAILED"
echo ""

echo "Disk Usage:"
echo "-----------------------------------"
df -h /opt/openclaw | tail -1
echo ""

echo "Recent Agent Logs:"
echo "-----------------------------------"
echo "Agent 1 (DevOps):"
docker logs --tail=5 agent-1-devops 2>&1 | tail -5
echo ""
echo "Agent 2 (Security):"
docker logs --tail=5 agent-2-security 2>&1 | tail -5
echo ""
HEALTH_EOF

chmod +x "$INSTALL_DIR/scripts/health-check.sh"

# Backup script
cat > "$INSTALL_DIR/scripts/backup.sh" << 'BACKUP_EOF'
#!/bin/bash

BACKUP_DIR="/opt/openclaw/backups/$(date +%Y-%m-%d_%H-%M-%S)"
mkdir -p "$BACKUP_DIR"

echo "Starting backup to: $BACKUP_DIR"

# Backup database
echo "Backing up PostgreSQL..."
docker exec openclaw-postgres pg_dump -U openclaw openclaw | gzip > "$BACKUP_DIR/postgres.sql.gz"

# Backup agent workspaces
echo "Backing up agent workspaces..."
tar -czf "$BACKUP_DIR/agent-workspaces.tar.gz" /opt/openclaw/agents/*/workspace

# Backup configurations
echo "Backing up configurations..."
tar -czf "$BACKUP_DIR/configs.tar.gz" /opt/openclaw/config /opt/openclaw/.env

# Backup Redis data
echo "Backing up Redis..."
docker exec openclaw-redis redis-cli -a "$REDIS_PASSWORD" SAVE
cp /opt/openclaw/data/redis/appendonly.aof "$BACKUP_DIR/redis-appendonly.aof"

echo "✓ Backup completed: $BACKUP_DIR"
echo "Size: $(du -sh $BACKUP_DIR | cut -f1)"

# Keep only last 7 days of backups
find /opt/openclaw/backups -type d -mtime +7 -exec rm -rf {} + 2>/dev/null
BACKUP_EOF

chmod +x "$INSTALL_DIR/scripts/backup.sh"

# Agent setup script
cat > "$INSTALL_DIR/scripts/setup-agent.sh" << 'AGENT_SETUP_EOF'
#!/bin/bash

set -e

AGENT_ID=$1

if [ -z "$AGENT_ID" ]; then
    echo "Usage: $0 <agent-id>"
    echo "Example: $0 agent-1-devops"
    exit 1
fi

echo "Setting up agent: $AGENT_ID"

# Install essential packages in agent container
docker exec "$AGENT_ID" bash -c "
    export DEBIAN_FRONTEND=noninteractive
    
    echo 'Updating package lists...'
    apt-get update -qq
    
    echo 'Installing essential packages...'
    apt-get install -y -qq \
        curl \
        wget \
        git \
        vim \
        nodejs \
        npm \
        python3 \
        python3-pip \
        build-essential \
        jq \
        unzip
    
    echo 'Installing Claude Code CLI...'
    npm install -g @anthropic-ai/claude-code
    
    echo 'Installing Python packages...'
    pip3 install --break-system-packages \
        requests \
        python-dotenv \
        psycopg2-binary \
        redis \
        boto3 \
        anthropic
    
    echo 'Creating workspace structure...'
    mkdir -p /workspace/{projects,data,temp,outputs}
    
    echo '✓ Agent setup complete!'
"

echo "✓ $AGENT_ID setup complete!"
AGENT_SETUP_EOF

chmod +x "$INSTALL_DIR/scripts/setup-agent.sh"

log_info "✓ Management scripts created"

# ============================================================================
# Create Quick Start Guide
# ============================================================================

log_section "Creating Documentation"

cat > "$INSTALL_DIR/QUICK_START.md" << 'QUICKSTART_EOF'
# OpenClaw Multi-Agent Quick Start

## System Overview

- **Server IP:** 167.86.78.16
- **Agents:** 2 (DevOps, Security)
- **Database:** PostgreSQL
- **Cache:** Redis
- **Storage:** MinIO

## Essential Commands

### Start/Stop Services
```bash
cd /opt/openclaw

# Start all services
docker compose up -d

# Stop all services
docker compose down

# Restart specific service
docker compose restart agent-1-devops

# View status
docker compose ps
```

### View Logs
```bash
# All services
docker compose logs -f

# Specific agent
docker logs -f agent-1-devops

# Last 100 lines
docker logs --tail=100 agent-2-security
```

### Health Check
```bash
# Run health check
./scripts/health-check.sh

# Quick status
docker compose ps
curl http://localhost/health
```

### Agent Management
```bash
# Enter agent container
docker exec -it agent-1-devops bash

# Setup agent (first time)
./scripts/setup-agent.sh agent-1-devops

# Restart agent
docker compose restart agent-1-devops
```

### Backup
```bash
# Manual backup
./scripts/backup.sh

# Backups are stored in /opt/openclaw/backups/
```

## First Time Setup

1. **Edit environment file:**
   ```bash
   nano /opt/openclaw/.env
   # Add your CLAUDE_CODE_OAUTH_TOKEN
   ```

2. **Start services:**
   ```bash
   cd /opt/openclaw
   docker compose up -d
   ```

3. **Setup agents:**
   ```bash
   ./scripts/setup-agent.sh agent-1-devops
   ./scripts/setup-agent.sh agent-2-security
   ```

4. **Verify health:**
   ```bash
   ./scripts/health-check.sh
   ```

## Accessing Services

- **Nginx Status:** http://167.86.78.16/
- **Agent 1 (DevOps):** http://167.86.78.16/agent-1/
- **Agent 2 (Security):** http://167.86.78.16/agent-2/
- **Health Check:** http://167.86.78.16/health
- **MinIO Console:** http://167.86.78.16:9001

## OAuth Token Setup

Get your token:
```bash
npm install -g @anthropic-ai/claude-code
claude-code auth login
cat ~/.config/claude-code/auth.json | jq -r '.access_token'
```

Add to `/opt/openclaw/.env`:
```
CLAUDE_CODE_OAUTH_TOKEN=your-token-here
```

Then restart:
```bash
docker compose restart
```

## Troubleshooting

### Agent not responding
```bash
docker logs agent-1-devops
docker compose restart agent-1-devops
```

### Database issues
```bash
docker logs openclaw-postgres
docker exec openclaw-postgres psql -U openclaw -d openclaw -c "SELECT 1;"
```

### Out of disk space
```bash
# Check disk usage
df -h
docker system prune -a
```

## Security

### Credentials Location
- Main credentials: `/opt/openclaw/CREDENTIALS.txt`
- Environment: `/opt/openclaw/.env`

### Firewall Status
```bash
ufw status
```

### Update System
```bash
apt update && apt upgrade -y
docker compose pull
docker compose up -d
```

## Support

- Documentation: /opt/openclaw/
- Logs: /opt/openclaw/logs/
- Backups: /opt/openclaw/backups/
QUICKSTART_EOF

log_info "✓ Quick start guide created"

# ============================================================================
# Set Final Permissions
# ============================================================================

log_section "Setting Final Permissions"

chown -R openclaw:openclaw "$INSTALL_DIR"
chmod +x "$INSTALL_DIR/scripts/"*.sh

log_info "✓ Permissions set"

# ============================================================================
# Start Services
# ============================================================================

log_section "Starting Docker Services"

cd "$INSTALL_DIR"

log_info "Starting all services..."
docker compose up -d

log_info "Waiting for services to be healthy..."
sleep 10

log_info "Service status:"
docker compose ps

log_info "✓ Services started"

# ============================================================================
# Setup Agents
# ============================================================================

log_section "Setting Up Agents"

log_info "Setting up Agent 1 (DevOps)..."
"$INSTALL_DIR/scripts/setup-agent.sh" agent-1-devops

log_info "Setting up Agent 2 (Security)..."
"$INSTALL_DIR/scripts/setup-agent.sh" agent-2-security

log_info "✓ Agents configured"

# ============================================================================
# Final Health Check
# ============================================================================

log_section "Running Final Health Check"

sleep 5
"$INSTALL_DIR/scripts/health-check.sh"

# ============================================================================
# Summary
# ============================================================================

log_section "Installation Complete!"

cat << EOF

╔═══════════════════════════════════════════════════════════════╗
║                                                               ║
║         OpenClaw Multi-Agent System                           ║
║         Successfully Deployed!                                ║
║                                                               ║
╚═══════════════════════════════════════════════════════════════╝

Server Information:
─────────────────────────────────────────────────────────────────
IP Address:      ${SERVER_IP}
Installation:    ${INSTALL_DIR}
Agents:          2 (DevOps, Security)

Service URLs:
─────────────────────────────────────────────────────────────────
Main:            http://${SERVER_IP}/
Agent 1:         http://${SERVER_IP}/agent-1/
Agent 2:         http://${SERVER_IP}/agent-2/
Health Check:    http://${SERVER_IP}/health
MinIO Console:   http://${SERVER_IP}:9001

Credentials:
─────────────────────────────────────────────────────────────────
Location:        ${INSTALL_DIR}/CREDENTIALS.txt
PostgreSQL:      ${POSTGRES_PASSWORD}
Redis:           ${REDIS_PASSWORD}
MinIO:           ${MINIO_PASSWORD}

Next Steps:
─────────────────────────────────────────────────────────────────
1. ⚠️  IMPORTANT: Add your OAuth token to .env file:
   
   nano ${INSTALL_DIR}/.env
   
   Get token from: claude-code auth login
   
2. Restart services after adding token:
   
   cd ${INSTALL_DIR}
   docker compose restart
   
3. Install skills in agents:
   
   docker exec -it agent-1-devops bash
   npx clawdhub@latest install github
   npx clawdhub@latest install docker
   
4. Read the quick start guide:
   
   cat ${INSTALL_DIR}/QUICK_START.md

Useful Commands:
─────────────────────────────────────────────────────────────────
Health check:    ${INSTALL_DIR}/scripts/health-check.sh
Backup:          ${INSTALL_DIR}/scripts/backup.sh
View logs:       docker compose logs -f
Restart:         docker compose restart

Documentation:
─────────────────────────────────────────────────────────────────
Main guide:      ${INSTALL_DIR}/QUICK_START.md
Credentials:     ${INSTALL_DIR}/CREDENTIALS.txt
Environment:     ${INSTALL_DIR}/.env

EOF

log_info "Installation log: /var/log/openclaw-install.log"
log_info "For support, check logs in: ${INSTALL_DIR}/logs/"

# Save installation log
mkdir -p /var/log
echo "Installation completed at $(date)" > /var/log/openclaw-install.log
