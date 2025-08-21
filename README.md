# InfoSphere - Version 1.0.0

**InfoSphere** is a Flask-based news web application designed to collect, display, and manage news from around the world.  

This is **version 1.0.0** of the app, featuring core news management and user role functionality.

---

## Features in Version 1.0.0

- **View News**: Display news headlines with category, author, and date.  
- **Add News**: Normal users and admins can add news articles with:
  - Headline
  - Description
  - Author Name
  - Category (General, Lifestyle, Travel, Sports)  
- **Delete News**: Admins can remove news articles.  
- **User Roles**:
  - **Guest**: View news and contact the admin.  
  - **Normal User**: View and add news.  
  - **Admin**: View, add, and delete news.  
- **Contact Page**: Displays admin email and phone.  
- **User Registration and Login**.  
- **Logging**: Tracks user actions (login, logout, news added/deleted) in `logs.txt`.

---

## Technologies Used

- Python 3  
- Flask Framework  
- HTML / CSS  
- File-based storage (`news.txt`, `users.txt`, `logs.txt`)  

---
