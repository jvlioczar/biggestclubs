"""Title counts updated on 2026-10-31 and again on 2026-12-21 (end of the 2026 South American seasons and the 2026 FIFA Intercontinental Cup)
against the Wikipedia winners tables.
Applied over the source sheets. Clubs not listed keep the sheet values.
Uruguay's cup column adds the Torneo Intermedio (2017–2026) and the Copa AUF Uruguay (since 2022).
Saudi continental titles add the AFC Champions League to the Arab Club Champions Cup.
Saudi league and cup both follow the federation's 2025 review, which moved early King's Cups (1957-1965 and 1970-1975) to the league.
Fields: m world, c continental, l second continental, n league, k cup. "+" adds a club missing from the sheet."""

UPDATES = {
    "br": {"Flamengo": dict(c=4, n=9, k=5), "Palmeiras": dict(c=4, n=12, k=5), "Botafogo": dict(c=1, n=3), "Guarani": dict(n=1), "Corinthians": dict(k=4)},
    "ar": {"Boca Juniors": dict(l=3, n=36, k=5), "River Plate": dict(n=39), "Vélez Sarsfield": dict(n=11), "Estudiantes": dict(n=7), "Rosario Central": dict(n=5), "Lanús": dict(l=2), "Racing": dict(l=1), "Porteño": dict(n=2), "Quilmes": dict(n=2), "Estudiantil Porteño": dict(n=2),
           "+Platense": dict(n=1), "+Belgrano": dict(n=1), "+Central Córdoba": dict(k=1), "+Independiente Rivadavia": dict(k=1)},
    "es": {"Real Madrid": dict(m=9), "Barcelona": dict(n=29, k=32), "Real Sociedad": dict(k=3), "Real Betis": dict(k=3), "Levante": dict(k=0)},
    "it": {"Inter de Milão": dict(n=21, k=10), "Napoli": dict(n=4), "Bologna": dict(k=3)},
    "en": {"Chelsea": dict(m=2), "Liverpool": dict(n=20), "Manchester United": dict(l=1), "Manchester City": dict(l=0, k=8), "Arsenal": dict(c=0, n=14), "Tottenham Hotspur": dict(c=0, l=3), "Leeds United": dict(c=0),
           "Aston Villa": dict(l=1), "Wolverhampton Wanderers": dict(l=0, k=4), "Fulham": dict(l=0), "West Ham United": dict(k=3), "+Crystal Palace": dict(k=1)},
    "de": {"Bayern Munich": dict(n=35, k=21), "VfB Stuttgart": dict(k=4)},
    "fr": {"Paris Saint-Germain": dict(m=2, c=2, n=14, k=16), "Lens": dict(k=1), "RC Roubaix": dict(n=5, k=0), "+CO Roubaix-Tourcoing": dict(n=1), "+Excelsior Roubaix": dict(k=1)},
    "pt": {"Porto": dict(n=31), "Sporting": dict(n=21, k=18), "+Torreense": dict(k=1)},
    "nl": {"PSV Eindhoven": dict(n=27), "AZ": dict(k=5), "RAP Amsterdam": dict(n=5), "HFC": dict(n=3), "Go Ahead": dict(k=1)},
    "uy": {"Peñarol": dict(n=53, k=3), "Nacional": dict(n=50, k=6), "Defensor Sporting": dict(k=3)},
    "co": {"Atlético Nacional": dict(l=0, n=18, k=8), "Junior": dict(n=12), "Santa Fe": dict(n=11), "Once Caldas": dict(k=1), "Deportivo Cali": dict(k=1)},
    "py": {"Olimpia": dict(n=49), "Cerro Porteño": dict(n=35), "Libertad": dict(n=26, k=3), "+General Caballero": dict(k=1), "Sol de América": dict(k=1)},
    "ec": {"LDU": dict(n=13), "Independiente del Valle": dict(n=3, k=2), "El Nacional": dict(k=2), "+Universidad Católica": dict(k=1)},
    "sa": {"Al-Hilal": dict(c=6, n=21, k=10), "Al-Shabab": dict(l=2), "Al-Ahli": dict(c=3, n=9, k=8), "Al-Nassr": dict(n=11, k=5), "Al-Ittihad": dict(c=3, n=14, k=6), "Al-Wehda": dict(n=1, k=1)},
    "be": {"Club Brugge": dict(n=20, k=12), "Union SG": dict(n=12, k=4)},
    "rs": {"Red Star Belgrade": dict(n=37, k=30), "+Partizan": dict(n=27, k=16), "+OFK Beograd": dict(n=5, k=5), "+Vojvodina": dict(n=2, k=2),
           "+SK Jugoslavija": dict(n=2, k=2), "+Obilić": dict(n=1), "+Smederevo": dict(k=1), "+Železnik": dict(k=1), "+Jagodina": dict(k=1),
           "+Čukarički": dict(k=1), "+SAND Subotica": dict(k=1)},
}

# Brazilian supporters, same figures as data/meta.js in Lendas do Futebol Brasileiro: (Ipsos-Ipec, AtlasIntel).
# Clubs missing from those 2025 surveys have no number.
FANS_BR = {
    "Corinthians": (11.9, 13.9), "Palmeiras": (6.5, 7.8), "Santos": (2.0, 3.1), "São Paulo": (6.4, 10.1), "Flamengo": (21.2, 20.6),
    "Fluminense": (0.9, 2.6), "Botafogo": (1.5, 3.6), "Vasco da Gama": (3.4, 6.0), "Cruzeiro": (2.3, 6.0), "Atlético Mineiro": (2.3, 3.6),
    "Grêmio": (3.0, 4.6), "Internacional": (1.7, 3.3), "Bahia": (2.2, 2.4), "Vitória": (0.8, 1.7), "Sport": (1.3, 2.4),
    "Fortaleza": (0.7, 1.0), "Athletico Paranaense": (0.5, None),
}
