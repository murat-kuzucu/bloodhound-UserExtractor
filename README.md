# BloodHound User Extractor

Simple Python script to extract user information from BloodHound JSON files to text files.

## Usage

1. Place your `*_users.json` file in the `collected_data/` directory
2. Run: `python user_extractor.py`
3. Check output files:
   - `bloodhound_users_detailed_*.txt` - Complete user information
   - `bloodhound_usernames_list_*.txt` - Username list
