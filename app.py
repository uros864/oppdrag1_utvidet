import pymysql
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

def koble_til_database():
    forbindelse = pymysql.connect(
        host="10.200.15.21",
        user="eksternbruker",
        password="0107ballUros",
        database="film",
        charset="utf8mb4",
        cursorclass=pymysql.cursors.DictCursor,
        connect_timeout=5
    )
    return forbindelse


@app.route("/kunder")
def kunder():
    sok = request.args.get("sok", "")
    sokeverdi = "%" + sok + "%"

    with (
        koble_til_database() as forbindelse,
        forbindelse.cursor() as peker,
    ):
        sql = (
            "SELECT *"
            "FROM kunder ORDER BY kunde_id"
        )

        peker.execute(sql, (sokeverdi,))
        kundeliste = peker.fetchall()

    return render_template("kunder.html", kunder=kundeliste)


@app.route("/")
def index():
    return render_template("index.html")

@app.route("/om")
def om():
    return render_template(
        "om.html"
        )


@app.route("/bestilling", methods=["GET","POST"])
def bestilling():

    filmer = [
        {"navn":"Minions & monstre", "barnepris":170, "voksenpris":205 },
        {"navn":"En nasjon i sjakk", "barnepris":150, "voksenpris":190 },
        {"navn":"film3", "barnepris":149, "voksenpris":199 },
        {"navn":"film4", "barnepris":149, "voksenpris":199 }
            ]

    if request.method == "POST":
        navn = request.form["navn"]
        epost = request.form["epost"]
        film_navn = request.form["film_navn"]
        voksne = request.form["voksne"]
        barn = request.form["barn"]
        briller = request.form.get("briller")
        kommentar = request.form.get("kommentar","")
        for film in filmer:
            if film["navn"]  == film_navn:
                if briller == "on":
                    pris = film["barnepris"]* int(barn) + film["voksenpris"]*int(voksne)+ 40*(int(barn)+int(voksne))
                else:
                    pris = film["barnepris"]* int(barn) + film["voksenpris"]*int(voksne)
        return render_template(
            "bekreftelse.html",
            navn=navn,
            epost=epost,
            film_navn=film_navn,
            pris=pris,
            kommentar=kommentar,
            briller=briller
        )

    return render_template(
        "bestilling.html",
        filmer=filmer)

@app.route("/ny")
def ny_kunde():
    return render_template("ny_kunde.html")


@app.route("/lagre", methods=["POST"])
def lagre_kunde():
    navn = request.form["navn"]
    epost = request.form["epost"]

    with (
        koble_til_database() as forbindelse,
        forbindelse.cursor() as peker,
    ):
        sql = "INSERT INTO kunder (navn, epost) VALUES (%s, %s)"
        verdier = (navn, epost)

        peker.execute(sql, verdier)
        forbindelse.commit()

    return redirect(url_for("kunder"))

if __name__ == "__main__":
    app.run(debug=True)