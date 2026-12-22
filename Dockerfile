FROM python:3.12-slim
WORKDIR /app
COPY pyproject.toml README.md ./
COPY zsdrs ./zsdrs
RUN pip install --no-cache-dir .
USER nobody
WORKDIR /tmp
ENTRYPOINT ["zsdrs"]
