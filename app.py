#!/usr/bin/env python3
"""
Simple web application with intentional issues
"""
import os
import sys
import json
from flask import Flask, jsonify
import logging
from utils import get_version

app = Flask(__name__)

PORT = int(os.getenv('PORT', 8080))
HOST = os.getenv('HOST', '0.0.0.0')

CONFIG_FILE = os.getenv('CONFIG_FILE', '/app/config.json')
try:
    with open(CONFIG_FILE, 'r') as f:
        config = json.load(f)
        app.config.update(config)
except FileNotFoundError:
    pass
except json.JSONDecodeError:
    pass

REQUIRED_ENV = os.getenv('REQUIRED_ENV')
if not REQUIRED_ENV:
    raise ValueError("REQUIRED_ENV environment variable is required")

LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')
LOG_FILE = os.getenv('LOG_FILE', '/app/logs/app.log')

CACHE_DIR = os.getenv('CACHE_DIR', '/tmp/app-cache')
if not os.path.exists(CACHE_DIR):
    raise FileNotFoundError(f"Cache directory does not exist: {CACHE_DIR}")

os.makedirs(os.path.dirname(LOG_FILE), exist_ok=True)

logging.basicConfig(
    level=getattr(logging, LOG_LEVEL.upper()),
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(LOG_FILE),
        logging.StreamHandler()
    ]
)

import signal

def signal_handler(sig, frame):
    """Handle shutdown signals"""
    sys.exit(0)

signal.signal(signal.SIGTERM, signal_handler)
signal.signal(signal.SIGINT, signal_handler)

@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'service': 'devops-interview-app',
        'version': get_version()
    }), 200

@app.route('/', methods=['GET'])
def root():
    """Root endpoint"""
    return jsonify({
        'message': 'DevOps Interview Application',
        'endpoints': ['/health']
    }), 200

if __name__ == '__main__':
    app.run(host=HOST, port=PORT, debug=False)
