#!/usr/bin/env bash
# Render build step (render.yaml -> buildCommand). Stops at the first failing command.
# migrate runs here because Render's pre-deploy command is only for paid instances
# (render.com/docs/deploys). Keep migrations backward-compatible: the old version
# keeps serving traffic until the new one is live.
set -o errexit

pip install -r requirements.txt
python manage.py collectstatic --no-input
python manage.py migrate --no-input
python manage.py createcachetable   # rate-limit counters (settings.CACHES); does nothing if it exists
python manage.py seed_demo   # demo mall, only into an empty database
python manage.py prune_events   # analytics older than 90 days (F15, docs/decisions.md)
python manage.py prune_chats    # chat languages chosen over 12 months ago (F17)
python manage.py ensure_admin   # first admin from DJANGO_SUPERUSER_* (no Shell on the free plan); skips if unset or existing
