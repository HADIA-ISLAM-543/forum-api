from flask import Flask, jsonify
app = Flask(__name__)
posts = [
    {'id': 1, 'title': 'Hello World', 'author': 'alice', 'body': 'First post!'},
    {'id': 2, 'title': 'Git Tips', 'author': 'bob', 'body': 'Always commit early.'},
    {'id': 3, 'title': 'REST 101', 'author': 'carol', 'body': 'GET, POST, PUT, DELETE.'},
]

@app.route('/posts', methods=['GET'])
def get_posts():
    return jsonify(posts), 200

if __name__ == '__main__':
    app.run(debug=True)
