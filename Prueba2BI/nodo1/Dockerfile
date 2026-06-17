FROM python:latest

COPY . .

RUN pip install flask
RUN pip install mysql-connector-python

EXPOSE 7000

CMD ["python","app1.py"]