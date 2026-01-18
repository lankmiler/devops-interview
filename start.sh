#!/bin/bash
set -e
echo "Starting application..."

gunicorn --config gunicorn.conf.py app:app
