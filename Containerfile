FROM docker.io/library/python:3.13-slim
RUN python -m pip install --no-cache-dir strictdoc==0.30.1
ENV HOME=/tmp PYTHONDONTWRITEBYTECODE=1
WORKDIR /spec
CMD ["python", "check_trace.py"]
