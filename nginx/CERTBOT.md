# TLS with Certbot (nginx plugin)

Assumes Ubuntu, nginx already serving `nginx/api.example.com.conf` on port 80.

```bash
sudo apt-get update
sudo apt-get install -y certbot python3-certbot-nginx

# webroot keeps nginx running during issuance
sudo mkdir -p /var/www/certbot
sudo certbot --nginx -d api.example.com --redirect \
  --email ops@example.com --agree-tos --no-eff-email

# renew dry-run
sudo certbot renew --dry-run
```

systemd timer ships with the package (`certbot.timer`). Confirm:

```bash
systemctl list-timers | grep certbot
```

If renew fails because nginx config drifted, fix `nginx -t` first — certbot aborts when the config is invalid.

For a brand-new box where 443 certs do not exist yet: comment out the SSL `server {}` block, obtain the cert, then uncomment and `systemctl reload nginx`.
