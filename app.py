# from flask import Flask, request, redirect, render_template
# from pymongo.mongo_client import MongoClient
# from pymongo.server_api import ServerApi
# import certifi

# app = Flask(__name__)

# # MongoDB Atlas connection string (replace password with yours)
# MONGO_URI = "mongodb+srv://tribhuwanpandey733_db_user:k14fmAuOX1PQmBK8@dummy.jskdahe.mongodb.net/mydb?retryWrites=true&w=majority"

# # Use Server API v1 + certifi CA bundle for proper TLS
# client = MongoClient(MONGO_URI, server_api=ServerApi('1'), tlsCAFile=certifi.where())
# db = client["mydb"]
# collection = db["users"]

# @app.route("/", methods=["GET", "POST"])
# def submit_form():
#     error = ""
#     if request.method == "POST":
#         name = request.form.get("name")
#         email = request.form.get("email")
#         try:
#             collection.insert_one({"name": name, "email": email})
#             return redirect("/success")
#         except Exception as e:
#             error = str(e)
#     return render_template("form.html", error=error)

# @app.route("/success")
# def success():
#     return render_template("success.html")

# if __name__ == "__main__":
#     app.run(debug=True)
