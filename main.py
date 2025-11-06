import string
import random

from flask import Flask, request, render_template

google_auth_endpoint = 'https://accounts.google.com/o/oauth2/v2/auth?'

app = Flask(__name__)


def generate_state():
    '''
    Generate a random string to be used for state
    :return: state_string - random string
    '''

    length = 10
    state_string = ''.join(random.choices(string.ascii_letters+string.digits, k=length))
    return state_string


@app.route('/')
def index():
    # generate state string
    random_state_string = generate_state()
    print(random_state_string)
    response_type = 'response_type=code&'
    client_id = 'client_id=961202042697-i654hv1t9ovcpgtb8s0ggkdv4rojv8em.apps.googleusercontent.com&'
    redirect_uri = 'redirect_uri=http://localhost:8080/oauth&'
    scope = 'scope=https://www.googleapis.com/auth/userinfo.profile&'
    state = f'state={random_state_string}&'
    prompt = 'prompt=consent&'
    include_granted_scopes = 'include_granted_scopes=true'
    oauth_url = (
            google_auth_endpoint + response_type +
            client_id + redirect_uri +
            scope + state + prompt + include_granted_scopes
    )
    print(oauth_url)
    return render_template('index.html',oauth_url=oauth_url)


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080, debug=True)
