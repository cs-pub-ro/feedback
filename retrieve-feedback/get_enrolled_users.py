#!/usr/bin/env python3
# (c) Mihai Chiroiu 18 May 2020
# sudo pip3 install requests
# https://docs.moodle.org/dev/Web_service_API_functions

#!/usr/bin/env python3



import json
import requests
import sys
import configparser


# Configuration file containing Moodle URL and credentials.
CONFIG_FILE = "feedback.conf"

# Global variables populated after reading the configuration file.
username = ""
password = ""
base_url = ""
rest_url = ""
moodle_token = ""
userid = ""


def parse_config(config_file):
    """
    Read Moodle connection information from the configuration file.

    Parameters:
        config_file (str): Path to the configuration file.
    """
    global username
    global password
    global base_url
    global rest_url

    config = configparser.ConfigParser()
    config.read(config_file)

    # Base Moodle URL.
    base_url = config["connect"]["url"]

    # REST endpoint used by all Moodle API requests.
    rest_url = base_url + "/webservice/rest/server.php"

    # User credentials.
    username = config["connect"]["username"]
    password = config["connect"]["password"]


def get_auth_token():
    """
    Authenticate with Moodle and retrieve a web service token.

    The token is required for every subsequent API request.
    """
    global moodle_token

    token_url = base_url + "/login/token.php"

    payload = {
        "username": username,
        "password": password,
        "moodlewsrestformat": "json",
        "service": "moodle_mobile_app",
    }

    response = requests.post(token_url, params=payload)
    response.raise_for_status()

    result = response.json()

    if "token" not in result:
        raise RuntimeError(f"Authentication failed: {result}")

    moodle_token = result["token"]


def get_userid():
    """
    Retrieve the ID of the authenticated Moodle user.
    """
    global userid

    payload = {
        "wstoken": moodle_token,
        "moodlewsrestformat": "json",
        "wsfunction": "core_webservice_get_site_info",
    }

    response = requests.post(rest_url, params=payload)
    response.raise_for_status()

    result = response.json()

    userid = result["userid"]


def get_user_courses():
    """
    Return the list of courses in which the current user is enrolled.
    """
    payload = {
        "wstoken": moodle_token,
        "moodlewsrestformat": "json",
        "wsfunction": "core_enrol_get_users_courses",
        "userid": userid,
    }

    response = requests.post(rest_url, params=payload)
    response.raise_for_status()

    return response.json()


def get_courses():
    """
    Retrieve every course from Moodle.

    Administrative permissions are required.
    """
    payload = {
        "wstoken": moodle_token,
        "moodlewsrestformat": "json",
        "wsfunction": "core_course_get_courses",
    }

    response = requests.post(rest_url, params=payload)
    response.raise_for_status()

    return response.json()

def get_enrolled_users(courses):
    """
    Retrieve all enrolled users for every course and save the results
    into individual JSON files.

    Parameters:
        courses (list): List of Moodle courses.
    """

    for course in courses:
        payload = {
            "wstoken": moodle_token,
            "moodlewsrestformat": "json",
            "wsfunction": "core_enrol_get_enrolled_users",
            "courseid": int(course["id"]),
        }

        response = requests.post(rest_url, params=payload)
        response.raise_for_status()

        result = response.json()

        # Replace '/' because it cannot safely appear in filenames.
        filename = course["shortname"].replace("/", "|") + "_users.json"

        # Save the enrolled users in a readable JSON format.
        with open(filename, "w", encoding="utf-8") as outfile:
            json.dump(result, outfile, indent=4)

        print(f"Saved users for course: {course['shortname']}")


def main():
    """
    Main execution flow.

    Steps:
        1. Read configuration.
        2. Authenticate.
        3. Retrieve current user information.
        4. Retrieve all Moodle courses.
        5. Export enrolled users for every course.
    """

    parse_config(CONFIG_FILE)

    # Authenticate and obtain a valid token.
    get_auth_token()

    # Retrieve the current user's Moodle ID.
    get_userid()

    # Retrieve every course from Moodle.
    courses = get_courses()

    # Download enrolled users for every course.
    get_enrolled_users(courses)


if __name__ == "__main__":
    sys.exit(main())
