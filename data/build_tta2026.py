"""Build the 2026 Topps Turbo Attax F1 checklist as JSON (transcribed from the printed binder checklist)."""
import json, sys

NOR, PIA, RUS, ANT, VER, HAD = "Lando Norris", "Oscar Piastri", "George Russell", "Kimi Antonelli", "Max Verstappen", "Isack Hadjar"
LEC, HAM, ALB, SAI, LAW, LIN = "Charles Leclerc", "Lewis Hamilton", "Alex Albon", "Carlos Sainz", "Liam Lawson", "Arvid Lindblad"
ALO, STR, BEA, OCO, HUL, BOR = "Fernando Alonso", "Lance Stroll", "Oliver Bearman", "Esteban Ocon", "Nico Hulkenberg", "Gabriel Bortoleto"
GAS, COL, PER, BOT = "Pierre Gasly", "Franco Colapinto", "Sergio Perez", "Valtteri Bottas"
GRID22 = [NOR, PIA, RUS, ANT, VER, HAD, LEC, HAM, ALB, SAI, LAW, LIN, ALO, STR, BEA, OCO, HUL, BOR, GAS, COL, PER, BOT]

cards = []
def add(n, name, s, d=None):
    c = {"n": str(n), "name": name, "s": s}
    if d: c["d"] = d
    cards.append(c)

def run(start, names, s, details=None):
    for i, nm in enumerate(names):
        add(start + i, nm, s, details[i] if details else None)

teams = [
    ("McLaren", "Andrea Stella", NOR, PIA),
    ("Mercedes", "Toto Wolff", RUS, ANT),
    ("Red Bull Racing", "Laurent Mekies", VER, HAD),
    ("Ferrari", "Frédéric Vasseur", LEC, HAM),
    ("Williams", "James Vowles", ALB, SAI),
    ("Racing Bulls", "Alan Permane", LAW, LIN),
    ("Aston Martin", "Adrian Newey", ALO, STR),
    ("Haas", "Ayao Komatsu", BEA, OCO),
    ("Audi", "Mattia Binotto", HUL, BOR),
    ("Alpine", "Steve Nielsen", GAS, COL),
    ("Cadillac", "Graeme Lowdon", PER, BOT),
]
n = 1
for team, boss, d1, d2 in teams:
    s = "Team · " + team
    run(n, ["Team Logo", boss, f"{d1} & {d2}", d1, d1, d1, d2, d2, d2], s)
    n += 9
assert n == 100

epic = [(HAM,"China","22.03.2025"),(ANT,"USA (Miami)","02.05.2025"),(VER,"Emilia-Romagna","18.05.2025"),(RUS,"Canada","15.06.2025"),
        (ANT,"Canada","15.06.2025"),(NOR,"Great Britain","06.07.2025"),(HUL,"Great Britain","06.07.2025"),(PIA,"Belgium","27.07.2025"),
        (LEC,"Hungary","02.08.2025"),(NOR,"Hungary","03.08.2025"),(HAD,"Netherlands","31.08.2025"),(VER,"Italy","07.09.2025"),
        (SAI,"Azerbaijan","21.09.2025"),(LAW,"Azerbaijan","21.09.2025"),(BEA,"Mexico","26.10.2025"),(ANT,"Brazil","09.11.2025"),
        (SAI,"Qatar","30.11.2025"),(NOR,"UAE (Abu Dhabi)","07.12.2025")]
run(100, [e[0] for e in epic], "Epic Moments", [f"{e[1]} · {e[2]}" for e in epic])
run(118, [PIA, RUS, ANT, LEC, ALB, SAI, LAW, LIN, ALO, STR, BEA, OCO, HUL, BOR, GAS, COL, PER, BOT], "Speed Silhouettes")
run(136, ["Sir Stirling Moss", "Sir Jack Brabham", "Graham Hill", "Sir Jackie Stewart", "Emerson Fittipaldi", "Jody Scheckter",
          "Riccardo Patrese", "Nigel Mansell", "Alain Prost", "Mika Häkkinen", "Michael Schumacher", "Damon Hill",
          "Rubens Barrichello", "Kimi Räikkönen", "Mark Webber"], "Legends of the Grid")
