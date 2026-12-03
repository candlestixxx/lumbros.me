# lumbros.me

Production WordPress deployment for [lumbros.me](https://lumbros.me).

---

## Detroit Digital Artist Convention & Conference (DDACC) — The Love Collective

[![Detroit Digital Artist Convention & Conference (DDACC) — The Love Collective](DDACC/assets/ddacc-logo.jpg)](https://lumbros.me/DDACC/)

> **[Enter the DDACC Hub → https://lumbros.me/DDACC/](https://lumbros.me/DDACC/)**

Founded by Detroit and Macomb County creators **Lumbros "Lum" Kourlos**, **Robert Matthew Pelloni ("Bob")**, and **Haralambous "Harry" Kourlos**, DDACC is a grassroots creative-technology initiative and community skill hub designed to close the digital divide across Southeast Michigan.

It bridges two core pillars:

- **The Conference (Community & Education):** Free, hands-on workshops hosted at public libraries, recreation centers (like Chandler Park Fieldhouse), and community spaces—teaching youth, aspiring creators, and seniors practical AI literacy, digital illustration, and indie game development.
- **The Convention (Culture & Showcase):** Interactive art alleys, live digital painting battles, projection mapping, and underground electronic/AV music showcases that unite Detroit’s visual art, coding, and electronic music communities.

### DDACC Sub-Pages & Community Packets
- **DDACC Front Page:** [https://lumbros.me/DDACC/](https://lumbros.me/DDACC/) (`DDACC/index.html`)
- **01. Macomb Community College Libraries Proposal (16 Pages):** [https://lumbros.me/DDACC/mcc-library-proposal/](https://lumbros.me/DDACC/mcc-library-proposal/) (`DDACC/mcc-library-proposal/index.html`)
- **02. Chandler Park Fieldhouse Partnership Packet (3 Pages):** [https://lumbros.me/DDACC/chandler-park-fieldhouse/](https://lumbros.me/DDACC/chandler-park-fieldhouse/) (`DDACC/chandler-park-fieldhouse/index.html`)

---

## Status

**Active Production WordPress Site.** Mirrored directly from the Hetzner production server (`5.161.250.43`).

## Stack & Architecture

- **CMS**: WordPress 7.1.4
- **Host**: Hetzner Cloud (`5.161.250.43`, Ubuntu 24.04 LTS)
- **Web Server**: Nginx with HTTP/2 and Let's Encrypt TLS
- **PHP**: PHP 8.4-FPM (`unix:/run/php/php8.4-fpm.sock`)
- **Database**: MySQL / MariaDB (`lumbros_wp`)
- **Active Theme**: `twentytwentyfive`
- **Deployment**: Git-synchronized deployment in `/var/www/lumbros.me`

## Project Structure

- `wp-admin/`, `wp-includes/`, `wp-content/`: WordPress core, themes, plugins, and uploads
- `wp-config.php`: WordPress configuration and database connectivity
- `deploy/`:
  - `database.sql`: Production database dump
  - `nginx_lumbros.me.conf`: Production Nginx virtual host configuration
  - `deploy.sh`: Automated pull, permission normalization, and Nginx reload script
  - `DEPLOY.md`: Hetzner deployment documentation and SSH runbook

## Deployment

Refer to [`deploy/DEPLOY.md`](deploy/DEPLOY.md) for full server access runbooks and maintenance instructions.

To deploy or update on Hetzner:
```bash
ssh hetzner "bash /var/www/lumbros.me/deploy/deploy.sh"
```

## Links

- Live Site: [https://lumbros.me](https://lumbros.me)
- Repository: [https://github.com/candlestixxx/lumbros.me](https://github.com/candlestixxx/lumbros.me)
