#!/usr/bin/env python
"""
CalmTalk Setup Script
This script automates the setup process for the CalmTalk project.
"""

import os
import sys
import subprocess
import platform

def run_command(command, description):
    """Run a command and handle errors"""
    print(f"🔄 {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} completed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} failed: {e}")
        print(f"Error output: {e.stderr}")
        return False

def check_python_version():
    """Check if Python version is compatible"""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print("❌ Python 3.8 or higher is required")
        print(f"Current version: {version.major}.{version.minor}.{version.micro}")
        return False
    print(f"✅ Python {version.major}.{version.minor}.{version.micro} is compatible")
    return True

def create_virtual_environment():
    """Create virtual environment"""
    if os.path.exists("venv"):
        print("ℹ️  Virtual environment already exists")
        return True
    
    return run_command("python -m venv venv", "Creating virtual environment")

def activate_virtual_environment():
    """Activate virtual environment based on OS"""
    if platform.system() == "Windows":
        activate_script = "venv\\Scripts\\activate"
    else:
        activate_script = "venv/bin/activate"
    
    if not os.path.exists(activate_script):
        print("❌ Virtual environment activation script not found")
        return False
    
    print(f"✅ Virtual environment ready: {activate_script}")
    return True

def install_dependencies():
    """Install Python dependencies"""
    if platform.system() == "Windows":
        pip_cmd = "venv\\Scripts\\pip"
    else:
        pip_cmd = "venv/bin/pip"
    
    return run_command(f"{pip_cmd} install -r requirements.txt", "Installing dependencies")

def run_django_commands():
    """Run Django setup commands"""
    if platform.system() == "Windows":
        python_cmd = "venv\\Scripts\\python"
    else:
        python_cmd = "venv/bin/python"
    
    commands = [
        (f"{python_cmd} manage.py makemigrations", "Creating database migrations"),
        (f"{python_cmd} manage.py migrate", "Running database migrations"),
        (f"{python_cmd} setup_initial_data.py", "Setting up initial data"),
    ]
    
    for command, description in commands:
        if not run_command(command, description):
            return False
    
    return True

def create_superuser():
    """Offer to create a superuser"""
    print("\n👤 Would you like to create a superuser account? (y/n): ", end="")
    response = input().lower().strip()
    
    if response in ['y', 'yes']:
        if platform.system() == "Windows":
            python_cmd = "venv\\Scripts\\python"
        else:
            python_cmd = "venv/bin/python"
        
        run_command(f"{python_cmd} manage.py createsuperuser", "Creating superuser")

def print_next_steps():
    """Print next steps for the user"""
    print("\n🎉 Setup completed successfully!")
    print("\n📝 Next steps:")
    print("1. Activate the virtual environment:")
    if platform.system() == "Windows":
        print("   venv\\Scripts\\activate")
    else:
        print("   source venv/bin/activate")
    
    print("2. Run the development server:")
    if platform.system() == "Windows":
        print("   venv\\Scripts\\python manage.py runserver")
    else:
        print("   venv/bin/python manage.py runserver")
    
    print("3. Open your browser and visit: http://127.0.0.1:8000/")
    print("4. For admin panel: http://127.0.0.1:8000/admin/")
    
    print("\n🔧 Development commands:")
    print("- Create new migrations: python manage.py makemigrations")
    print("- Apply migrations: python manage.py migrate")
    print("- Create superuser: python manage.py createsuperuser")
    print("- Run tests: python manage.py test")
    
    print("\n📚 Documentation:")
    print("- README.md: Project overview and features")
    print("- DEPLOYMENT.md: Production deployment guide")
    print("- PROJECT_SUMMARY.md: Detailed project analysis")

def main():
    """Main setup function"""
    print("🚀 Welcome to CalmTalk Setup!")
    print("=" * 50)
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Create virtual environment
    if not create_virtual_environment():
        sys.exit(1)
    
    # Activate virtual environment
    if not activate_virtual_environment():
        sys.exit(1)
    
    # Install dependencies
    if not install_dependencies():
        sys.exit(1)
    
    # Run Django commands
    if not run_django_commands():
        sys.exit(1)
    
    # Offer to create superuser
    create_superuser()
    
    # Print next steps
    print_next_steps()

if __name__ == "__main__":
    main()
