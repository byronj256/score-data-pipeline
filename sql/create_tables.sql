CREATE TABLE songs (
    song_id INT PRIMARY KEY,
    title NVARCHAR(255) NOT NULL,
    level TINYINT,
    ec_diff FLOAT,
    hc_diff FLOAT
);

CREATE TABLE players (
    player_id INT PRIMARY KEY,
    clear_ability FLOAT
);

CREATE TABLE scores (
    song_id INT NOT NULL,
    player_id INT NOT NULL,
    clear_lamp TINYINT NOT NULL,
    score_grade TINYINT NOT NULL,
    bad_poor SMALLINT,
    PRIMARY KEY (song_id, player_id),
    FOREIGN KEY (song_id) REFERENCES songs(song_id),
    FOREIGN KEY (player_id) REFERENCES players(player_id)
);
