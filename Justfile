# list all available recipes
help:
  just -l

# Lint all available files
lint:
  @echo "Start linting all files..."
  python3 -m flake8 generate-feedback/ process-feedback/ tests/ --max-line-length=120

# Running all tests
test:
  @echo "Running all the tests..."
  python3 -m pytest tests/ -v

# Run a full pipeline for generating mock data and processing it
generate-and-process-mock-data:
  @echo "Step 1: Generating mock data..."
  cd generate-feedback && python3 convert_script.py && python3 main.py --max-students 5 --min-students 1

  @echo "Step 2: Setting up datadir and processing via processor.py..."
  DATADIR=$(mktemp -d) && \
      mkdir -p $DATADIR/processed/courses $DATADIR/processed/categories $DATADIR/users && \
      cp generate-feedback/pickles/*.p $DATADIR/ && \
      cp -r generate-feedback/feedback_contents $DATADIR/ && \
      printf '[files]\ncourses = courses.p\ncategories = categories.p\ncourses4categories = courses4categories.p\nfeedbacks = feedbacks.p\nfeedback_contents = feedback_contents/\nusers = users/\nprocessed_courses = processed/courses/\nprocessed_categories = processed/categories/\n' > $DATADIR/processor.conf && \
      echo "Using datadir: $DATADIR" && \
      cd process-feedback && \
      python3 process_all_courses.py -c $DATADIR/processor.conf -d $DATADIR
