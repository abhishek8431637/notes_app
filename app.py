from flask import Flask, render_template, request, jsonify

app = Flask(__name__)


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/submit_profile', methods=['POST'])
def submit_profile():

    data = request.get_json()

    profile = {
        "name": data.get("name"),
        "bio": data.get("bio"),
        "image": data.get("image")
    }

    return jsonify(profile)


if __name__ == '__main__':
    app.run(debug=True)
