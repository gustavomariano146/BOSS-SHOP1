import os
import sys
import subprocess

def main():
    # Get port from command line arguments or environment
    port = os.environ.get('PORT', '8000')
    if len(sys.argv) > 1 and sys.argv[1].startswith('--port'):
        if '=' in sys.argv[1]:
            port = sys.argv[1].split('=')[1]
        elif len(sys.argv) > 2:
            port = sys.argv[2]
    
    # Change to the backend directory
    backend_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(backend_dir)
    
    # Set the Django settings module
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'boss_shopp.settings')
    
    # Check if virtual environment is activated
    if not os.environ.get('VIRTUAL_ENV'):
        print("Warning: Virtual environment not detected. Please activate your virtual environment.")
    
    # Install requirements if not already installed
    try:
        import django
        import rest_framework
        import corsheaders
    except ImportError:
        print("Installing required packages...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
    
    # Run Django migrations
    print("Running migrations...")
    try:
        subprocess.check_call([sys.executable, "manage.py", "makemigrations"])
        subprocess.check_call([sys.executable, "manage.py", "migrate"])
    except Exception as e:
        print(f"Migration error (continuing): {e}")
    
    # Collect static files
    print("Collecting static files...")
    try:
        subprocess.check_call([sys.executable, "manage.py", "collectstatic", "--noinput"])
    except Exception as e:
        print(f"Static files error (continuing): {e}")
    
    # Create superuser from environment variables or default
    print("Ensuring superuser via environment variables...")
    admin_user = os.environ.get('DJANGO_SUPERUSER_USERNAME', 'admin')
    admin_email = os.environ.get('DJANGO_SUPERUSER_EMAIL', 'admin@example.com')
    admin_password = os.environ.get('DJANGO_SUPERUSER_PASSWORD', 'admin123')
    
    if admin_user and admin_email and admin_password:
        try:
            # Set up Django
            import django
            from django.conf import settings
            django.setup()
            
            # We need to import this after django.setup()
            from django.contrib.auth import get_user_model
            User = get_user_model()
            
            # Check if superuser exists
            if not User.objects.filter(username=admin_user).exists():
                User.objects.create_superuser(
                    username=admin_user,
                    email=admin_email,
                    password=admin_password
                )
                print(f"Superuser '{admin_user}' created")
            else:
                print(f"Superuser '{admin_user}' already exists")
        except Exception as e:
            print(f"Could not create superuser: {e}")
    else:
        print("Superuser env vars not provided; skipping auto-creation")
    
    # Populate initial data
    print("Populating initial data...")
    try:
        subprocess.check_call([sys.executable, "populate_data.py"])
    except Exception as e:
        print(f"Could not populate data: {e}")
    
    # Run the server
    print("Starting Django development server...")
    print(f"Access the admin panel at: http://0.0.0.0:{port}/admin/")
    print(f"Access the API at: http://0.0.0.0:{port}/api/")
    subprocess.check_call([sys.executable, "manage.py", "runserver", f"0.0.0.0:{port}"])

if __name__ == '__main__':
    main()