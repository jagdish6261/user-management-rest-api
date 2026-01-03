from flask import Flask, request, jsonify
app = Flask(__name__)

users = []


@app.route("/", methods=["GET"])
def home():
    return jsonify({"message": "user management rest api is running"})


@app.route("/users", methods=["GET"])
def get_users():
    return jsonify(users)


@app.route("/users", methods=["POST"])
def add_user():
    data = request.get_json()

    if not data or "name" not in data:
        return jsonify({"error": "Name is required"})

    new_user = {
        "id": len(users)+1,
        "name": data["name"]
    }

    users.append(new_user)
    return jsonify(new_users)


@app.route("/users/<int:users_id>", methods=["PUT"])
def update_user(user_id):
    data = request.get_json()

    for user in users:
        if user["id"] == user_id:
            user["name"] = data.get("name", user["name"])
            return jsonify(user)

    return jsonify({"error": "user not found"})


@app.route("/users/<int:user_id>", methods=["Delete"])
def delete_user(user_id):
    for user in users:
        if user["id"] == user_id:
            users.remove(user)
            return jsonify({"message": "user deleted"})

    return jsonify({"error": "user not found"})


if __name__ == "__main__":
    app.run(debug=True)
