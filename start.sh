#!/bin/bash
echo ""
echo "  Faizan News - AI-Powered News Dashboard"
echo "  ========================================"
echo ""
echo "  Installing packages..."
pip3 install flask feedparser requests python-dateutil -q 2>/dev/null || \
pip3 install flask feedparser requests python-dateutil -q --break-system-packages

echo "  Starting server... browser will open automatically."
echo "  Press Ctrl+C to stop."
echo ""
python3 app.py
