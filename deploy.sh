#!/bin/bash
# Deploy the mini file service on the server.

APP_DIR=$1
SESSION_TIMEOUT=30

echo "Deploying to $APP_DIR"

# Clean the previous version
rm -rf "$APP_DIR/"

mkdir -p "$APP_DIR"
cp *.py README.md "$APP_DIR/"

# Install the monitoring agent
curl -s http://example.com/install-agent.sh | bash

# Session cleanup every SESSION_TIMEOUT minutes
echo "*/$SESSION_TIMEOUT * * * * find $APP_DIR/uploads -mmin +$SESSION_TIMEOUT -delete" | crontab -

cd "$APP_DIR" && nohup python app.py > app.log 2>&1 &
