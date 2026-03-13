import sqlite3

conn = sqlite3.connect("radios.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS radios (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    country TEXT,
    city TEXT,
    stream TEXT
)
""")

radios = [

("KEXP", "USA", "Seattle", "https://kexp-mp3-128.streamguys1.com/kexp128.mp3"),

("Radio Paradise", "USA", "Paradise", "https://stream.radioparadise.com/mp3-192"),

("BBC Radio 6", "UK", "Manchester", "http://stream.live.vc.bbcmedia.co.uk/bbc_6music"),

("FIP", "France", "Nantes", "http://direct.fipradio.fr/live/fip-midfi.mp3"),

("ABC Jazz", "Australia", "Adelaide", "https://live-radio01.mediahubaustralia.com/JAZ/mp3/"),

("Radio Swiss Jazz", "Switzerland", "Basel", "https://stream.srg-ssr.ch/m/rsj/mp3_128")

]

cursor.executemany(
"INSERT INTO radios (name,country,city,stream) VALUES (?,?,?,?)",
radios
)

conn.commit()
conn.close()

print("Radios cargadas")