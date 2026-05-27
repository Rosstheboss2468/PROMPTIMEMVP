#!/usr/bin/env python3
import os
import sys

def generate_docker_compose(num_agents, ram_reservation="4G", ram_limit="6G"):
    compose_content = """version: '3.8'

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
"""
    # Add depends_on for all agents
    for i in range(1, num_agents + 1):
        compose_content += f"      - agent-{i:02d}\n"

    compose_content += """    networks:
      - openclaw-network

"""

    # Add agent services
    for i in range(1, num_agents + 1):
        agent_id = f"agent-{i:02d}"
        compose_content += f"""  # Agent {i}
  {agent_id}:
    image: ubuntu:22.04
    container_name: {agent_id}
    restart: unless-stopped
    hostname: {agent_id}
    environment:
      - AGENT_NAME=Agent {i}
      - AGENT_ID={agent_id}
      - CLAUDE_CODE_OAUTH_TOKEN=${{CLAUDE_CODE_OAUTH_TOKEN}}
      - CLAUDE_CODE_MAX_OUTPUT_TOKENS=${{CLAUDE_CODE_MAX_OUTPUT_TOKENS}}
      - POSTGRES_HOST=${{POSTGRES_HOST}}
      - POSTGRES_PORT=${{POSTGRES_PORT}}
      - POSTGRES_DB=${{POSTGRES_DB}}
      - POSTGRES_USER=${{POSTGRES_USER}}
      - POSTGRES_PASSWORD=${{POSTGRES_PASSWORD}}
      - REDIS_HOST=${{REDIS_HOST}}
      - REDIS_PORT=${{REDIS_PORT}}
      - REDIS_PASSWORD=${{REDIS_PASSWORD}}
      - MINIO_ENDPOINT=${{MINIO_ENDPOINT}}
      - MINIO_ROOT_USER=${{MINIO_ROOT_USER}}
      - MINIO_ROOT_PASSWORD=${{MINIO_ROOT_PASSWORD}}
    volumes:
      - ./agents/{agent_id}/workspace:/workspace
      - ./agents/{agent_id}/skills:/skills
      - ./skills/shared:/skills/shared:ro
      - ./agents/{agent_id}/config:/config
      - ./logs/agent-{i:02d}:/logs
    working_dir: /workspace
    command: /bin/bash -c "apt-get update && apt-get install -y curl && tail -f /dev/null"
    networks:
      - openclaw-network
    deploy:
      resources:
        limits:
          memory: {ram_limit}
        reservations:
          memory: {ram_reservation}

"""

    # Add databases and other infra
    compose_content += """  # Infrastructure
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

  redis:
    image: redis:7-alpine
    container_name: openclaw-redis
    restart: unless-stopped
    command: redis-server --appendonly yes --requirepass ${REDIS_PASSWORD}
    volumes:
      - ./data/redis:/data
    networks:
      - openclaw-network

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
      - "9001:9001"
    networks:
      - openclaw-network

networks:
  openclaw-network:
    driver: bridge
"""
    return compose_content

def generate_nginx_conf(num_agents, server_ip="${SERVER_IP}"):
    conf = f"""# Multi-Agent Nginx Configuration for {num_agents} Agents

"""
    # Upstream blocks
    for i in range(1, num_agents + 1):
        agent_id = f"agent-{i:02d}"
        conf += f"upstream {agent_id} {{\n    server {agent_id}:8000;\n    keepalive 32;\n}}\n\n"

    conf += f"""server {{
    listen 80 default_server;
    server_name {server_ip};

    location / {{
        return 200 'OpenClaw Farm Online\\nAgents active: {num_agents}\\n';
        add_header Content-Type text/plain;
    }}

"""
    # Location blocks
    for i in range(1, num_agents + 1):
        agent_id = f"agent-{i:02d}"
        conf += f"""    location /agent-{i:02d}/ {{
        proxy_pass http://{agent_id}/;
        proxy_http_version 1.1;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "upgrade";
    }}

"""
    conf += "}\n"
    return conf

def main():
    num_agents = 16
    if len(sys.argv) > 1:
        num_agents = int(sys.argv[1])

    print(f"Generating configuration for {num_agents} agents...")

    # Create directories if they don't exist
    os.makedirs("nginx/conf.d", exist_ok=True)
    os.makedirs("skills/shared", exist_ok=True)
    os.makedirs("data/postgres", exist_ok=True)
    os.makedirs("data/redis", exist_ok=True)
    os.makedirs("data/minio", exist_ok=True)

    # Write Docker Compose
    with open("docker-compose.yml", "w") as f:
        f.write(generate_docker_compose(num_agents))
    
    # Write Nginx Config
    with open("nginx/conf.d/default.conf", "w") as f:
        f.write(generate_nginx_conf(num_agents))

    # Create agent directories
    for i in range(1, num_agents + 1):
        agent_dir = f"agents/agent-{i:02d}"
        os.makedirs(f"{agent_dir}/workspace", exist_ok=True)
        os.makedirs(f"{agent_dir}/skills", exist_ok=True)
        os.makedirs(f"{agent_dir}/config", exist_ok=True)
        os.makedirs(f"{agent_dir}/logs", exist_ok=True)

    print(f"Success! Generated configs and directory structures for {num_agents} agents.")

if __name__ == "__main__":
    main()
