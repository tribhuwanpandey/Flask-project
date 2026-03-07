# Flask MongoDB Form Project

This project is a simple **Flask web application** that collects user data from a form and stores it in **MongoDB Atlas** using **PyMongo**.

---

## Project Overview

The application contains a form where users can enter their information.
When the form is submitted:

1. The Flask backend receives the data.
2. The data is inserted into a MongoDB Atlas database.
3. The user is redirected to a success page.

---

## Technologies Used

* Python 3
* Flask
* PyMongo
* MongoDB Atlas
* HTML (for templates)
* Git & GitHub

---

## Project Structure

```
flask-project/
│
├── app.py
├── requirements.txt
├── templates/
│   ├── index.html
│   └── success.html
└── README.md
```

---

## Setup Instructions

### 1. Clone the Repository

Clone the repository using SSH.

```
git clone git@github.com:your-username/flask-project.git
cd flask-project
```

---

### 2. Create a Virtual Environment

```
python3 -m venv flask_env
source flask_env/bin/activate
```

---

### 3. Install Required Dependencies

```
pip install -r requirements.txt
```

If requirements.txt is not available, install manually:

```
pip install flask pymongo certifi
```

---

### 4. Configure MongoDB Atlas

1. Create a cluster in MongoDB Atlas.
2. Create a database user.
3. Add your IP address in **Network Access**.
4. Copy your MongoDB connection string.

Example:

```
mongodb+srv://tribhuwanpandey733_db_user:k14fmAX1PQmBK8@dummy.jskdahe.mongodb.net/mydb?retryWrites=true&w=majority

```

Update the connection string inside `app.py`.

---

### 5. Run the Flask Application

```
python3 app.py
```

The application will start on:

```
http://127.0.0.1:5000
```

---

### 6. Open in Browser

Open the browser and go to:

```
http://127.0.0.1:5000
```

Fill out the form and submit it.
The data will be stored in MongoDB Atlas.

#### Form

![alt text](<Screenshot 2026-03-06 172339.png>)

#### After filling out the form and submitting it, you will see the following message.

![alt text](<Screenshot 2026-03-06 172345.png>)

#### DB

![alt text](<Screenshot 2026-03-06 172453.png>)

---


