FROM python:latest

COPY . .

RUN pip install flask
RUN pip install mysql-connector-python

EXPOSE 7001

CMD ["python", "app2.py"]