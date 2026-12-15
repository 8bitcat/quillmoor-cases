# -*- coding: utf-8 -*-
"""C3 (1.1 Marknaden): foremal 24x24. Samma rit-motor och teckenforklaring som C1 (tools/pix/c1/pal.py).
Ett tecken = en pixel. '.' genomskinligt, '_' genomskinligt utan kontur, tecken i OPTS[..]['free'] = los pixel utan kontur.
"""
ITEMS = {}
OPTS = {}

FOUND = 'scales puppet honey_jar crystal_ball carpet spice_box cashbox weights'.split()
TRACES = ('tallow_drip glue_pot spice_dust paint_smear playing_card token string_cut ledger apple_core '
          'paper_lantern tent_peg umbrella_rib').split()
CURIOS = ('curio_marble curio_soldier curio_thimble curio_dice curio_top curio_whistle curio_snowglobe '
          'curio_coin').split()
ORDER = FOUND + TRACES + CURIOS

# ---------------------------------------------------------------- forsvunna saker och fynd

# massingsvag som vager snett (foljetongen: vagarna som ljuger)
ITEMS['scales'] = """
..........yy
.........yYgG
..........gG.yggggG
........yYgggG....g
...yggggG.gG.....g_G
...g......gG....g___G
..g_G.....gG...g_____G
.g_u_G....gG...yYgggGG
g_vut_G...gG....gGGGh.
yYgggGG...gG
.gGGGh....gG
..........gG
.........ygGG
.......yYgggGGh
......yggggGGGGh
......hGGGGGGhhh
"""

ITEMS['puppet'] = """
.......Aa.......
.AAAAAAAaaaaaab.
.~.....ab.....~.
.~......~.....~.
.~.....oO.....~.
.~....oOOx....~.
.~...oXOOOx...~.
.~....HHHj....~.
.~...HHHHjj...~.
.~...H1HH1j...~.
.~...HHXHjj...~.
.~....jjjJ....~.
.Hj..eeyeef..Hj.
.jAaeEeeyeffAaj.
.....eEeyeef....
.....eeeeeff....
.....lllkkkK....
.....lk..kK.....
.....lk..kK.....
....ccc..ccd....
"""
OPTS['puppet'] = {'free': {'~': 'v'}}

ITEMS['honey_jar'] = """
....ooooOO....
..ooWooooWOO..
.oooooWooooOx.
.oWooooooWoOx.
..PpppppppqR..
.oOxoOxoOxoOx.
..LygggggGGl..
.LWyggggggGGl.
.LWygggggggGl.
.LyPPPPPPPgGl.
.LyPPPgGPPgGl.
.LyPPgGGhPGGl.
.LyPPPPPPPGGl.
.LyggggggGGhl.
.lgggggGGGGhl.
..lGGGGGGhhk..
...kkkkkkkk...
"""

ITEMS['crystal_ball'] = """
.....LLLLLL.....
...LLLLLLLLll...
..LLWWLLLLLLll..
.LLWWLLLLLMLlll.
.LWWLLLLLMMMllk.
LLWLLLLLMMmMMllk
LLLLLLLMMmmMLllk
LLLLLMMMmmMMLlkk
LLLLMMmmMMLLllkk
lLLLLMMMLLLLlkkk
.lLLLLLLLLWlkkk.
.llLLLLLLllkkkK.
..lllllllkkkkK..
..yYgggggggGGh..
...hGGGGGGGGh...
.....ygGGh......
....yYggGGh.....
..yYgggggGGGh...
..hGGGGGGGhhh...
"""

ITEMS['carpet'] = """
..OOO.ooooooooooooo..
.OqqqOoyyooooooooyyoo
OqOOOqOygooEooEooygoO
OqOqqOqygoEeEEeEoygoO
OqOqOOqyGOeFeeFeOyGOO
OqOOOqOyGOOeOOeOOyGOx
.OqqqOxGGOOOOOOOOGGxx
..OOO.xxxxxxxxxxxxxx.
......P.P.P.P.P.P.P..
......p.p.p.p.p.p.p..
"""

