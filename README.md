# Student Manager

A Python command-line directory for adding, listing and searching fictional student records. SQLite keeps entries between sessions. Built as a learning project at UPR Bayamón.

## Run locally

Use Python 3.9 or newer with SQLite support. No third-party packages are needed.

```bash
python3 student_manager.py
```

Choose **1** to add a fictional student such as Alex Rivera, Computer Science, year 2. Choose **3** and search for `science`. The search checks names and majors for a case-insensitive match.

```text
ID: 1 | Name: Alex Rivera | Major: Computer Science | Year: 2
```

Choose **2** to list records or **4** to quit. The year is a year of study (1–10).

## Design and limitations

- The original add/list menu uses parameterized SQL. Each record gets a unique ID.
- The new search uses Python case folding for names with accented letters. It reads the whole directory, so it is intended for small datasets.
- The app creates an unencrypted local `students.db` next to the script. Use fictional data only. Git ignores the database.
- Tests use an in-memory database and leave local records untouched.

```bash
python3 -m unittest -v
```

## Next steps

Add editing by ID and deletion with a confirmation prompt.
