#!/bin/bash
echo "Building Django project..."
pip install -r requirements.txt
python manage.py collectstatic --noinput
echo "Build complete!"
