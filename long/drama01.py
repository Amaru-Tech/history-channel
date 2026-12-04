"""Dramatic first-person narration for long episode 1 (ElevenLabs v4 with audio tags).
SCRIPT[scene] = list of (spoken_with_tags, caption). Same number of lines per scene as fpsep01.STORY.
REORDER[scene] = new order of the old lines (so the HUD events follow their line)."""

REORDER = {8: [0, 1, 2, 4, 3], 27: [0, 1, 2], 29: [0, 1, 2, 3, 4]}

SCRIPT = {
0: [
 ("[slowly] My name... is Christopher Columbus. [pause] You think you know my story. [scoffs] You don't.", "My name is Christopher Columbus. You think you know my story. You don't."),
 ("[warmly] I was born in Genoa, the son of a wool weaver. [pause] And I went to sea... as a boy.", "I was born in Genoa, the son of a wool weaver. I went to sea as a boy."),
 ("[intense] I crossed an ocean. I found a world. I governed it. [pause] [bitterly] And I came home... in chains.", "I crossed an ocean. I found a world. I governed it. And I came home in chains."),
 ("[dramatically] This time, you will see it through my eyes. [pause] [game announcer] Campaign: The New World. [pause] Player one... Christopher Columbus.", "This time, you will see it through my eyes. Campaign: The New World. Player one: Christopher Columbus."),
],
1: [
 ("[frustrated] For years, kings laughed at me. [pause] Sail west, I told them, and you will reach Asia.", "For years, kings laughed at me. Sail west, I told them, and you will reach Asia."),
 ("[sighs] Six years. Six years I waited at the Spanish court, following the queen from city to city.", "Six years I waited at the Spanish court, following the queen from city to city."),
 ("[thoughtful] My plan rested on old books... on Marco Polo... and on one mistake about the size of the Earth.", "My plan rested on old books, on Marco Polo, and on one mistake about the size of the Earth."),
 ("[confident] My math was simple. [pause] Japan was only four thousand kilometers away.", "My math was simple. Japan was only 4,000 km away."),
 ("[pause] [quietly] My math was wrong. [pause] The real distance was closer to twenty thousand. [whispers] With a whole continent in between.", "My math was wrong. The real distance was closer to 20,000 km. With a whole continent in between."),
 ("[bitterly] Portugal said no. Spain's experts said no. [pause] [rising excitement] Then, in January fourteen ninety-two, Spain took Granada. And at last... the queen had time for me.", "Portugal said no. Spain's experts said no. Then, in January 1492, Spain took Granada. And at last, the queen had time for me."),
 ("[proudly] April. Santa Fe. She signed. [pause] Admiral of the Ocean Sea. Viceroy of every land I found. [excited] And a tenth of all its riches!", "April. Santa Fe. She signed. Admiral of the Ocean Sea. Viceroy of every land I found. And a tenth of all its riches!"),
],
2: [
 ("[determined] August third. Three ships. About ninety men. [pause] First south, to the Canary Islands.", "August 3. Three ships. About ninety men. First south, to the Canary Islands."),
 ("Two brothers from Palos, the Pinzóns, captained the Pinta and the Niña. [proudly] I commanded the Santa María.", "Two brothers from Palos, the Pinzóns, captained the Pinta and the Niña. I commanded the Santa María."),
 ("In the Canaries, we fixed the Pinta's broken rudder, and loaded water, wood and food.", "In the Canaries, we fixed the Pinta's broken rudder, and loaded water, wood and food."),
 ("[slowly] September sixth. We turned west. [pause] [whispers] Into waters no map had ever shown.", "September 6. We turned west. Into waters no map had ever shown."),
],
3: [
 ("[tense] Weeks passed. [pause] No land. [pause] My men began to whisper. [whispers] Turn back. Turn back.", "Weeks passed. No land. My men began to whisper: turn back."),
 ("[conspiratorial] So I kept two logbooks. [pause] In the one they saw... the distance was always shorter.", "So I kept two logbooks. In the one they saw, the distance was always shorter."),
 ("[hopeful] Then, the sea gave us signs. A carved stick. A branch with berries. [excited] Birds, flying southwest!", "Then the sea gave us signs. A carved stick. A branch with berries. Birds, flying southwest!"),
 ("[softly] Each night, my men sang the Salve Regina on deck... and prayed for land.", "Each night, my men sang the Salve Regina on deck, and prayed for land."),
],
4: [
 ("[whispers] October twelfth. Two in the morning. [pause] Then, a voice from the Pinta. Rodrigo de Triana.", "October 12. Two in the morning. Then, a voice from the Pinta: Rodrigo de Triana."),
 ("[shouting] Land! [pause] LAND!", "Land! Land!"),
 ("[sly] The crown had promised a lifetime pension to the first man who saw land. [pause] I said I had seen a light the night before. [chuckles] And I kept the pension myself.", "The crown had promised a lifetime pension to the first man who saw land. I said I had seen a light the night before. And I kept the pension myself."),
],
5: [
 ("[in awe] The island was called Guanahani. [pause] I named it San Salvador, and claimed it for Castile.", "The island was called Guanahani. I named it San Salvador, and claimed it for Castile."),
 ("[solemn] I planted the royal banner, and the fleet's notary wrote down my claim.", "I planted the royal banner, and the fleet's notary wrote down my claim."),
 ("[curious] Its people were the Taíno. They came to trade parrots, cotton thread, and spears.", "Its people were the Taíno. They came to trade parrots, cotton thread and spears."),
 ("[pause] Then I saw it. [whispers] Small pieces of gold... in their noses. [pause] [intense] From that moment, I had only one question. Where does the gold come from?", "Then I saw it. Small pieces of gold in their noses. From that moment, I had only one question: where does the gold come from?"),
 ("[stubborn] I was sure this was Asia. So I called them Indians. [pause] And I never admitted otherwise.", "I was sure this was Asia. So I called them Indians. And I never admitted otherwise."),
 ("[coldly] When I sailed on, I took several Taíno with me as guides. [pause] By force.", "When I sailed on, I took several Taíno with me as guides. By force."),
],
6: [
 ("[urgent] Back in Europe, my news started a race. In fourteen ninety-three, the Pope drew a line down the ocean. West for Spain. East for Portugal.", "Back in Europe, my news started a race. In 1493, the Pope drew a line down the ocean: west for Spain, east for Portugal."),
 ("A year later, at Tordesillas, they pushed the line west. [pause] That is why Brazil speaks Portuguese today.", "A year later, at Tordesillas, they pushed the line west. That is why Brazil speaks Portuguese today."),
 ("[bitterly] And the name of the land? [pause] In fifteen oh seven, a German mapmaker gave it to Amerigo Vespucci. [pause] Not to me. [sighs] America.", "And the name of the land? In 1507, a German mapmaker gave it to Amerigo Vespucci. Not to me. America."),
 ("[game announcer] Level one, complete. [pause] [normal] I had crossed the ocean. I had found new lands. [pause] But I had little gold, and no route to Asia.", "Level one complete. I had crossed the ocean and found new lands. But I had little gold, and no route to Asia."),
],
7: [
 ("[restless] I sailed on, from island to island. Looking for gold.", "I sailed on, from island to island, looking for gold."),
 ("On Cuba, I sent two men inland to find the Great Khan. [pause] They found villages, hammocks... [amused] and men smoking rolled leaves. Tobacco.", "On Cuba, I sent two men inland to find the Great Khan. They found villages, hammocks, and men smoking rolled leaves. Tobacco."),
 ("[angry] And the Pinta? Gone. [pause] Its captain, Martín Alonso Pinzón, had sailed off on his own. Looking for gold too.", "And the Pinta? Gone. Its captain, Martín Alonso Pinzón, had sailed off on his own, looking for gold too."),
 ("[calmer] Then I reached a large island. I named it Hispaniola.", "Then I reached a large island. I named it Hispaniola."),
],
8: [
 ("[tired] Christmas Eve, fourteen ninety-two. [sighs] I was exhausted. I went to sleep.", "Christmas Eve, 1492. I was exhausted. I went to sleep."),
 ("[tense] The helmsman broke the rules. He handed the tiller to a ship's boy... and went to sleep too.", "The helmsman broke the rules. He handed the tiller to a ship's boy, and went to sleep too."),
 ("[whispers] Just before midnight... [pause] [shouting] the current pushed us onto a reef! [panicked] The hull cracked open!", "Just before midnight, the current pushed us onto a reef. The hull cracked open!"),
 ("[sadly] The Santa María was my largest ship. [pause] By morning... she was gone.", "The Santa María was my largest ship. By morning, she was gone."),
 ("[quietly] I told myself it was God's will. [pause] The wreck had shown me where to build.", "I told myself it was God's will. The wreck had shown me where to build."),
],
9: [
 ("[grateful] A Taíno chief, Guacanagarí, sent his people in canoes to save our cargo. They worked all night. [pause] Nothing went missing.", "A Taíno chief, Guacanagarí, sent his people in canoes to save our cargo. They worked all night. Nothing went missing."),
 ("They traded gold for little brass bells. [excited] Gold! [pause] [whispers] A mine had to be close.", "They traded gold for little brass bells. Gold! A mine had to be close."),
],
10: [
 ("[practical] The little Niña could not carry everyone home. So I built a fort, from the timbers of my wrecked ship.", "The little Niña could not carry everyone home. So I built a fort from the timbers of my wrecked ship."),
 ("[proudly] I called it La Navidad. Christmas. [pause] The first European settlement in the Americas since the Vikings.", "I called it La Navidad: Christmas. The first European settlement in the Americas since the Vikings."),
 ("I left them food for a year, seeds, and the ship's boat. Their commander: Diego de Arana, cousin of the mother of my son Fernando.", "I left them food for a year, seeds and the ship's boat. Their commander: Diego de Arana, cousin of the mother of my son Fernando."),
 ("[firmly] Thirty-nine men stayed behind. [pause] Their orders? [whispers] Find the gold mine.", "Thirty-nine men stayed behind. Their orders? Find the gold mine."),
],
11: [
 ("I found the Pinta again in January. [pause] [tense] Then, on the way home, a storm tore us apart.", "I found the Pinta again in January. Then, on the way home, a storm tore us apart."),
 ("[ironic] Another storm drove me into Lisbon. [pause] And the king of Portugal, the man who had rejected me, now had to receive me.", "Another storm drove me into Lisbon. And the king of Portugal, the man who had rejected me, now had to receive me."),
 ("[relieved] Both ships reached Palos on the same day. March fifteenth, fourteen ninety-three.", "Both ships reached Palos on the same day: March 15, 1493."),
],
12: [
 ("[triumphant] Barcelona. The king and queen received me with full honors. I showed them parrots, gold, and several Taíno people I had brought across the ocean.", "Barcelona. The king and queen received me with full honors. I showed them parrots, gold, and several Taíno people I had brought across the ocean."),
 ("[proudly] They let me sit in their presence. [pause] An honor kept for the greatest nobles of Spain.", "They let me sit in their presence: an honor kept for the greatest nobles of Spain."),
 ("[excited] They confirmed every title, and ordered a second voyage at once. [pause] This time... a much bigger one.", "They confirmed every title, and ordered a second voyage at once. This time, a much bigger one."),
 ("[game announcer] Level two, complete. [normal] I was a hero. Admiral. Viceroy. The most famous sailor in Europe. [pause] [ominous] And thirty-nine of my men were waiting for me. [whispers] Or so I thought.", "Level two complete. I was a hero: admiral, viceroy, the most famous sailor in Europe. And 39 of my men were waiting for me. Or so I thought."),
],
13: [
 ("[commanding] September fourteen ninety-three. I left Cádiz with seventeen ships, and about twelve hundred men.", "September 1493. I left Cádiz with seventeen ships and about 1,200 men."),
 ("[proudly] Horses. Cattle. Pigs. Wheat. Sugarcane. [pause] A floating farm.", "Horses. Cattle. Pigs. Wheat. Sugarcane. A floating farm."),
 ("[fast] Twenty-one days, and we had crossed the ocean. We sighted an island on November third. A Sunday. Domingo, in Spanish. [pause] So I named it Dominica.", "21 days, and we had crossed the ocean. We sighted an island on November 3. A Sunday: Domingo in Spanish. So I named it Dominica."),
 ("Then north, through new islands. Guadeloupe. Montserrat. Antigua. Puerto Rico.", "Then north, through new islands: Guadeloupe, Montserrat, Antigua, Puerto Rico."),
],
14: [
 ("[tense] November. I fired a cannon to greet my fort. [pause] [whispers] No answer.", "November. I fired a cannon to greet my fort. No answer."),
 ("[shocked] La Navidad was ashes. [pause] [voice breaking] All thirty-nine men... dead.", "La Navidad was ashes. All thirty-nine men, dead."),
 ("[grim] Near the fort, we found eleven bodies, buried under the grass.", "Near the fort, we found eleven bodies, buried under the grass."),
 ("[suspicious] Guacanagarí blamed a rival chief, Caonabo. He showed me a bandaged leg. [pause] My doctor looked underneath. [whispers] No wound.", "Guacanagarí blamed a rival chief, Caonabo. He showed me a bandaged leg. My doctor looked underneath. No wound."),
 ("[quietly] The Taíno said my men had brought it on themselves. They stole gold... and took women from the villages.", "The Taíno said my men had brought it on themselves. They stole gold, and took women from the villages."),
],
15: [
 ("[determined] I needed a new base. So I founded a town on the north coast. La Isabela, named after the queen.", "I needed a new base. So I founded a town on the north coast: La Isabela, named after the queen."),
 ("[reverent] On January sixth, fourteen ninety-four, our priests said Mass there.", "On January 6, 1494, our priests said Mass there."),
 ("[proudly] Houses of stone. A church. A storehouse. [pause] The first planned European town in the Americas.", "Houses of stone. A church. A storehouse. The first planned European town in the Americas."),
 ("[frustrated] But my men had come for gold, not to farm. [pause] Food ran out. [grim] Fever spread.", "But my men had come for gold, not to farm. Food ran out. Fever spread."),
 ("[weakly] Later that year, I fell ill myself. [pause] I spent months in bed.", "Later that year, I fell ill myself. I spent months in bed."),
],
16: [
 ("[eager] In March, I marched inland, to the Cibao valley, where the gold was. I built a fort there. Santo Tomás.", "In March, I marched inland to the Cibao valley, where the gold was. I built a fort there: Santo Tomás."),
 ("[disappointed] The gold we found was little. [pause] Mostly dust, washed out of the rivers.", "The gold we found was little. Mostly dust, washed out of the rivers."),
 ("[coldly] So every Taíno adult in the region was forced to bring us gold. Every three months. [pause] Those who could not were punished.", "So every Taíno adult in the region was forced to bring us gold, every three months. Those who could not were punished."),
 ("[grim] In fourteen ninety-five, the Taíno chiefs rose against us. [pause] We crushed them, with horses and dogs.", "In 1495, the Taíno chiefs rose against us. We crushed them, with horses and dogs."),
],
17: [
 ("[confident] Then I explored the coast of Cuba. [pause] I was certain. This was the mainland of Asia.", "Then I explored the coast of Cuba. I was certain: this was the mainland of Asia."),
 ("We sailed its southern coast for weeks, among hundreds of tiny islands.", "We sailed its southern coast for weeks, among hundreds of tiny islands."),
 ("[stern] So I made my crew swear an oath, before a notary. [pause] Anyone who later called Cuba an island would be fined... [menacing] and could have his tongue cut out.", "So I made my crew swear an oath before a notary. Anyone who later called Cuba an island would be fined, and could have his tongue cut out."),
 ("[pause] [dryly] In fifteen oh eight, a captain sailed all the way around it. [pause] Cuba was an island.", "In 1508, a captain sailed all the way around it. Cuba was an island."),
],
18: [
 ("[shouting over wind] Fourteen ninety-five. Hurricanes struck La Isabela! Ships sank, right in the harbor!", "1495. Hurricanes struck La Isabela. Ships sank, right in the harbor."),
 ("[defeated] A few years later, the town was abandoned. My brother Bartholomew founded a new capital in the south. Santo Domingo.", "A few years later, the town was abandoned. My brother Bartholomew founded a new capital in the south: Santo Domingo."),
 ("[uneasy] Meanwhile, angry settlers sailed back to Spain... and complained. About me. About my brothers.", "Meanwhile, angry settlers sailed back to Spain, and complained about me and my brothers."),
 ("[amused] But the pigs we brought? They ran wild, and multiplied across the islands. [pause] They stayed long after we left.", "But the pigs we brought? They ran wild and multiplied across the islands. They stayed long after we left."),
 ("[game announcer] Level three, complete. [normal] I had built a colony. [pause] But it was failing. Hungry settlers. Angry chiefs. [sighs] Too little gold.", "Level three complete. I had built a colony, but it was failing. Hungry settlers, angry chiefs, too little gold."),
],
19: [
 ("[reflective] I did not know it then. [pause] But my ships had started the greatest exchange of living things in history.", "I did not know it then. But my ships had started the greatest exchange of living things in history."),
 ("[playful] Before fourteen ninety-two, Italy had no tomatoes. Ireland had no potatoes. [pause] And the Americas had no horses.", "Before 1492, Italy had no tomatoes. Ireland had no potatoes. And the Americas had no horses."),
 ("In nineteen seventy-two, the historian Alfred Crosby gave it a name. [pause] The Columbian Exchange.", "In 1972, the historian Alfred Crosby gave it a name: the Columbian Exchange."),
 ("Plants. Animals. Germs. [pause] Crossing the Atlantic, in both directions.", "Plants, animals and germs crossed the Atlantic, in both directions."),
],
20: [
 ("[lively] From the Americas went maize, potatoes, beans, tomatoes, peanuts, tobacco, and cacao.", "From the Americas went maize, potatoes, beans, tomatoes, peanuts, tobacco and cacao."),
 ("[lively] From Europe came wheat, olives, grapevines, sugarcane, horses, cattle, and pigs.", "From Europe came wheat, olives, grapevines, sugarcane, horses, cattle and pigs."),
 ("[surprised] In the fifteen hundreds, the Portuguese carried the chili pepper all the way to India.", "In the 1500s, the Portuguese carried the chili pepper all the way to India."),
 ("Later, sugar, coffee, bananas and oranges became giant crops in the Americas.", "Later, sugar, coffee, bananas and oranges became giant crops in the Americas."),
],
21: [
 ("The Aztecs drank cacao bitter and cold. [pause] In Spain, they added sugar, and drank it hot. [pleased] Chocolate became the fashion at court.", "The Aztecs drank cacao bitter and cold. In Spain, they added sugar and drank it hot. Chocolate became the fashion at court."),
 ("Cassava crossed to Africa on Portuguese ships. [pause] Today, hundreds of millions of people eat it, every day.", "Cassava crossed to Africa on Portuguese ships. Today, hundreds of millions of people eat it every day."),
 ("[emphatic] But the potato changed Europe most. At first, people distrusted it. Then kings like Frederick the Great ordered farmers to plant it. [pause] It helped end centuries of famine.", "But the potato changed Europe most. At first, people distrusted it. Then kings like Frederick the Great ordered farmers to plant it. It helped end centuries of famine."),
],
22: [
 ("Sugarcane, which I brought in fourteen ninety-three, grew here better than anywhere in Europe.", "Sugarcane, which I brought in 1493, grew here better than anywhere in Europe."),
 ("[somber] Plantations spread, and they needed workers. As the native population collapsed, planters turned to Africa. [pause] [heavy] Millions of enslaved Africans were forced across the Atlantic.", "Plantations spread, and they needed workers. As the native population collapsed, planters turned to Africa. Millions of enslaved Africans were forced across the Atlantic."),
],
23: [
 ("[in wonder] Our horses escaped, and ran wild. Over two centuries, huge herds spread north, onto the Great Plains.", "Our horses escaped and ran wild. Over two centuries, huge herds spread north, onto the Great Plains."),
 ("[admiring] Peoples like the Comanche became master riders. The horse changed how they hunted, traded, and fought.", "Peoples like the Comanche became master riders. The horse changed how they hunted, traded and fought."),
 ("Within a few generations, whole nations were living on horseback.", "Within a few generations, whole nations were living on horseback."),
],
24: [
 ("[ominous] But the deadliest cargo... was invisible. [pause] Smallpox. Measles. Influenza. Typhus.", "But the deadliest cargo was invisible. Smallpox. Measles. Influenza. Typhus."),
 ("[somber] The peoples of the Americas had no immunity. [pause] Historians estimate that by sixteen fifty... about nine out of ten of them had died.", "The peoples of the Americas had no immunity. Historians estimate that by 1650, about 90% of them had died."),
 ("[reflective] The exchange reshaped what the whole planet eats. Pizza with tomato. Irish potatoes. Indian curry with chili. [pause] It all began in fourteen ninety-two.", "The exchange reshaped what the whole planet eats. Pizza with tomato. Irish potatoes. Indian curry with chili. It all began in 1492."),
 ("[game announcer] Level four, complete. [normal] This was the real result of my voyages. [pause] Not a route to Asia... but a world that would never be the same again.", "Level four complete. This was the real result of my voyages. Not a route to Asia, but a world that would never be the same again."),
],
25: [
 ("[restless] Fourteen ninety-eight. I sailed a third time, farther south, and reached the coast of South America.", "1498. I sailed a third time, farther south, and reached the coast of South America."),
 ("I named the first island Trinidad, for its three hills.", "I named the first island Trinidad, for its three hills."),
 ("[amazed] Near the Orinoco river, the sea itself was fresh water. [pause] Only a huge land could pour out that much.", "Near the Orinoco river, the sea itself was fresh water. Only a huge land could pour out that much."),
 ("[mystical] I wrote that it flowed from the Garden of Eden. [pause] And that the Earth was not round... but shaped like a pear.", "I wrote that it flowed from the Garden of Eden. And that the Earth was not round, but shaped like a pear."),
],
26: [
 ("[tense] Back on Hispaniola, the colony was close to civil war. Settlers sent complaint after complaint to Spain.", "Back on Hispaniola, the colony was close to civil war. Settlers sent complaint after complaint to Spain."),
 ("[angry] A Spanish official, Francisco Roldán, had led a revolt against me and my brothers. [pause] [coldly] I hanged rebels.", "A Spanish official, Francisco Roldán, had led a revolt against me and my brothers. I hanged rebels."),
 ("[ominous] August, fifteen hundred. The crown sent a judge. [pause] Francisco de Bobadilla.", "August 1500. The crown sent a judge: Francisco de Bobadilla."),
 ("[outraged] He took my house. My gold. My papers. [pause] He arrested me and my brothers... [voice breaking] and sent me home in chains.", "He took my house. My gold. My papers. He arrested me and my brothers, and sent me home in chains."),
],
27: [
 ("[defiant] On the voyage, the captain offered to remove the chains. [pause] I refused. Only the king and queen who ordered them could take them off.", "On the voyage, the captain offered to remove the chains. I refused. Only the king and queen who ordered them could take them off."),
 ("When I reached Cádiz in chains, people were shocked. [pause] The king and queen ordered my release.", "When I reached Cádiz in chains, people were shocked. The king and queen ordered my release."),
 ("[quietly] My son later wrote that I kept those chains in my room... for the rest of my life.", "My son later wrote that I kept those chains in my room, for the rest of my life."),
],
28: [
 ("[bitterly] Ferdinand and Isabella set me free. [pause] But they never let me govern Hispaniola again.", "Ferdinand and Isabella set me free. But they never let me govern Hispaniola again."),
 ("[determined] In fifteen oh two, they let me sail one last time. Four old ships. [pause] And I was forbidden to land at Santo Domingo.", "In 1502, they let me sail one last time. Four old ships. And I was forbidden to land at Santo Domingo."),
],
29: [
 ("[urgent] A hurricane was coming. I knew the signs. I warned the new governor. [pause] [angry] He ignored me.", "A hurricane was coming. I knew the signs. I warned the new governor. He ignored me."),
 ("[shouting] His fleet sailed straight into the storm! [pause] [grim] About twenty ships sank. Bobadilla went down with them.", "His fleet sailed straight into the storm. About twenty ships sank. Bobadilla went down with them."),
 ("[ironic] Only one of those ships reached Spain. The weakest of them all. [pause] It carried my share of the gold.", "Only one of those ships reached Spain, the weakest of them all. It carried my share of the gold."),
 ("[relieved] My own ships survived. I explored Central America, from Honduras to Panama. Off Honduras, we met a great Maya trading canoe, full of cacao and cloth.", "My own ships survived. I explored Central America, from Honduras to Panama. Off Honduras, we met a great Maya trading canoe, full of cacao and cloth."),
 ("[grim] But worms were eating through our hulls. [pause] Day by day, my ships were sinking.", "But worms were eating through our hulls. Day by day, my ships were sinking."),
],
30: [
 ("[desperate] Fifteen oh three. My last ships could not float any longer. [pause] I ran them aground on Jamaica.", "1503. My last ships could not float any longer. I ran them aground on Jamaica."),
 ("[hopeful] Two of my men, Diego Méndez and Bartolomeo Fieschi, set out by canoe across the open sea, to find help.", "Two of my men, Diego Méndez and Bartolomeo Fieschi, set out by canoe across the open sea, to find help."),
 ("[grim] They paddled for days. [pause] Some of the Taíno rowers died of thirst.", "They paddled for days. Some of the Taíno rowers died of thirst."),
 ("[angry] Then half my crew mutinied. [pause] My brother Bartholomew defeated them, on the beach.", "Then half my crew mutinied. My brother Bartholomew defeated them on the beach."),
],
31: [
 ("[weakly] Months passed. [pause] Then the Taíno stopped bringing us food.", "Months passed. Then the Taíno stopped bringing us food."),
 ("[sly] But I had an almanac. [whispers] And it said a lunar eclipse would come... on February twenty-ninth, fifteen oh four.", "But I had an almanac. And it said a lunar eclipse would come on February 29, 1504."),
 ("[dramatically] So I told the chiefs: God is angry with you. [pause] Tonight, he will take away the moon.", "So I told the chiefs: God is angry with you. Tonight, he will take away the moon."),
 ("[whispers] The moon turned red... [pause] then dark. [pause] [triumphant] And the food came back.", "The moon turned red, then dark. And the food came back."),
 ("[wry] I also used the eclipse to calculate where we were. [chuckles] My numbers were wrong. Again.", "I also used the eclipse to calculate where we were. My numbers were wrong. Again."),
 ("[relieved] Rescue came in June fifteen oh four. [pause] One full year after the shipwreck.", "Rescue came in June 1504. One full year after the shipwreck."),
],
32: [
 ("[sadly] Back in Spain, Queen Isabella died, in November fifteen oh four. [pause] I had lost my last protector.", "Back in Spain, Queen Isabella died in November 1504. I had lost my last protector."),
 ("[weakly] I died in Valladolid, in fifteen oh six. [pause] I never got my power back.", "I died in Valladolid in 1506. I never got my power back."),
 ("[whispers] And I was still sure... I had reached Asia.", "And I was still sure I had reached Asia."),
 ("For years after, my son Diego fought in the courts, to win back my titles.", "For years after, my son Diego fought in the courts to win back my titles."),
 ("[warmly] My other son, Fernando, built a library of fifteen thousand books in Seville. [pause] Some of my own books are still there... with my notes in the margins.", "My other son, Fernando, built a library of 15,000 books in Seville. Some of my own books are still there, with my notes in the margins."),
],
33: [
 ("[amused] Even after death, I kept sailing. My bones went to Seville. Then Santo Domingo. Then Havana. [pause] And back to Seville.", "Even after death, I kept sailing. My bones went to Seville, then Santo Domingo, then Havana, and back to Seville."),
 ("In two thousand six, DNA tests in Seville matched them to my brother Diego.", "In 2006, DNA tests in Seville matched them to my brother Diego."),
 ("[chuckles] But Santo Domingo still says it has the real bones.", "But Santo Domingo still says it has the real bones."),
],
34: [
 ("[reflective] I wanted a shortcut to Asia. [pause] I found two continents... and never accepted it.", "I wanted a shortcut to Asia. I found two continents, and never accepted it."),
 ("[slowly] I began as a hero. I ended in chains. [pause] But the worlds I connected... would never be apart again.", "I began as a hero. I ended in chains. But the worlds I connected would never be apart again."),
 ("[warmly] If you enjoyed this story, subscribe. [pause] More history is coming... told like a video game.", "If you enjoyed this story, subscribe. More history is coming, told like a video game."),
],
}

