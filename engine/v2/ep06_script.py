IPA={}
PH={"Taino":"tɑːˈiːnoʊ","canoa":"kɑnˈoʊɑ","hamaca":"ɑmˈɑkɑ","huracan":"hʊɹɑkˈɑn","barbacoa":"bˌɑɹbɑkˈoʊɑ","tabaco":"tɑbˈɑkoʊ"}
# "|" = short pause inside a line (tts_kokoro.py); spoken respellings only (never on screen)
L=[
("h1","You probably speak [Taino] words every day."),
("h2","Hurricane; | canoe; | hammock; | barbecue; | tobacco."),
("h3","If you know one of these words... | then you do."),
("a1","The [Taino] lived on the big Caribbean islands, | from Cuba to Puerto Rico."),
("a2","They were the first people Columbus met, | in the Bahamas, in October fourteen ninety-two."),
("w1","Two weeks later, he wrote down one of their words: | [canoa], | a boat carved from one tree trunk."),
("w2","It soon became the first American word | in a Spanish dictionary."),
("w3","Hammock comes from [hamaca], | their cotton nets for sleeping."),
("w4","Hurricane comes from [huracan], | their god of storms."),
("w5","Barbecue comes from [barbacoa], | a raised frame of wooden sticks."),
("w6","And tobacco may come from [tabaco], | a tube they used to breathe in smoke."),
("c2","But the Spanish forced them to work in gold mines and fields."),
("c3","Within about thirty years, most of the [Taino] had died, | from new diseases and forced labor."),
("c4","For centuries, books said they were extinct."),
("c5","Then, in 2018, scientists read the DNA | of a tooth over a thousand years old, | from a cave in the Bahamas."),
("c6","It proved those books wrong."),
("c7","Living Puerto Ricans still carry [Taino] ancestry."),
("o1","The people survived, | and so did their words."),
("o2","Which of these words surprised you most?"),
("o3","Like and follow, for more stories like this."),
]
PAUSE={"h2":0.2,"a1":0.6,"w1":0.4,"w3":0.3,"c2":0.4,"c4":0.4,"c5":0.5,"c6":0.9,"o1":0.6,"o2":1.0,"o3":2.3,"a2":0.8,"c7":0.8}
SPD={"h2":0.9}
MARKS_ONLY=True  # one take per line, "|" marks timing only (no added silence)
PIPE={}  # was: {"h2":0.35,"w1":0.35,"w3":0.3,"w4":0.3,"w5":0.3,"w6":0.3,"c5":0.3}