ITEMS['spice_box'] = """
..AAAAAAAAAAAAAAAA..
..AaaaaaaaaaaaaaaAb.
..AabbbbgGbbbbbbaAb.
..AaaaaaaaaaaaaaaAb.
.AAAAAAAAAAAAAAAAAAb
.AyYgAOoOAQQDANNnAab
.AyggAoOxAQDDANnnAab
.AAAAAAAAAAAAAAAAAab
.AaUUAYWyAxOxAgQGAab
.AUUcAyyGAOxxAQGGAab
.AAAAAAAAAAAAAAAAAbb
.abbbbbbbbbbbbbbbbbc
.abbbbbbbgGbbbbbbbbc
.bcccccccccccccccccc
"""

ITEMS['cashbox'] = """
......vvvvvv......
.....v......u.....
..EEeeeveeeeueee..
.EEeeeeeeeeeeeeef.
EeeeeeeeeeeeeeeefF
yYgggggggggggggGGh
eeeeeeeeeeeeeeeffF
eEeeeeeyggGeeeeffF
eEeeeeeg11GeeeeffF
eeeeeeeyg1GfeeeffF
eeeeeeeeGGGfeefffF
effffffffffffffffF
.FFFFFFFFFFFFFFFF.
"""

ITEMS['weights'] = """
..yggG
...gG....ygG
..yggG....G
.yYgggG..ygG...gG
.yYgggG.yYggG.yYgG.yg.
.ygggGG.yYggG.yggG.gG.
AygggGhAygggGAygGGAgGA
AhGGGGhnhGGGhnhGGhnhhb
AnnnnnnnnnnnnnnnnnnnFb
AAAAAAAAAAAAAAAAAAAAAb
abbbbbbbbbbbbbbbbbbbbc
.cccccccccccccccccccc.
"""

# ---------------------------------------------------------------- spar

# gul talg: en hog droppe som stelnat i en rannil, med en rad sma droppar (wax_drip ar en platt graddvit plutt)
ITEMS['tallow_drip'] = """
......y.........
......Yy........
......Yy........
.....yYy........
.....YYyq.......
....yYYyyq......
....YWYYyq......
....YWYYyyq.....
....YYYYyyq.....
.....YYyyq...y..
..yyYYYyyyqyyYy.
.yYYYyyyyyyqqyq.
yYYyyyyyyyqqq...
.yyyyyqqqqq.....
"""

ITEMS['glue_pot'] = """
...........AA.
..........Aab.
.........Aab..
........Aab...
.......Aab....
..tuuugGbut...
.tPPPPgGPPuts.
tuPPppppppqtss
tuuuuuuuuuttss
.tPuttttttss..
tuPPuttttsss..
tuvPputtttsss.
tuvuPtttttsss.
tuuutPttsssss.
.ttttttssss1..
..ssssssss1...
"""

# gulrod kryddhog: spetsig kon i saffran och paprika (soil ar brun och platt, rosin_dust ar guldklumpar)
ITEMS['spice_dust'] = """
.........g..........
........gQQ.....*...
.......gQQQD........
......gyQQQDD.......
.....gQQQoQDD...QQ..
....gyQQQQQDDD.QQDO.
...gQQQoQQQoDDO.DO..
..gQQQQQQQDDDDOO....
.gQQoQQQQQDDoDDOO.*.
.QQQQQQDDDDDDDOOOx..
..DDDDDDDOOOOOxxx...
*........*..........
"""
OPTS['spice_dust'] = {'free': {'*': 'Q'}}

