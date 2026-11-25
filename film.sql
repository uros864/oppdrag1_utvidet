CREATE TABLE kunder (
    kunde_id INT AUTO_INCREMENT PRIMARY KEY,
    navn VARCHAR(100) NOT NULL,
    epost VARCHAR(150) NOT NULL UNIQUE
);
CREATE TABLE filmer (
    film_id INT AUTO_INCREMENT PRIMARY KEY,
    navn VARCHAR(100) NOT NULL,
    voksenpris INT NOT NULL,
    barnepris INT NOT NULL
);
CREATE TABLE bestillinger (
    film_id INT,
    kunde_id INT NOT NULL,
    dato DATE NOT NULL,
    voksne INT NOT NULL,
    barn INT NOT NULL,
    FOREIGN KEY (film_id) REFERENCES filmer(film_id),
    FOREIGN KEY (kunde_id) REFERENCES kunder(kunde_id)
);
