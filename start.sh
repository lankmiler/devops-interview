#!/bin/bash
echo "Starting application..."

gunicorn --config gunicorn.conf.py app:app