# rod farg: ett penseldrag med strimmiga andar och rinnande droppar (juice_stain ar en lila rund plask)
ITEMS['paint_smear'] = """
.oo.................
oXXoo...........oo..
oXWoooo.......ooo.oo
ooXXooooo..oooooo...
.oooXXXoooooooOO.oo.
..OOoooXXXXoOOO.....
...OOOOOOOOOOx......
....xOxOOOxOx.......
....x.x.O..x........
........O...........
........x...........
"""

ITEMS['playing_card'] = """
.WWWWWWWWWWW.
WWOWWWWWWWWWV
WOOOWWWWWWWWV
WWOWWWWWWWWWV
WWWWWWWWWWWWV
WWWWWWoWWWWWV
WWWWWoOOWWWWV
WWWWoOOOOWWWV
WWWoOOOOOxWWV
WWWWOOOOxWWWV
WWWWWOOxWWWWV
WWWWWWxWWWWWV
WWWWWWWWWWWWV
WWWWWWWWWOWWV
WWWWWWWWOOOWV
WWWWWWWWWOWWV
VVVVVVVVVVVVv
.vvvvvvvvvvv.
"""

# marknadspollett: attkantig massing med fyrkantigt hal (coin ar rund med stjarna)
ITEMS['token'] = """
...yyyyyy...
..yYYYyygg..
.yYyyyyyygG.
yYyyGGGGyygG
yYyyG..gyygG
yyyyG..gyygG
yyyyGgggyygG
ygyyyyyyygGG
hGgyyyyygGGh
.hGgggggGGh.
..hGGGGGGh..
...hhhhhh...
"""

ITEMS['string_cut'] = """
.......Aa........
AAAAAAAAaAAAAAAAa
abbbbbbbbbbbbbbbc
.W....W....W....W
.W....W....W....W
.W....W.....W...W
.W.....W....W...W
..W....W....W..W.
..W....W...W...V.
..W...W....W.....
.W....W....V.....
.W....V..........
.W...............
..V..............
"""

ITEMS['ledger'] = """
.xOOOOOOOOOOOOO..
xxgoooOOOOeeOgOP.
xxOoOOOOOOeeOOOPp
xxOOPPPPPOEeOOOPp
xxOOPRRRPOeeOOOpp
xxOOPPPPPOeeOOOPp
xxOOPRRPPOeeOOOPp
xxOOPPPPPOeeOOOpp
xxOOOOOOOOeeOOOPp
xxOOOOOOOOEeOOOPp
xxOOOOOOOOeeOOOpp
xxgOOOOOOOeeOgxPp
xxxxxxxxxxffxxxPp
.xPPPPPPPPffPPPpq
..qqqqqqqqfFqqqq.
..........eF.....
..........e.F....
"""

ITEMS['apple_core'] = """
.....b....
....bb.N..
..oOObNNn.
.oXoOOOOOx
.oOOOOOOxx
..PWPPPpp.
...PPPpp..
...PPcpp..
...PcPpp..
...PPPpp..
..PPPPPpp.
.oOOOOOOxx
.OOOOOOxxx
..OOOxxx..
"""

ITEMS['paper_lantern'] = """
.....uu.....
.....u......
....hGGh....
...ooooOO...
.ooyyyooOOx.
.oyYYyyoOOx.
OOOOOOOOOOxx
ooyYYYyooOOx
ooyYWYyooOOx
ooyYYYyooOOx
OOOOOOOOOOxx
.oyyYyyoOOx.
.ooyyyoOOxx.
...OOOOxx...
....hGGh....
.....gG.....
....gygG....
....g.gG....
"""

ITEMS['tent_peg'] = """
...........AAa..
..........AAaab.
.........AAaabb.
........PPpaab..
.......APPpqb...
......AAaPPpq...
.....AAaab.Ppq..
....AAaab..Ppq..
...AAaab...Ppq..
..AAaab....PPpq.
.AAaab......Ppqq
.Aaab.......pq.q
Aab.........q...
ab..............
"""

