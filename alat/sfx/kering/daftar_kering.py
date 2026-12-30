# Bahan mentah dari ElevenLabs: (kode, detik, jumlah versi, prompt)
K=", completely dry studio foley recording, close microphone, dead silent room, abrupt stop, no reverb, no echo, no tail, no music, no voice"
B=[
("krak",.5,6,"One extremely sharp dry crack snap, thick wood stick and celery breaking, bright, one hit only"),
("cambuk",.5,4,"One vicious leather whip crack snap, razor sharp, one hit only"),
("badan",.5,6,"One heavy meaty martial arts punch into a thick leather bag, tight dense thud with slap, one hit only"),
("tampar",.5,4,"One brutal kung fu movie slap hit, loud snappy smack, one hit only"),
("batu",.6,5,"One concrete slab smashed by a sledgehammer, crunchy gritty break, one hit only"),
("remuk",.6,4,"Rock and gravel crushed in a tight fist, crispy crunch, short"),
("puing",.8,3,"Small stone chips scattering on concrete, crisp clicks, short"),
("ledak",.6,5,"One tight firecracker shotgun blast, punchy and violent, very short, one shot only"),
("bas",.6,3,"One tight punchy sub bass kick drum hit, short and hard, one hit only"),
("desing",.5,6,"One super fast thin bamboo stick swish cutting the air, aggressive, one swing only"),
("desing_berat",.6,4,"One fast heavy staff swing whoosh, strong aggressive air, one swing only"),
("jet",.7,4,"Anime dash burst, sudden violent compressed air jet blast, fast and short"),
("zap",.5,5,"One aggressive electric arc zap, crackling plasma snap, short"),
("kaca",.5,3,"One thin glass pane snapped, sharp bright crack, short"),
("bisik",.6,4,"Fast sinister breathy air hiss swiping past, sharp, short"),
("logam",.5,3,"One hard muted anvil strike, metallic clank choked instantly by hand, one hit only"),
("taiko",.6,3,"One huge muted taiko drum hit, hard stick attack, choked instantly, one hit only"),
("tapak_batu",.5,6,"One running sneaker step on stone pavement, snappy sole tap with grit, one step only"),
("tapak_tanah",.5,4,"One running step on dry dirt, crunchy push off, one step only"),
("tapak_kayu",.5,3,"One firm shoe step on a wooden plank, solid knock, one step only"),
("seret",1.0,3,"Shoes skidding hard on gritty concrete, aggressive scraping friction, short"),
("kain",.6,4,"One heavy leather coat snapped hard, thick cloth whip flap, one flap only"),
("guling",1.2,3,"Body tumbling hard over concrete, several tight thuds and cloth scrapes"),
]
B=[(k,d,n,p+K) for k,d,n,p in B]
