FROM docker.io/library/python:3.13-slim
RUN python -m pip install --no-cache-dir strictdoc==0.30.1
ENV HOME=/tmp PYTHONDONTWRITEBYTECODE=1
# StrictDoc creates scratch files relative to the working directory.
WORKDIR /out
CMD ["python", "/spec/check_trace.py"]
