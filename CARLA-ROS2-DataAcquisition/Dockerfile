FROM python:3.12-slim-bookworm

ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 PYGAME_HIDE_SUPPORT_PROMPT=1 \
    SDL_AUDIODRIVER=dummy OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
    PYTHONPATH=/app/tools:/app/src/collision_avoidance_system HOME=/tmp
WORKDIR /app
RUN apt-get update && apt-get install -y --no-install-recommends \
    libstdc++6 libglib2.0-0 libgomp1 libgl1 libx11-6 libxext6 libxrender1 \
    libxrandr2 libxcursor1 libxi6 libxss1 libxfixes3 libxkbcommon0 libxinerama1 \
    && rm -rf /var/lib/apt/lists/*
COPY docker/requirements.txt docker/requirements.txt
RUN python -m pip install --no-cache-dir --only-binary=:all: -r docker/requirements.txt
COPY maps/ maps/
COPY tools/ tools/
COPY src/ src/
COPY docker/entrypoint.py docker/test_entrypoint.py docker/
# Some locally created PNGs are readable only by their owner.
RUN chmod -R a+rX /app && mkdir -p .lab && chown 1000:1000 .lab
USER 1000:1000
RUN python -c "import carla, cv2, pygame, preview_alpha_visit"
ENTRYPOINT ["python", "docker/entrypoint.py"]
CMD ["help"]
