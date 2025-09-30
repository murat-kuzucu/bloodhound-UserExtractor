#!/usr/bin/env python3
"""
BloodHound User Extractor
Simple script to extract user information from BloodHound JSON files to text files.
"""

import json
import os
from datetime import datetime


def load_json_file(file_path):
    """Load and parse JSON file."""
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            return json.load(file)
    except FileNotFoundError:
        print(f"Error: File {file_path} not found.")
        return None
    except json.JSONDecodeError as e:
        print(f"Error: Invalid JSON in {file_path}: {e}")
        return None


def extract_users(json_data):
    """Extract user information from BloodHound JSON data."""
    users = []
    
    if not json_data or 'data' not in json_data:
        print("Error: Invalid JSON structure or no data found.")
        return users
    
    for user_obj in json_data['data']:
        if 'Properties' in user_obj:
            props = user_obj['Properties']
            user_info = {
                'name': props.get('name', 'N/A'),
                'samaccountname': props.get('samaccountname', 'N/A'),
                'domain': props.get('domain', 'N/A'),
                'enabled': props.get('enabled', 'N/A'),
                'object_identifier': user_obj.get('ObjectIdentifier', 'N/A'),
                'distinguished_name': props.get('distinguishedname', 'N/A'),
                'description': props.get('description', 'N/A'),
                'email': props.get('email', 'N/A'),
                'admin_count': props.get('admincount', False),
                'pwd_never_expires': props.get('pwdneverexpires', 'N/A'),
                'last_logon': props.get('lastlogon', 'N/A'),
                'last_logon_timestamp': props.get('lastlogontimestamp', 'N/A'),
                'pwd_last_set': props.get('pwdlastset', 'N/A')
            }
            users.append(user_info)
    
    return users


def write_users_to_txt(users, output_file):
    """Write users information to a text file."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    with open(output_file, 'w', encoding='utf-8') as file:
        file.write(f"BloodHound Users - Detailed Report\n")
        file.write(f"Generated: {timestamp}\n")
        file.write(f"Total Users: {len(users)}\n")
        file.write("=" * 80 + "\n\n")
        
        for i, user in enumerate(users, 1):
            file.write(f"User #{i}\n")
            file.write(f"Name: {user['name']}\n")
            file.write(f"SAM Account Name: {user['samaccountname']}\n")
            file.write(f"Domain: {user['domain']}\n")
            file.write(f"Enabled: {user['enabled']}\n")
            file.write(f"Object Identifier: {user['object_identifier']}\n")
            file.write(f"Distinguished Name: {user['distinguished_name']}\n")
            file.write(f"Description: {user['description']}\n")
            file.write(f"Email: {user['email']}\n")
            file.write(f"Admin Count: {user['admin_count']}\n")
            file.write(f"Password Never Expires: {user['pwd_never_expires']}\n")
            file.write(f"Last Logon: {user['last_logon']}\n")
            file.write(f"Last Logon Timestamp: {user['last_logon_timestamp']}\n")
            file.write(f"Password Last Set: {user['pwd_last_set']}\n")
            file.write("-" * 80 + "\n\n")


def write_usernames_only(users, output_file):
    """Write only usernames to a simple text file."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    with open(output_file, 'w', encoding='utf-8') as file:
        file.write(f"# BloodHound Usernames List\n")
        file.write(f"# Generated: {timestamp}\n")
        file.write(f"# Total Users: {len(users)}\n\n")
        
        for user in users:
            if user['samaccountname'] != 'N/A':
                file.write(f"{user['samaccountname']}\n")


def main():
    """Main function to execute the user extraction."""
    # Define paths
    script_dir = os.path.dirname(os.path.abspath(__file__))
    collected_data_dir = os.path.join(script_dir, 'collected_data')
    
    # Find the users JSON file
    users_file = None
    for filename in os.listdir(collected_data_dir):
        if filename.endswith('_users.json'):
            users_file = os.path.join(collected_data_dir, filename)
            break
    
    if not users_file:
        print("Error: No users JSON file found in collected_data directory.")
        return
    
    print(f"Found users file: {users_file}")
    
    # Load and parse the JSON file
    json_data = load_json_file(users_file)
    if not json_data:
        return
    
    # Extract user information
    users = extract_users(json_data)
    if not users:
        print("No users found in the JSON file.")
        return
    
    print(f"Extracted {len(users)} users from the JSON file.")
    
    # Generate output filenames with clear, descriptive names
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    detailed_output = f"bloodhound_users_detailed_{timestamp}.txt"
    usernames_output = f"bloodhound_usernames_list_{timestamp}.txt"
    
    # Write detailed users information
    write_users_to_txt(users, detailed_output)
    print(f"Detailed user information written to: {detailed_output}")
    
    # Write usernames only
    write_usernames_only(users, usernames_output)
    print(f"Usernames only written to: {usernames_output}")
    
    # Print summary
    print("\n" + "=" * 50)
    print("EXTRACTION SUMMARY")
    print("=" * 50)
    print(f"Total users processed: {len(users)}")
    print(f"Detailed output: {detailed_output}")
    print(f"Usernames only: {usernames_output}")
    
    # Print some statistics
    enabled_users = sum(1 for user in users if user['enabled'] is True)
    admin_users = sum(1 for user in users if user['admin_count'] is True)
    
    print(f"\nStatistics:")
    print(f"- Enabled users: {enabled_users}")
    print(f"- Admin users: {admin_users}")


if __name__ == "__main__":
    main()