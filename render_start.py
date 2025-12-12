#!/usr/bin/env python3
"""
Simplified startup script for Render deployment
"""
import os
import sys
import subprocess

def main():
    # Get port from environment (Render sets this automatically)
    port = os.environ.get('PORT', '10000')
    
    print(f"Starting Boss Shopp on port {port}")
    
    # Change to backend directory
    backend_dir = os.path.join(os.path.dirname(__file__), 'src', 'backend')
    
    if not os.path.exists(backend_dir):
        print(f"Backend directory not found: {backend_dir}")
        sys.exit(1)
    
    os.chdir(backend_dir)
    
    # Set Django settings for production
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'boss_shopp.production_settings')
    
    # Run migrations (ignore errors for now)
    print("Running migrations...")
    try:
        subprocess.run([sys.executable, "manage.py", "migrate", "--noinput"], check=False)
    except Exception as e:
        print(f"Migration warning: {e}")
    
    # Collect static files (ignore errors for now)
    print("Collecting static files...")
    try:
        subprocess.run([sys.executable, "manage.py", "collectstatic", "--noinput"], check=False)
    except Exception as e:
        print(f"Static collection warning: {e}")
    
    # Populate data (ignore errors for now)
    print("Populating initial data...")
    try:
        subprocess.run([sys.executable, "populate_data.py"], check=False)
    except Exception as e:
        print(f"Data population warning: {e}")
    
    # Start server with gunicorn for production
    print(f"Starting server with gunicorn on 0.0.0.0:{port}")
    try:
        subprocess.run([
            "gunicorn", 
            "--bind", f"0.0.0.0:{port}",
            "--workers", "2",
            "boss_shopp.wsgi:application"
        ], check=True)
    except Exception as e:
        print(f"Gunicorn failed, trying Django runserver: {e}")
        subprocess.run([sys.executable, "manage.py", "runserver", f"0.0.0.0:{port}"], check=True)

if __name__ == "__main__":
    main()