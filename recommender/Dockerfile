FROM python:3.10-slim
WORKDIR /app
COPY exercises/exercise-8/recommender/recommender.py /app/
COPY data/movielens/ml-latest-small/ratings.csv /app/ratings.csv
RUN pip install flask pandas
EXPOSE 5001
CMD ["python", "recommender.py"]
