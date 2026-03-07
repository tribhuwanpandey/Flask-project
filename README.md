# Master 2 - Backend Branch

This branch contains the **backend part** of the To-Do application.

## Files

- `app.py` : Flask application handling API routes.
- `README.md` : This description file.

## Functionality

- API route `/submittodoitem` accepts POST requests with:
  - itemName
  - itemDescription
- Stores submitted To-Do items in MongoDB.
- Does **not** include frontend HTML or form pages.

![alt text](<Screenshot 2026-03-07 130137.png>)