FROM python

WORKDIR /app

COPY requirements.txt .

RUN pip install -r requirements.txt

COPY . .

RUN python manage.py migrate

EXPOSE 8000

CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]

# docker build -t first_django_app:1.0 .            -> build image from Dockerfile
# docker run -p 3000:8000 first_django_app:1.0      -> run container on port 3000 from image exposed on port 8000
# docker-compose up --build --d                     -> run docker-compose