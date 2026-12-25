# Genre-Based Music Recommender

A Python program that suggests songs from a CSV file based on the genre you choose.

## Features
- Loads song data from `songs.csv`
- Lists the available genres
- Shows matching songs and artists, ignoring capital letters
- Handles a missing dataset file or an unknown genre

## Technologies
Python, Pandas

## How to Run
Open a terminal in this project folder, then run:

```bash
pip install pandas
python main.py
```

## Example

```text
Enter your favorite genre: pop

===== RECOMMENDED SONGS =====

🎵 Song: Shape of You
🎤 Artist: Ed Sheeran

🎵 Song: Perfect
🎤 Artist: Ed Sheeran

🎵 Song: Blinding Lights
🎤 Artist: The Weeknd
```

## Limitations
- Recommends by genre only
- Uses a small dataset and does not learn user preferences

## Future Improvements
- Recommend similar songs using features such as tempo, mood and genre
- Use a larger dataset
- Build a Streamlit interface

👨‍💻 Author

Arsheen Shaikh

---