run(151, [VER, RUS, NOR, PIA, HAM, ANT], "Sprint Superstars")
run(157, [ALO, HAM, PER, HUL, BOT, VER, SAI, STR, OCO, GAS, LEC, NOR, RUS, ALB, PIA, LAW, BEA, COL, ANT, BOR, HAD, "Rubens Barrichello"], "Drivercore")
run(179, [PIA, HAD, BEA, BOR, COL], "Night Shift")
cars = [(NOR,"McLaren MCL40"),(VER,"Red Bull RB22"),(PIA,"McLaren MCL40"),(RUS,"Mercedes W17"),(LEC,"Ferrari SF-26"),(HAM,"Ferrari SF-26"),
        (ANT,"Mercedes W17"),(ALB,"Williams FW48"),(SAI,"Williams FW48"),(ALO,"Aston Martin AMR26"),(HUL,"Audi R26"),(HAD,"Red Bull RB22"),
        (BEA,"Haas VF-26"),(LAW,"VCARB 03"),(OCO,"Haas VF-26"),(STR,"Aston Martin AMR26"),(GAS,"Alpine A526"),(BOR,"Audi R26"),
        (COL,"Alpine A526"),(PER,"Cadillac MAC-26"),(BOT,"Cadillac MAC-26"),(LIN,"VCARB 03")]
run(184, [c[0] for c in cars], "2026 F1 Car", [c[1] for c in cars])
run(206, GRID22, "La Monumental")
run(228, GRID22, "Turbo Attax Legacy")
run(250, [NOR, "Leonardo Fornaroli", "Rafael Câmara"], "Champions")
add(253, "Richard Verschoor", "10 Years of F2 · Most Race Starts")
run(254, ["Joshua Dürksen", "Colton Herta", "Nikola Tsolov", "Dino Beganovic", "Gabriele Minì", "Mari Boya", "Alexander Dunne",
          "Kush Maini", "Emerson Fittipaldi", "Nico Varrone"], "F2 One to Watch")
add(264, "2026 F1 Car", "Technical Drawing")
run(265, GRID22 + ["Sir Jackie Stewart", "Mika Häkkinen"], "Signature Style")
run(289, ["Sir Stirling Moss", "Graham Hill", "Alain Prost", "Rubens Barrichello", "Lando Norris (101)", RUS, VER, SAI, BEA], "100 Club")
run(298, ["Nigel Mansell", "Damon Hill", "Kimi Räikkönen", PIA, HAM, ALB, ALO, OCO, PER], "Black Edge")
run(307, [NOR, RUS, HAD, LEC, SAI, LIN, HUL, GAS, BOT], "Diamond Infinity")
run(316, GRID22 + ["Sir Stirling Moss", "Michael Schumacher", "Mark Webber"], "Turbo Chrome")
add(341, HAM, "The Winning Formula")
add(342, "Agent, Slow Pit Stop, Fast Pit Stop & Overtake Block", "Strategy Card", "Starter packs only")
run(343, [NOR, RUS, VER, LEC, ALB, LAW, ALO, BEA, HUL, GAS, BOT], "F1 Gold")
assert cards[-1]["n"] == "353"

for i, nm in enumerate([PIA, RUS, HAD, HAM, SAI, LAW, ALO, OCO, HUL, COL, BOT], 1):
    add(f"GU{i}", nm, "Mega Tin Exclusives", "Guardians of the Grid")
for i, nm in enumerate([NOR, ANT, VER, LEC, ALB, LIN, STR, BEA, BOR, GAS, PER], 1):
    add(f"SUN{i}", nm, "Mega Tin Exclusives", "Sunshine State")
for i, nm in enumerate([HAM, VER, ALO, NOR, "Sir Jack Brabham", "Sir Jackie Stewart", "Jody Scheckter", "Michael Schumacher"], 1):
    add(f"GG{i}", nm, "Super Tin Exclusives", "Greats of the Grid")
for code, nm in [("NOR",NOR),("VER",VER),("HAM",HAM),("ALO",ALO),("STE","Sir Jackie Stewart"),("MAN","Nigel Mansell"),
                 ("HAK","Mika Häkkinen"),("RAI","Kimi Räikkönen"),("PRO","Alain Prost"),("MSC","Michael Schumacher")]:
    add(f"MR-{code}", nm, "Manufactured Relics", "Tins only")
le = [(PIA,"Papaya · Starter pack"),(SAI,"Chilli · Starter pack"),(VER,"Orange"),(HAM,"Golden Glory"),(NOR,"Golden Glory"),(LEC,"Hot Red")] + \
     [(nm,"Diamond") for nm in [RUS, HAD, PER, LIN, BOR, ANT, ALO, LAW, ALB, HUL, BEA, BOT]]
for i, (nm, d) in enumerate(le, 1):
    add(f"LE{i}", nm, "Limited Editions", d)
add("BG1", OCO, "Limited Editions", "Black Gold · topps.com exclusive")
add("BG2", COL, "Limited Editions", "Black Gold · topps.com exclusive")

nums = [c["n"] for c in cards]
assert len(nums) == len(set(nums)), "duplicate numbers"
json.dump(cards, sys.stdout, ensure_ascii=False)
print(f"\n{len(cards)} cards", file=sys.stderr)