# ---- Lorenzo voice (Dec 4): soft tags only, so the voice keeps its natural timbre.
SOFT = {
    "pause": "pause", "warmly": "warmly", "amused": "amused", "chuckles": "chuckles", "sighs": "sighs", "quietly": "quietly",
    "thoughtful": "thoughtful", "proudly": "proudly", "determined": "determined", "sadly": "sadly", "curious": "curious", "softly": "softly", "wry": "wry",
    "slowly": "thoughtful", "scoffs": "chuckles", "intense": "determined", "bitterly": "wry", "dramatically": "thoughtful", "game announcer": "proudly",
    "frustrated": "wry", "confident": "proudly", "whispers": "softly", "rising excitement": "proudly", "excited": "proudly", "tense": "quietly",
    "conspiratorial": "softly", "hopeful": "warmly", "sly": "amused", "in awe": "warmly", "solemn": "thoughtful", "stubborn": "wry", "coldly": "quietly",
    "urgent": "determined", "restless": "curious", "angry": "wry", "calmer": "warmly", "tired": "sighs", "grateful": "warmly", "practical": "thoughtful",
    "firmly": "determined", "ironic": "wry", "relieved": "warmly", "triumphant": "proudly", "ominous": "quietly", "commanding": "determined",
    "shocked": "sadly", "voice breaking": "sadly", "grim": "sadly", "suspicious": "curious", "reverent": "warmly", "weakly": "quietly", "eager": "curious",
    "disappointed": "sighs", "stern": "determined", "menacing": "wry", "dryly": "wry", "defeated": "sighs", "uneasy": "quietly", "reflective": "thoughtful",
    "playful": "amused", "lively": "warmly", "surprised": "amused", "pleased": "amused", "emphatic": "determined", "somber": "sadly", "heavy": "sadly",
    "in wonder": "warmly", "admiring": "warmly", "amazed": "warmly", "mystical": "thoughtful", "outraged": "wry", "defiant": "determined",
    "desperate": "quietly", "panicked": None, "shouting": None, "shouting over wind": None, "normal": None, "fast": None,
}
import re as _re
def soften(sp):
    out = _re.sub(r"\[([^\]]+)\]", lambda m: f"[{SOFT[m.group(1)]}]" if SOFT.get(m.group(1)) else "", sp)
    out = _re.sub(r"\[(\w+)\]\s*\[\1\]", r"[\1]", out)  # no doubled tags
    return _re.sub(r"\s+", " ", out).strip()

def fx(sp):
    """Screen effects keep following the original dramatic intent."""
    return dict(whisper="[whispers]" in sp, shout=any(t in sp for t in ("[shouting", "[panicked]")))
