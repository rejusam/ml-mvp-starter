# Level 3: a container = the code + the exact libraries + the trained model,
# in one box that runs the same on any computer.
#
# Build:  docker build -t my-first-model .
# Run:    docker run --rm -p 7860:7860 my-first-model
# Open:   http://localhost:7860
#
# Port 7860 is used everywhere (laptop, Codespaces, Hugging Face), so there
# is only one number to remember.

# Start from a small official Python image, same version as the course
FROM python:3.11-slim

# Do not run as the all-powerful root user (Hugging Face expects user id 1000)
RUN useradd --create-home --uid 1000 appuser
USER appuser
WORKDIR /home/appuser/app

# Install the exact library versions first (this layer is reused between builds)
COPY --chown=appuser requirements.txt .
RUN pip install --no-cache-dir --user -r requirements.txt

# Copy in only what the app needs: settings, code, data, model, report card
COPY --chown=appuser config.py streamlit_app.py penguins_size.csv model.joblib metrics.json ./

# Tell Docker which port the app listens on
EXPOSE 7860

# Start the web page when the container starts
CMD ["python", "-m", "streamlit", "run", "streamlit_app.py", "--server.port=7860", "--server.address=0.0.0.0", "--server.headless=true"]
