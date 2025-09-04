import pandas as pd
import time
import requests
from threading import Thread

class UserSimulator():
    """
    Generates fake traffic
    """
    def __init__(self, activity_file, recommendation_endpoint, feedback_endpoint):
        """
        Create a UserSimulator object
        @param activity_file: path to the file containing the user activty tuples (userid, itemid, rating)
        @param recommendation_endpoint: the endpoint (url:port) of the recommender system service
        @param feedback_endpoint: the endpoint (url:port) of the ss
        """
        self.df = pd.read_csv(activity_file, dtype={'userId':int, 'movieId':int, 'rating':float})
        self.df = self.df.sample(frac=1)
        self.recommendation_endpoint = recommendation_endpoint
        self.feedback_endpoint = feedback_endpoint
        self.i = 0
        self.running = False
        self.daemon = None

    def get_action(self):
        """
        Draw one user action from the list
        @return res: a triplet (userid, itemid, rating)
        """
        # when input is exhausted, start over
        if self.i >= len(self.df):
            self.i = 0
        res = self.df.iloc[self.i].tolist()
        self.i += 1
        return res

    def start(self):
        """
        Start simulation (spawn a new thread)
        """
        self.running = True
        self.daemon = Thread(target=self.run_simulation, daemon=True, name='simulator')
        self.daemon.start()

    def stop(self):
        """
        Stop simulation (set the running variable to False, which terminates the thread)
        """
        self.running = False

    def run_simulation(self):
        """
        Extract a user action and sends it to the recommender system to get a rating back
        """
        while self.running:

            userid, itemid, rating = self.get_action()

            time.sleep(1)

            response = requests.get(
                self.recommendation_endpoint,
                params={'userid': userid, 'itemid': itemid}
            )
            print(response, flush=True)
            estimated_rating = response.json()['estimated_rating']

            feedback_payload = {
                'user': int(userid),
                'actual_score': float(rating),
                'estimated_score': float(estimated_rating)
            }
            feedback_response = requests.post(
                self.feedback_endpoint,
                json=feedback_payload
            )
            print(feedback_response.text, flush=True)
            print(userid, itemid, rating, estimated_rating, flush=True)
        self.daemon = None
