# VPS deploy notes

```bash
sudo bash deploy/deploy.sh
sudo systemctl status catalog-api
journalctl -u catalog-api -f
```

Put secrets in `/etc/catalog-api.env` (never commit real ones).
Nginx site lives under `nginx/`.
