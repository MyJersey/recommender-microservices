FROM python:3.10-slim

WORKDIR /app

COPY exercises/exercise-8/user_simulator/user_simulator.py /app/
COPY data/movielens/ml-latest-small/ratings.csv /app/ratings.csv

RUN pip install pandas requests

CMD ["python", "user_simulator.py"]

