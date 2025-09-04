FROM python:3.10-slim
WORKDIR /app
COPY exercises/exercise-8/feedback_collector/feedback_collector.py /app/
RUN pip install flask
EXPOSE 5002
CMD ["python", "feedback_collector.py"]