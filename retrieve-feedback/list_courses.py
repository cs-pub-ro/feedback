#!/usr/bin/env python3
# (c) Mihai Chiroiu 18 May 2020
# (c) Razvan Deaconescu
# sudo pip3 install requests
# https://docs.moodle.org/dev/Web_service_API_functions

#!/usr/bin/env python3



import requests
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
    Read Moodle URL and user credentials from the configuration file.

    Parameters:
        config_file (str): Path to the configuration file.
    """
    global username
    global password
    global base_url
    global rest_url

    config = configparser.ConfigParser()
    config.read(config_file)

    # Moodle server URL.
    base_url = config["connect"]["url"]

    # REST API endpoint.
    rest_url = base_url + "/webservice/rest/server.php"

    # Login credentials.
    username = config["connect"]["username"]
    password = config["connect"]["password"]


def get_auth_token():
    """
    Authenticate with Moodle and retrieve the web service token.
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
    Retrieve the courses in which the authenticated user is enrolled.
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
    Retrieve all Moodle courses.

    Administrative privileges are required.
    """
    payload = {
        "wstoken": moodle_token,
        "moodlewsrestformat": "json",
        "wsfunction": "core_course_get_courses",
    }

    response = requests.post(rest_url, params=payload)
    response.raise_for_status()

    return response.json()


def print_courses(courses):
    """
    Display basic information for every course.

    Parameters:
        courses (list): List of Moodle courses.
    """
    for course in courses:
        print(
            "\"{}\",\"{}\",\"{}\"".format(
                course["id"],
                course["shortname"],
                course["fullname"],
            )
        )


def main():
    """
    Main execution flow.

    Steps:
        1. Read configuration.
        2. Authenticate.
        3. Retrieve user information.
        4. Retrieve all courses.
        5. Display course information.
    """

    parse_config(CONFIG_FILE)

    # Authenticate and obtain a valid token.
    get_auth_token()

    # Retrieve the authenticated user's ID.
    get_userid()

    # Retrieve all available Moodle courses.
    courses = get_courses()

    # Print course information.
    print_courses(courses)


if __name__ == "__main__":
    main()
