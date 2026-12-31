#!/usr/bin/env python3
"""Draws the terminal greeting's Jolly Rogers as half-block text, one .txt per crew.
Each letter is a pixel. Rows of 11 are the left half and get mirrored; rows of 22 are used as they are.
Add a crew to CREWS and run this file; new terminals pick from every .txt here."""
import os, sys

COLORS = {"W": "cdd6f4", "w": "9399b2", "K": "11111b", "Y": "f9e2af", "h": "d9b77a", "R": "f38ba8", "B": "89b4fa", "T": "cdd6f4", "O": "fab387", "P": "f5c2e7", "M": "cba6f7", "S": "89dceb", "D": "d2566e",
          "G": "a6adc8", "g": "7f849c", "C": "f5e6c0", "N": "5a7fd0", "E": "a6e3a1"}
WIDTH, HEIGHT = 22, 22

CREWS = {
"straw-hat": """
.ww........
www....YYYY
.www.YYYYYY
...wYYYYYYY
....YYYYYYY
....DDDDDDD
..YYYYYYYYY
.YYYWWWWWWW
....WKKKWWW
....KKKKKWW
....KKKKKWW
....WKKKWWK
....WWWWWWK
.....WWWWWW
...w.KKKKKK
..ww.KWWKWW
www..KKKKKK
www..KWWKWW
.ww..KKKKKK
......WWWWW
......WWWWW
.......WWWW
""",
"heart": """
........YYY
..........Y
.......YYYY
.Y...YYY...
.YY.YY.....
YYYYY......
Y..Y..YY...
..YY.YYYY..
..Y..YYYY..
..Y...YY..Y
..Y........
..YYYYYYYYY
..Y...Y..Y.
..Y...Y..Y.
..YY..Y..Y.
Y..Y..Y..Y.
YYYYY.Y..Y.
.YY.YYY..Y.
.Y...YYYYY.
.......YYYY
..........Y
........YYY
""",
"whitebeard": """
........GG.
........GGG
.........GG
.........GG
......GGGGG
.....GGGGGG
W....GGGGGG
WW...KKGGGG
.WW..GKKKGG
.WWWWGGGGGK
GG.WWWWWWWW
GGG.WWWWWWW
GGGGGKWWWWW
GG...GKKKKK
.....GKWWKW
......GKKKK
......GGGGG
......GGGGG
.........GG
.........GG
........GGG
........GG.
""",
"roger": """
..ww.......
..www......
....ww.....
.....wWWWWW
.....WWWWWW
....WWWWWWW
....WWKKWWW
....WKKKKWW
....WKKKKWW
.....WKKWWK
.WWW..WWWWK
WWWWW.KKKKK
WWKWWKWWWWW
WKWKWWWWWWW
WKWWWWWWKKK
WWKKWWKKWWK
.WWWW..KKKK
.......KWWK
...ww..KKKK
..www..WWWW
..ww...WWWW
........WWW
""",
"red-hair": """
G..........
GG.........
GGg...WWWWW
GGggWWWWWWW
.GGgWWWWWWW
..GGWWWWWWW
...GWWWWWWW
....WKKKWWW
....KKKKKWW
....KKKKKWW
....WKKKWWK
.....WWWWKW
.....WWWWWW
..Y..WKKKKK
.YYGGWKWWKW
.YYgGWKKKKK
...YYWKWWKW
.DDYYWKKKKK
YDD...WWWWW
YY....WWWWW
...........
...........
""",
"buggy": """
.ww........
www........
.www...WWWW
...wwWWWWWW
....WWKWWWW
...WWWKWWWW
...WWKKKWWW
...WKKKKKWW
...WKKKKKWW
...WWKKKWDD
...WWKWDDDD
...WWKWDDDD
....WKWDDDD
....WWWWDDD
...w.WWWWWW
..ww.KKKKKK
www..KWWKWW
www..KKKKKK
.ww..KWWKWW
.....KKKKKK
......WWWWW
.......WWWW
""",
"blackbeard": """
........ww.
........www
.ww......ww
www......ww
..ww...WWWW
...wwKWWWWW
..WWWKWWWWW
.WWWWKWWWWW
wWWWWKWKWWW
wWWWKKWKKKW
wWKKKKWWWWK
.WWWW.WWWWW
.KWWW..WKWK
.WKWK..WKWK
.WKWK....ww
...ww....ww
..ww.....ww
www......ww
.ww......ww
........www
........ww.
...........
""",
"ace": """
..........D
.........DD
........DDD
.......DDDY
......DDDYY
.WW..DDYDYY
WWW.DDDYYYY
.WWWDDSSSYY
..DWWSBBBSY
..DDWSBBBSY
.OOOOOOOOOO
.DDDWWWWWWW
DDDDWWKKWWW
DDDDWKKKKWW
DDDDDWKKWWK
DDDDDDWWWWW
DDDDWWKKKKK
DDDWWDKWWKW
.WWWDDKWWKW
WWWDDDDWWWW
.WW.....DDD
.......DDDD
""",
"big-mom": """
.CCCCC................
CCKKKCC..........SBBNN
CKCKKCC..OOOO...SBBNN.
CKCCKCC.OMMMMO.SBBNN..
CCKKCCOOMMMMMMOOBNN...
.CCCOOOMMMMMMMMOOO....
..CPPPMMMMMMMMMMPPP.E.
...PPPWWWWWWWWWWPPPEEE
..PPPPWKKWWWWKKWPPPEEE
..PPPPWKKWWWWKKWPPPEEE
..PPPPWWWWKKWWWWPPPEEE
..PPDDWWDDWWDDWWDDPEOE
..PPPDDDDDDDDDDDDPP.O.
..PPDKWWKWWWWKWWKDP.O.
..PPDDKWWKWWKWWKDDPww.
SSSPPDDDDDDDDDDDDPPwww
S.SSPPDDDDDDDDDDPPww.w
SS.SSPPWWWWWWWWPPww.ww
.SSSBBPPWWWWWWPP.wwww.
..SBBNNPPPPPPPP...ww..
........PPPPPP........
......................
""",
}

def grid(name):
    rows = [r + r[::-1] if len(r) == WIDTH // 2 else r for r in CREWS[name].split()]
    if name == "red-hair":                       # Shanks's scar: two stripes across one eye only
        for y, xs in {2: (7, 8, 10, 11), 3: (8, 9, 11, 12), 4: (9, 10, 12, 13), 5: (10, 11, 13, 14), 6: (11, 12, 14, 15), 10: (16, 17), 11: (15, 16)}.items():
            for x in xs:
                rows[y] = rows[y][:x] + "D" + rows[y][x + 1:]
    assert len(rows) == HEIGHT and all(len(r) == WIDTH for r in rows), (name, len(rows), {len(r) for r in rows})
    return rows

def paint(rows):
    rgb = lambda layer, p: f"\x1b[{layer};2;" + ";".join(str(int(COLORS[p][i:i + 2], 16)) for i in (0, 2, 4)) + "m"
    for top, low in zip(rows[::2], rows[1::2]):
        line = ""
        for a, b in zip(top, low):
            line += ("\x1b[0m " if a == b == "." else "\x1b[0m" + rgb(38, a) + "\u2580" if b == "." else
                     "\x1b[0m" + rgb(38, b) + "\u2584" if a == "." else rgb(38, a) + rgb(48, b) + "\u2580")
        yield line + "\x1b[0m"

if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    for name in CREWS:
        with open(f"{here}/{name}.txt", "w") as f:
            f.write("\n".join(paint(grid(name))) + "\n")
    print(len(CREWS), "drawn")
