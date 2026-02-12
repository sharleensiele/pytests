"""
Task 3: Using a Third-Party Library (requests)

This script fetches data from a public API and displays useful information.
"""

import requests

# Public API URL
url = "https://api.github.com"

# Send GET request
response = requests.get(url)

# Convert response to JSON
data = response.json()

# Display useful data
print("GitHub API Information")
print("----------------------")
print("Status Code:", response.status_code)
print("Current user URL:", data["current_user_url"])
print("Repository URL:", data["repository_url"])
print("Issues URL:", data["issues_url"])
