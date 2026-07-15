FROM python:3.11-slim

LABEL maintainer="Carlos Henrique"

WORKDIR /app

COPY . .

RUN pip install flask

EXPOSE 5000

CMD ["python3", "app.py"]
