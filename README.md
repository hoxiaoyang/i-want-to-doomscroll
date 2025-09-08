# i-want-to-doomscroll

run `python3 manage.py runserver` to run app

I am using SQLLite for database. Since it is automatically installed in python, Django will just use it as a default database. Switching to PostgreSQL is better for scaling: 
https://docs.djangoproject.com/en/5.2/topics/install/#database-installation 

To view the table created in sqlite, type `sqlite3 db.sqlite3` in terminal, followed by `.tables` to list all available tables 
https://sqlite.org/cli.html

`python manage.py makemigrations` to make changes to the database schema

`python manage.py migrate` to make changes to sqllite database