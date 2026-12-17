"""Noms des colonnes des DataFrames
"""

# ---------------------------------------------------------------------------
# Clés communes 
# ---------------------------------------------------------------------------
GAME_ID = "GAME_ID"
PLAYER_ID = "PLAYER_ID"
TEAM_ID = "TEAM_ID"
PERIOD = "PERIOD"


# ---------------------------------------------------------------------------
# Saison.actions — play-by-play (endpoint playbyplayv2 de stats.nba.com)
# ---------------------------------------------------------------------------
EVENTNUM = "EVENTNUM"                      # numéro de l'action dans le match
EVENTMSGTYPE = "EVENTMSGTYPE"              # type d'action (voir codes plus bas)
EVENTMSGACTIONTYPE = "EVENTMSGACTIONTYPE"  # sous-type (type de tir, de faute…)
PCTIMESTRING = "PCTIMESTRING"              # temps restant dans la période, "MM:SS"
WCTIMESTRING = "WCTIMESTRING"              # heure réelle de l'action
HOMEDESCRIPTION = "HOMEDESCRIPTION"
VISITORDESCRIPTION = "VISITORDESCRIPTION"
NEUTRALDESCRIPTION = "NEUTRALDESCRIPTION"
SCORE = "SCORE"                            # "extérieur - domicile", rempli seulement quand le score change
SCOREMARGIN = "SCOREMARGIN"                # écart vu par l'équipe à domicile

# Jusqu'à 3 joueurs impliqués par action
PLAYER1_ID = "PLAYER1_ID"
PLAYER1_NAME = "PLAYER1_NAME"
PLAYER1_TEAM_ID = "PLAYER1_TEAM_ID"
PERSON1TYPE = "PERSON1TYPE"
PLAYER2_ID = "PLAYER2_ID"
PLAYER2_NAME = "PLAYER2_NAME"
PLAYER2_TEAM_ID = "PLAYER2_TEAM_ID"
PERSON2TYPE = "PERSON2TYPE"
PLAYER3_ID = "PLAYER3_ID"
PLAYER3_NAME = "PLAYER3_NAME"
PLAYER3_TEAM_ID = "PLAYER3_TEAM_ID"
PERSON3TYPE = "PERSON3TYPE"

# Valeurs de EVENTMSGTYPE
TIR_REUSSI = 1
TIR_RATE = 2
LANCER_FRANC = 3
REBOND = 4
BALLE_PERDUE = 5
FAUTE = 6
VIOLATION = 7
REMPLACEMENT = 8          # PLAYER1 sort, PLAYER2 entre
TEMPS_MORT = 9
ENTRE_DEUX = 10
EXPULSION = 11
DEBUT_PERIODE = 12
FIN_PERIODE = 13


# ---------------------------------------------------------------------------
# Saison.actions — joueurs sur le terrain (ajoutés par nba_on_court.players_on_court)
# ---------------------------------------------------------------------------
AWAY_PLAYERS = [f"AWAY_PLAYER{i}" for i in range(1, 6)]
HOME_PLAYERS = [f"HOME_PLAYER{i}" for i in range(1, 6)]
JOUEURS_TERRAIN = AWAY_PLAYERS + HOME_PLAYERS


# ---------------------------------------------------------------------------
# Saison.tirs — endpoint shotchartdetail de stats.nba.com
# (contient aussi GAME_ID, PLAYER_ID, TEAM_ID, PERIOD)
# ---------------------------------------------------------------------------
GAME_EVENT_ID = "GAME_EVENT_ID"            # correspond à EVENTNUM dans actions
PLAYER_NAME = "PLAYER_NAME"
TEAM_NAME = "TEAM_NAME"
MINUTES_REMAINING = "MINUTES_REMAINING"
SECONDS_REMAINING = "SECONDS_REMAINING"
ACTION_TYPE = "ACTION_TYPE"                # "Jump Shot", "Layup Shot"…
SHOT_TYPE = "SHOT_TYPE"                    # "2PT Field Goal" ou "3PT Field Goal"
SHOT_ZONE_BASIC = "SHOT_ZONE_BASIC"        # zone (valeurs plus bas)
SHOT_ZONE_AREA = "SHOT_ZONE_AREA"          # côté du terrain
SHOT_ZONE_RANGE = "SHOT_ZONE_RANGE"        # tranche de distance
SHOT_DISTANCE = "SHOT_DISTANCE"            # en pieds
LOC_X = "LOC_X"                            # coordonnées en dixièmes de pied, panier en (0, 0)
LOC_Y = "LOC_Y"
SHOT_MADE_FLAG = "SHOT_MADE_FLAG"          # 1 réussi, 0 raté
HTM = "HTM"                                # abréviation équipe à domicile
VTM = "VTM"                                # abréviation équipe à l'extérieur

# Valeurs de SHOT_ZONE_BASIC
ZONE_LF = "Lancers francs"
ZONE_RAQUETTE = "Dans la raquette"
ZONE_MI_DISTANCE_GAUCHE = "Mi-distance gauche"
ZONE_MI_DISTANCE_DROIT = "Mi-distance droite"
ZONE_COIN_GAUCHE = "Coin gauche"
ZONE_COIN_DROIT = "Coin droit"
ZONE_ARC_3 = "Face au cercle"
ZONE_ARC_3_GAUCHE = "A 90° gauche du cercle"
ZONE_ARC_3_DROIT = "A 90° droit du cercle"
ZONE_FOND_TERRAIN = "Fond du terrain"
ZONES = [ZONE_LF, ZONE_RAQUETTE, ZONE_MI_DISTANCE_GAUCHE, ZONE_MI_DISTANCE_DROIT,
         ZONE_COIN_GAUCHE, ZONE_COIN_DROIT, ZONE_ARC_3, ZONE_ARC_3_GAUCHE, ZONE_ARC_3_DROIT, ZONE_FOND_TERRAIN]


# ---------------------------------------------------------------------------
# Saison.possessions — construit par nous (à valider ensemble)
# ---------------------------------------------------------------------------
POSS_ID = "POSS_ID"              # numéro de la possession dans le match
POSS_TEAM_ID = "POSS_TEAM_ID"    # équipe qui a le ballon
POSS_DEBUT = "POSS_DEBUT"        # EVENTNUM de la première action
POSS_FIN = "POSS_FIN"            # EVENTNUM de la dernière action
POSS_DUREE = "POSS_DUREE"        # en secondes
POSS_POINTS = "POSS_POINTS"      # points marqués sur la possession
POSS_FIN_TYPE = "POSS_FIN_TYPE"  # "tir", "balle_perdue", "lancers", "fin_periode"