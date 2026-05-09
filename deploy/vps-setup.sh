#!/usr/bin/env bash
# One-shot VPS setup for chalk.caputventi.com.
# Run this ONCE, on the VPS, as a user with sudo (alwyzon).
#
#   ssh alwyzon@31.14.17.139 'bash -s' < deploy/vps-setup.sh
#
# Or paste into an interactive ssh session.

set -e

PUBKEY='ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIC3M+hDBm9CNAMu/xT6lurIEpTLyMq1YWbxSROqO5yFA dat038'

echo "[1/4] Authorize local SSH key for the 'backend' deploy user…"
sudo -u backend mkdir -p /home/backend/.ssh
sudo -u backend chmod 700 /home/backend/.ssh
sudo -u backend touch /home/backend/.ssh/authorized_keys
sudo -u backend chmod 600 /home/backend/.ssh/authorized_keys
if ! sudo grep -qF "$PUBKEY" /home/backend/.ssh/authorized_keys; then
  echo "$PUBKEY" | sudo -u backend tee -a /home/backend/.ssh/authorized_keys >/dev/null
  echo "  added pubkey"
else
  echo "  pubkey already present"
fi

echo "[2/4] Create web root /var/www/chalk owned by backend…"
sudo mkdir -p /var/www/chalk
sudo chown backend:backend /var/www/chalk
sudo chmod 755 /var/www/chalk

echo "[3/4] Install nginx vhost for chalk.caputventi.com…"
sudo tee /etc/nginx/sites-available/chalk.caputventi.com > /dev/null <<'NGINX'
server {
    listen 80;
    listen [::]:80;
    server_name chalk.caputventi.com;

    root /var/www/chalk;
    index panel.html index.html;

    location = / {
        try_files /panel.html =404;
    }

    location / {
        try_files $uri $uri/ =404;
    }

    location ~* \.(css|js|svg|png|jpg|jpeg|woff2)$ {
        expires 30d;
        add_header Cache-Control "public, immutable";
    }
    location ~* \.html$ {
        expires 5m;
        add_header Cache-Control "public, must-revalidate";
    }

    access_log /var/log/nginx/chalk.access.log;
    error_log  /var/log/nginx/chalk.error.log;
}
NGINX
sudo ln -sf /etc/nginx/sites-available/chalk.caputventi.com /etc/nginx/sites-enabled/chalk.caputventi.com

echo "[4/4] Test + reload nginx…"
sudo nginx -t
sudo systemctl reload nginx

echo
echo "VPS setup complete."
echo "  Web root: /var/www/chalk (empty until first deploy)"
echo "  Vhost:    /etc/nginx/sites-available/chalk.caputventi.com"
echo "  SSH:     'backend' user is now key-authed for the chalk deploy."
