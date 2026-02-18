import requests
from bs4 import BeautifulSoup
import csv
import time
import math

fieldnames = ["song_id", "player_id", "clear_lamp", "score_grade", "bad_poor"]
all_scores = []
song_ids = []

# Get song ids from songs.csv
with open("data/songs.csv", newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        song_ids.append(row["song_id"])

# Create new csv for scores
with open("data/scores.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    
    # Only used for logging
    song_count = 0

    for song_id in song_ids:
        page = 1
        page_count = 1
        song_count += 1

        while page <= page_count:
            
            url = f"http://www.dream-pro.info/~lavalse/LR2IR/search.cgi?mode=ranking&page={page}&bmsid={song_id}"
            response = requests.get(url)
            response.encoding = "shift_jis"
            
            html = requests.get(url).text
            soup = BeautifulSoup(html, "html.parser")
            tables = soup.find_all("table")
            
            score_table = tables[3]
            rows = score_table.find_all("tr")[1:]

            # Extract data from rows
            for row in rows:
                cells = row.find_all("td")
                if len(cells) < 2:
                    continue  # skip empty rows

                link = cells[1].find("a").get("href")
                player_id = link.split("playerid=")[1]

                score_data = {
                    "song_id": song_id,
                    "player_id": player_id,
                    "clear_lamp": cells[3].get_text(),
                    "score_grade": cells[4].get_text(),
                    "bad_poor": cells[7].get_text()
                }

                # Write row immediately to CSV
                writer.writerow(score_data)
            
            
            # If first page, find the page count to see if loading more is required
            if page == 1 and len(rows) == 200:
                info_table = tables[1].find_all("tr")
                player_count_cell = info_table[2].find_all("td")[1]
                player_count = int(player_count_cell.get_text())
                
                # calculate number of pages (100 scores per page)
                page_count = math.ceil(player_count / 100)
                
            page += 1
            
        print(f"Song {song_count}/{len(song_ids)} saved")