ITEMS['umbrella_rib'] = """
.................vw.
...............vvO..
.............vvoOO..
...........vvoooOx..
.........vvoooOOx...
.......vvoooooOOx...
.....vvooooooOOx....
...vvoooooooOOOx....
gGvoooooooOOOOOx....
gGvvvvvooOOOOOOOx...
......vvvvvvOOOOxx..
............vvvvvvx.
..................vw
"""

# ---------------------------------------------------------------- kuriosa (sma skatter, en glansdager var)

ITEMS['curio_marble'] = """
...LLLLL...
..LWWLLLll.
.LWWLyoLLll
LLWLygoOLlk
LLLLyGoOLlk
LLLygoOLLlk
lLLygOOLLkk
lLLLyoLLlkk
.llLLLLlkk.
..llllkkk..
"""

ITEMS['curio_soldier'] = """
...oO....
..2oO3...
..3W23..u
..3223..u
..ygG3..u
..HHj...u
..H1j...u
..jjJ...u
.oOOOx..u
oOyOOxx.u
oOOyOxHju
oOyOOx..a
.WWWWV..a
.lllkk..a
.ll.kk..b
.ll.kk...
.ll.kk...
.22.22...
uvWvvuut.
.ttttttt.
"""

ITEMS['curio_thimble'] = """
...wwwww...
..wWWvvvu..
..WWvuvuut.
..wWuvuvut.
.wwvvuvuut.
.wWuvuvuvtt
.wvvuvuvutt
.wWvvvvuuts
yYggggggGGh
wwvvvvvuutt
.ttttttsss.
"""

ITEMS['curio_dice'] = """
..WWWWWWW..........
.WW1WWW1p..........
WWWWWWWpp...WWWWWWW
PPPPPPPpq..WWWOWWWp
P1PPP1Ppq.WWWWWWWpp
PPPPPPPpq.PPPPPPPpq
PPP1PPPpq.P1PPPPPpq
PPPPPPPpq.PPPPPPPpq
P1PPP1Pqq.PPP1PPPpq
PPPPPPPq..PPPPPPPpq
..........PPPPP1Pqq
..........PPPPPPPq.
"""

ITEMS['curio_top'] = """
.....Aa.....
.....Aa.....
....AAab....
...oooOOx...
.ooXooOOOxx.
oooWoooOOOxx
yyyYyyyggggG
eeEeeeeeffff
.eEeeeeefff.
..oooOOOxx..
...ooOOxx...
....oOOx....
.....vu.....
.....vu.....
.....u......
"""

ITEMS['curio_whistle'] = """
............gg..
...........g..G.
......wwwwwwgG..
wwwwwwWWvvvvvu..
wWWvvw1111vvvuu.
uuuuuvvvvvvvvuut
.....vvWvvvvuutt
.....uvvvvvuuttt
......uuuuuttt..
.......tttt.....
"""

ITEMS['curio_snowglobe'] = """
...LLLLLL...
..LWWLLLLl..
.LWWLLLWLLl.
.LWLLLNLLLl.
LLLLLNNLLWLl
LLWLLNnNLLLl
LLLLNNNnLLLl
LLLNNNnnnLLl
LLWWWWbWWWLl
.WWWWWWWWVV.
.oOOOOOOOxx.
oOOyggGOOOxx
oOOOOOOOOxxx
.xxxxxxxxxx.
"""

# lyckomynt: runt silvermynt med fyrkantigt hal och rod knuten trad (token ar attkantig massing)
ITEMS['curio_coin'] = """
..oO....Oo...
.o..O..O..x..
..oOOOOOxx...
....wwOxww...
..wwWWOxwwv..
.wWWwwOxwwvu.
.wWwww11wwvu.
wwWwww11wwvvu
wwwwwwwwwwvvu
.wwwwwwwwvvu.
.vwwwwwwvvuu.
..vvvvvvuut..
....uutt.....
"""
