# Plan for Feedback Generation

This document presents the complete pipeline for generating realistic feedback in JSON format.

## Overview

1. Data retreaval :
    - Extracting real metadata (categories, courses, and feedback structures) from a live Moodle instance using Web Services.

2. Feedback Generation : 
    - Creating large-scale, anonymized, and realistic feedback datasets in JSON format for testing and analysis purposes.

### Phase 1:
The scripts in the retrieve/ directory are used to pull metadata from Moodle. These metadata files (Pickle format) serve as the foundation for the generator. 

### Phase 2: Feedback Generation
Once the metadata is retrieved, the main.py script uses this data to simulate realistic student responses.

Content & Logic :
    - main.py will load the pickle files.
    - it will simulate courses with 20-100 students
    - it will map the results in the `feedback-contents\` directory containing individual JSON files for each
    feedback id;



