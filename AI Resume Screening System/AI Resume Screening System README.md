# Resume Skill Matcher

A Python script that compares the text of a resume with the skills listed for different job roles and shows the matches for each role.

## Features
- Reads resume text from `resume.txt`
- Loads job roles and skills from `jobs.csv`
- Displays the matched skills for each role

## Technologies
Python, Pandas

## How to Run
Open a terminal in this project folder, then run:

```bash
pip install pandas
python main.py
```

## Example

`jobs.csv`:

```csv
Job Role,Skills
Data Scientist,"python,machine learning,pandas"
Web Developer,"html,css,javascript"
Data Analyst,"excel,pandas,sql"
```

`resume.txt`:

```text
I know python, pandas, machine learning and sql.
```

Output:

```text
 
===== MATCHING JOBS =====

Job Role: Data Scientist
Matched Skills: ['python', 'machine learning', 'pandas']

Job Role: Web Developer
No matching skills found

Job Role: Data Analyst
Matched Skills: ['pandas', 'sql']
```

## Limitations
- Matches parts of words, so "java" also matches "javascript"
- Does not score or rank job roles

## Future Improvements
- Whole-word matching
- Match percentage and missing skills
- PDF resume support
---

👨‍💻 Author

Arsheen Shaikh

---
