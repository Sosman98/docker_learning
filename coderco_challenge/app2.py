from flask import Flask
import redis
app = Flask(__name__)

r = redis.Redis(host='redis', port=6379, db=0, decode_responses=True)

@app.route('/')
def welcome_message():
    
    return 'Welcome to the Flask application!'


@app.route('/count')
def count_visits():    
    # Increment the visit count
    visit_count = r.incr('visit_count')
    return f'This page has been visited {visit_count} times.'

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5003)

