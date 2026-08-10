# Setup — VPS deploy lab (junior)

Scripts para desplegar una app Node en VPS con Nginx, systemd y SSL (Certbot).

## Requisitos
- VPS Ubuntu/Debian (o VM local)
- Acceso SSH root/sudo
- Dominio apuntando al VPS (para SSL)

## Pasos rápidos

```bash
# 1) Copia unit systemd
sudo cp deploy/catalog-api.service /etc/systemd/system/
sudo cp deploy/catalog-api.env.example /etc/catalog-api.env
# edita /etc/catalog-api.env

# 2) Nginx reverse proxy
sudo cp nginx/*.conf /etc/nginx/sites-available/
sudo ln -s /etc/nginx/sites-available/<site>.conf /etc/nginx/sites-enabled/
sudo nginx -t && sudo systemctl reload nginx

# 3) Deploy desde GitHub
chmod +x deploy/deploy.sh
./deploy/deploy.sh

# 4) SSL (en el VPS)
sudo certbot --nginx -d tu-dominio.com
```

## Cómo probar
- `systemctl status catalog-api` → active
- `curl -I https://tu-dominio.com` → 200
- Revisa logs: `journalctl -u catalog-api -f`

Más notas en `deploy/README.md` y carpeta `nginx/`.
