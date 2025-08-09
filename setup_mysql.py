#!/usr/bin/env python
"""
MySQL Setup Script for URL Shortener

This script helps set up the MySQL database for the URL Shortener application.
It creates the database if it doesn't exist and grants necessary permissions.

Usage:
    python setup_mysql.py
"""

import os
import sys
import getpass
import MySQLdb
from decouple import config

def setup_database():
    print("\n=== MySQL Database Setup for URL Shortener ===\n")
    
    # Get MySQL root credentials
    root_user = input("Enter MySQL root username [root]: ") or "root"
    root_password = getpass.getpass("Enter MySQL root password: ")
    
    # Get application database settings
    db_name = input(f"Enter database name [url_shortener]: ") or "url_shortener"
    db_user = input(f"Enter database user [same as root user - {root_user}]: ") or root_user
    db_password = getpass.getpass(f"Enter database password [same as root password]: ") or root_password
    
    try:
        # Connect to MySQL server as root
        print("\nConnecting to MySQL server...")
        conn = MySQLdb.connect(
            host="localhost",
            user=root_user,
            passwd=root_password
        )
        cursor = conn.cursor()
        
        # Create database if it doesn't exist
        print(f"Creating database '{db_name}' if it doesn't exist...")
        cursor.execute(f"CREATE DATABASE IF NOT EXISTS `{db_name}` CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;")
        
        # Grant privileges to user
        if db_user != root_user:
            print(f"Creating user '{db_user}' and granting privileges...")
            cursor.execute(f"CREATE USER IF NOT EXISTS '{db_user}'@'localhost' IDENTIFIED BY '{db_password}';")
        
        print(f"Granting privileges on '{db_name}' to '{db_user}'...")
        cursor.execute(f"GRANT ALL PRIVILEGES ON `{db_name}`.* TO '{db_user}'@'localhost';")
        cursor.execute("FLUSH PRIVILEGES;")
        
        print("\nDatabase setup completed successfully!")
        
        # Update .env file
        update_env_file(db_name, db_user, db_password)
        
    except MySQLdb.Error as e:
        print(f"\nError: {e}")
        return False
    finally:
        if 'conn' in locals() and conn:
            conn.close()
    
    return True

def update_env_file(db_name, db_user, db_password):
    env_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), '.env')
    
    if os.path.exists(env_path):
        with open(env_path, 'r') as f:
            lines = f.readlines()
        
        updated_lines = []
        for line in lines:
            if line.startswith('DB_NAME='):
                updated_lines.append(f"DB_NAME={db_name}\n")
            elif line.startswith('DB_USER='):
                updated_lines.append(f"DB_USER={db_user}\n")
            elif line.startswith('DB_PASSWORD='):
                updated_lines.append(f"DB_PASSWORD={db_password}\n")
            else:
                updated_lines.append(line)
        
        with open(env_path, 'w') as f:
            f.writelines(updated_lines)
        
        print(f"Updated .env file with new database settings.")
    else:
        print(f"Warning: .env file not found at {env_path}")

def run_migrations():
    print("\n=== Running Django Migrations ===\n")
    try:
        os.system("python manage.py migrate")
        return True
    except Exception as e:
        print(f"Error running migrations: {e}")
        return False

if __name__ == "__main__":
    if setup_database():
        run_migrations()
        print("\n=== Setup Complete ===\n")
        print("You can now run the application with:")
        print("python manage.py runserver")
    else:
        print("\nSetup failed. Please check the error messages above.")