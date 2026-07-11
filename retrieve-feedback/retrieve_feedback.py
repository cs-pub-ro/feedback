#!/usr/bin/env python3

"""
Retrieve feedback from Moodle site. Use Moodle web service API functions to
list courses, list feedback forms in courses and retrieve feedback contents.

Tested on UPB Moodle sites.

Configure URL and credentials in feedback.conf file.

(c) Mihai Chiroiu 18 May 2020
(c) Razvan Deaconescu, razvan.deaconescu@upb.ro
"""

import json
import requests
import sys
import configparser

# Configuration file containing Moodle credentials.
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
    Read configuration file and initialize connection parameters.
    """
    global username
    global password
    global base_url
    global rest_url

    config = configparser.ConfigParser()
    config.read(config_file)

    # Read Moodle server information.
    base_url = config["connect"]["url"]
    rest_url = base_url + "/webservice/rest/server.php"

    # Read authentication credentials.
    username = config["connect"]["username"]
    password = config["connect"]["password"]


def get_auth_token():
    """
    Authenticate using Moodle credentials and retrieve the web service token.
    """
    global moodle_token

    token_url = base_url + "/login/token.php"

    payload = {
        "username": username,
        "password": password,
        "moodlewsrestformat": "json",
        "service": "moodle_mobile_app"
    }

    response = requests.post(token_url, params=payload)
    response.raise_for_status()

    res_json = response.json()

    if "token" not in res_json:
        raise RuntimeError(f"Authentication failed: {res_json}")

    moodle_token = res_json["token"]


def get_userid():
    """
    Retrieve the authenticated user's Moodle ID.
    """
    global userid

    payload = {
        "wstoken": moodle_token,
        "moodlewsrestformat": "json",
        "wsfunction": "core_webservice_get_site_info"
    }

    response = requests.post(rest_url, params=payload)
    response.raise_for_status()

    res_json = response.json()

    if "userid" not in res_json:
        raise RuntimeError(f"Could not retrieve user id: {res_json}")

    userid = res_json["userid"]

def get_user_courses():
    """
    Retrieve the list of courses in which the current user is enrolled.
    """
    payload = {
        "wstoken": moodle_token,
        "moodlewsrestformat": "json",
        "wsfunction": "core_enrol_get_users_courses",
        "userid": userid
    }

    response = requests.post(rest_url, params=payload)
    response.raise_for_status()

    return response.json()


def get_courses():
    """
    Retrieve all Moodle courses.

    NOTE:
    This function requires administrative privileges.
    """
    payload = {
        "wstoken": moodle_token,
        "moodlewsrestformat": "json",
        "wsfunction": "core_course_get_courses"
    }

    response = requests.post(rest_url, params=payload)
    response.raise_for_status()

    return response.json()


def get_user_courses_ids():
    """
    Build a dictionary containing the enrolled course IDs.

    Returns:
        dict:
            key   -> course ID
            value -> course short name
    """
    course_ids = {}

    # Store each enrolled course using its ID as dictionary key.
    for course in get_user_courses():
        course_ids[course["id"]] = course["shortname"]

    return course_ids


def get_courses_ids():
    """
    Build a dictionary containing all Moodle course IDs.

    Returns:
        dict:
            key   -> course ID
            value -> course short name
    """
    course_ids = {}

    # Store every available course.
    for course in get_courses():
        course_ids[course["id"]] = course["shortname"]

    return course_ids

def get_user_feedback_ids():
    """
    Retrieve the feedback form IDs associated with all Moodle courses.

    If multiple feedback forms exist for the same course, only the first one
    is kept.

    TODO:
        Identify the official feedback form instead of selecting the first one.
    """
    course_ids = get_courses_ids()

    payload = {
        "wstoken": moodle_token,
        "moodlewsrestformat": "json",
        "wsfunction": "mod_feedback_get_feedbacks_by_courses"
    }

    NUM_COURSES_PER_QUERY = 50

    feedback_ids = {}
    batch_size = 0

    for course_id in course_ids:
        # Moodle accepts a limited number of course IDs per request.
        payload[f"courseids[{batch_size}]"] = course_id
        batch_size += 1

        if batch_size == NUM_COURSES_PER_QUERY:
            response = requests.post(rest_url, params=payload)
            response.raise_for_status()

            res_json = response.json()

            # Associate each feedback form with its course.
            for feedback in res_json.get("feedbacks", []):
                course_name = course_ids[feedback["course"]]

                # Ignore duplicate feedback forms for the same course.
                if course_name in feedback_ids.values():
                    print(
                        f"Already exists feedback for course "
                        f"{feedback['course']} ({course_name})"
                    )
                    continue

                feedback_ids[feedback["id"]] = course_name

            # Prepare the next batch.
            payload = {
                "wstoken": moodle_token,
                "moodlewsrestformat": "json",
                "wsfunction": "mod_feedback_get_feedbacks_by_courses"
            }
            batch_size = 0

    # Process the remaining courses (if fewer than NUM_COURSES_PER_QUERY).
    if batch_size > 0:
        response = requests.post(rest_url, params=payload)
        response.raise_for_status()

        res_json = response.json()

        for feedback in res_json.get("feedbacks", []):
            course_name = course_ids[feedback["course"]]

            if course_name in feedback_ids.values():
                print(
                    f"Already exists feedback for course "
                    f"{feedback['course']} ({course_name})"
                )
                continue

            feedback_ids[feedback["id"]] = course_name

    return feedback_ids


def get_user_feedback():
    """
    Download the response analysis for every feedback form and save each one
    into a JSON file.
    """
    feedback_ids = get_user_feedback_ids()

    payload = {
        "wstoken": moodle_token,
        "moodlewsrestformat": "json",
        "wsfunction": "mod_feedback_get_responses_analysis"
    }

    for feedback_id, course_name in feedback_ids.items():
        payload["feedbackid"] = feedback_id

        response = requests.post(rest_url, params=payload)
        response.raise_for_status()

        res_json = response.json()

        # '/' is not valid in file names, therefore replace it.
        filename = course_name.replace("/", "|") + ".json"

        with open(filename, "w", encoding = "utf-8") as outfile:
            json.dump(res_json, outfile, indent=4, ensure_ascii = False)


def main():
    """
    Execute the complete feedback retrieval workflow.
    """
    parse_config(CONFIG_FILE)
    get_auth_token()
    get_userid()
    get_user_feedback()


if __name__ == "__main__":
    sys.exit(main())
