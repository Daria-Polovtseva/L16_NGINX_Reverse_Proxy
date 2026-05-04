# Лабораторная работа 16 — Nginx Reverse Proxy

## Цель работы

Изучить настройку Nginx, virtual hosts, HTTPS, Flask-приложения, Gunicorn, systemd и reverse proxy.

## Структура проекта

- `nginx/site1.local` — конфигурация статического сайта.
- `nginx/flask.local` — конфигурация reverse proxy для Flask.
- `systemd/flask-local.service` — systemd-служба для запуска Flask через Gunicorn.
- `flask-app/app.py` — Flask-приложение.
- `flask-app/requirements.txt` — зависимости Python.
- `screenshots/` — скриншоты выполнения лабораторной.

## Выполненные этапы

1. Настроен статический сайт `site1.local` через Nginx.
2. Настроена страница `about.html`.
3. Проверена ошибка `404 Not Found` для отсутствующего файла.
4. Создано Flask-приложение.
5. Flask запущен через Gunicorn и systemd.
6. Настроен Nginx reverse proxy для `flask.local`.
7. Настроен HTTPS для `site1.local` с self-signed сертификатом.
8. Проверен редирект HTTP → HTTPS.

## Проверочные команды

```bash
sudo systemctl status nginx --no-pager
sudo systemctl status flask-local --no-pager

VM_IP=$(hostname -I | awk '{print $1}')

curl -I http://site1.local --resolve site1.local:80:$VM_IP
curl -k -I https://site1.local --resolve site1.local:443:$VM_IP
curl http://flask.local/api/status --resolve flask.local:80:$VM_IP
