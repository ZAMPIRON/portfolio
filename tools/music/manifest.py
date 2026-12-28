# Events of the music portfolio, oldest first.
# item: (file, caption)  file = "IMG_xxxx.jpg" (photo) or "IMG_xxxx.mp4" (video)
GROUPS = {
    "childhood": "Childhood · Núcleo de Arte e Música",
    "percussion": "Projeto Guri · Percussion",
    "band": "Projeto Guri · Band",
    "orchestra": "Orquestra Sinfônica do Guri",
    "ofaj": "Orquestra Filarmônica do Ápice de Jundiaí",
    "home": "At home",
}

FEATURED = {
    "file": "IMG_3974.mp4",
    "date": "2026-06-24",
    "title": "Frevo",
    "work": "from Cenas Brasileiras, by Ney Rosauro",
    "instrument": "Vibraphone",
    "group": "percussion",
    "text": [
        "This is the performance I'm proudest of. Frevo is the carnival music of Recife: fast, syncopated and full of energy, and Ney Rosauro, one of the most important percussion composers in the world, brought it to the mallet keyboards in Cenas Brasileiras.",
        "On the vibraphone that means quick runs across the whole keyboard, accents that land off the beat and no time to look down. I played it at Projeto Guri's June 2026 percussion recital, and it's the piece that best shows where ten years of practice have taken me.",
    ],
}

# "Best moments" at the top of music.html. Each file must also be in EVENTS.
BEST = [
    {"file": "IMG_3974.mp4", "title": "Frevo", "work": "Ney Rosauro, from Cenas Brasileiras",
     "role": "Vibraphone solo",
     "text": "Fast, syncopated carnival music from Recife. The solo I'm proudest of."},
    {"file": "IMG_3973.mp4", "title": "Four-mallet vibraphone", "work": "June 2026 percussion recital",
     "role": "Vibraphone, four mallets",
     "text": "Two mallets in each hand, playing with the percussion ensemble right before Frevo."},
    {"file": "orquestra abertura brasilia sesc.mp4", "title": "Abertura Brasília", "work": "Ney Rosauro, with the Orquestra Sinfônica do Guri",
     "role": "Five percussion instruments",
     "text": "Snare drum, xylophone, bells, crash cymbals and queixada in a single piece, on stage at SESC."},
    {"file": "genesis.mov", "title": "Gênesis", "work": "with the Orquestra Sinfônica do Guri",
     "role": "Timpani",
     "text": "On timpani for the whole piece, filmed from the side so you can follow my hands."},
]

ARRANGEMENT = {
    "file": "IMG_5252.MP4",
    "date": "2026-08-20",  # estimated from the file number; no date in the file
    "title": "Adventure of a Lifetime",
    "work": "by Coldplay, arranged by me for percussion ensemble",
    "group": "percussion",
    "text": [
        "I wrote this arrangement myself and played it with my percussion class at Projeto Guri. The challenge was taking a pop song built on vocals, electric guitar, bass and drums and giving every one of those layers to a percussion instrument, without losing the groove.",
    ],
    "parts": [
        ("Lead vocal", "Me. I play Chris Martin's vocal line, the melody everyone knows."),
        ("Vibraphone + glockenspiel", "The second voice, harmonizing above and around the melody."),
        ("Xylophone", "The guitar riff, the bright, catchy hook that runs through the whole song."),
        ("Marimba 2", "The harmony: the chords that hold everything together."),
        ("Marimba 1", "The bass line, down in the low register of the instrument."),
        ("Drums & percussion", "The drum kit groove, played by the rest of the group just like the band does it."),
    ],
}

SPOTLIGHT = {
    "file": "orquestra abertura brasilia sesc.mp4",  # multi-camera edit from SESC
    "date": "2025-12-12",
    "eyebrow": "Orchestra spotlight",
    "title": "Orquestra Sinfônica do Guri",
    "work": "Abertura Brasília, by Ney Rosauro",
    "group": "orchestra",
    "text": [
        "The orchestra performance I'm proudest of: the Orquestra Sinfônica do Guri on the stage of SESC in December 2025, playing Abertura Brasília by Ney Rosauro.",
        "In this piece I played five instruments: snare drum, xylophone, bells, crash cymbals and the queixada, the Brazilian jawbone rattle. That means switching instruments mid-piece without missing an entrance, while following the conductor the whole time. This is the full performance, uncut.",
    ],
}

EVENTS = [
    {
        "date": "2016-07-15", "group": "childhood",
        "title": "My first beats on a drum kit",
        "text": "It all started at Núcleo de Arte e Música, the music school of our church community. The drum kit was almost bigger than me, but that's where I fell in love with rhythm.",
        "items": [
            ("IMG_4445.jpg", "Me as a little kid, playing the drum kit on the Núcleo stage."),
            ("IMG_4446.mp4", "A few seconds of me drumming on that same stage."),
        ],
    },
    {
        "date": "2018-11-24", "group": "childhood",
        "title": "Drums on a real stage",
        "text": "Two years later I was still behind the drum kit, now playing on a bigger stage with lights and microphones.",
        "items": [
            ("IMG_0916.jpg", "Me on the drum kit on stage, under the São Paulo state flag."),
        ],
    },
    {
        "date": "2022-06-15", "group": "percussion",
        "title": "Projeto Guri: my first percussion recital",
        "text": "Joining Projeto Guri took me from the drum kit to the whole percussion family. In my first recital, still in masks, I played the high register of the big marimba in every piece: I'm the one in gray sneakers, on the left end of the marimba. In the one-mallet piece I had my first solo.",
        "items": [
            ("IMG_5884.mp4", "Me on the high register of the marimba (gray sneakers) in the opening mallet-ensemble piece."),
            ("IMG_5885.mp4", "Me on the high part of the marimba in the second piece."),
            ("IMG_5886.mp4", "My solo in the one-mallet piece, on the high end of the marimba, with our teacher on pandeiro.", {"start": 84}),
            ("IMG_5888 (1).jpg", "The percussion class lined up behind the Yamaha marimba."),
            ("IMG_5891 (1).jpg", "Hands up: celebrating the end of the recital."),
            ("IMG_5892.jpg", "Me with my percussion teacher after the performance."),
        ],
    },
    {
        "date": "2022-06-29", "group": "band",
        "title": "First presentation with the band",
        "text": "At Guri the band is the winds plus us, the percussion section. In my first presentation with it I played snare drum at the back of the band, wearing a black mask.",
        "items": [
            ("IMG_5967 (1).jpg", "The band set up in the Guri hall: saxophones, trombones and clarinets in front, me on snare drum at the back."),
            ("IMG_5968.mp4", "The conductor counts us in; I'm on snare drum at the back, in a black mask."),
            ("IMG_5969.mp4", "Saxophones and trombones carry the melody while I keep the groove on snare."),
            ("IMG_5970.mp4", "A short final number, with me on snare at the back."),
        ],
    },
    {
        "date": "2022-11-23", "group": "band",
        "title": "Band presentation in the hall",
        "text": "End of my first year in the band. With the chairs lined up and the music stands set, the whole band played for the families in the Guri hall.",
        "items": [
            ("IMG_6665.jpg", "Woodwinds in the front row, percussion at the back of the room."),
        ],
    },
    {
        "date": "2022-11-25", "group": "percussion",
        "title": "World Cup recital",
        "text": "It was World Cup season, so the room was covered in green and yellow. I'm the one in the red and black shirt: on the marimba in the mallet pieces, and with my own solo in the body-percussion number.",
        "items": [
            ("IMG_6676.mp4", "Me on the marimba (red and black shirt), with the vibraphone and drum kit."),
            ("IMG_6678.mp4", "My marimba part in the second piece.", {"start": 100}),
            ("IMG_6679.mp4", "Body percussion: my solo, in the red and black shirt.", {"start": 52}),
            ("IMG_6680 (1).jpg", "The percussion class after the recital (I'm in red and black), in the room decorated for the 2022 World Cup."),
            ("IMG_6685.jpg", "Me with my percussion teacher after the recital."),
        ],
    },
    {
        "date": "2023-11-22", "group": "percussion",
        "title": "Year-end percussion recital",
        "text": "A smaller recital in the percussion room. The highlight was our mallet trio playing Viva la Vida (Coldplay): I played the melody on xylophone, with vibraphone and marimba around me.",
        "items": [
            ("IMG_8265.mp4", "Hand percussion: tambourines and small instruments, with our teacher leading."),
            ("IMG_8266.mp4", "Me on xylophone (center), playing the melody of Viva la Vida.", {"start": 4}),
            ("IMG_8267.jpg", "Me at the xylophone (center), ready for Viva la Vida, with vibraphone and marimba beside me."),
            ("IMG_8268.jpg", "The class lined up next to the marimba before playing."),
        ],
    },
    {
        "date": "2023-11-29", "group": "band",
        "title": "Year-end band concert",
        "text": "Colored stage lights, a full house and the whole band on stage. The clarinets and flutes sat up front and the percussion at the back, under the arch.",
        "items": [
            ("IMG_8296.mp4", "Opening piece under the colored stage lights."),
            ("IMG_8297.mp4", "Clarinets in front, brass and percussion at the back."),
            ("IMG_8298.mp4", "The conductor cues the band into the next section."),
            ("IMG_8299.mp4", "The last piece of the night."),
            ("IMG_8300 (1).jpg", "The whole band on stage before the concert."),
            ("IMG_8305.jpg", "The back rows of the band, percussion included, right after the concert."),
        ],
    },
    {
        "date": "2024-06-14", "group": "percussion",
        "title": "Mid-year percussion recital",
        "text": "The advanced group's session of the mid-year recital: drums, hand percussion, marimba and timpani.",
        "items": [
            ("IMG_0733.mp4", "Drums and hand-percussion ensemble."),
            ("IMG_0734.mp4", "Timpani and marimba in the advanced group's piece."),
        ],
    },
    {
        "date": "2024-06-26", "group": "band",
        "title": "Open-air band concert on the terrace",
        "text": "An open-air concert on the Guri terrace, under the school's motto: “Quem ama música não sofre de solidão” (whoever loves music is never lonely).",
        "items": [
            ("IMG_0794.mp4", "The open-air concert begins on the terrace."),
            ("IMG_0795.mp4", "Playing under the “Quem ama música” mural."),
            ("IMG_0798.mp4", "Flutes and horns up front, percussion at the back."),
            ("IMG_0799.mp4", "A close-up of the woodwinds while the percussion drives the tempo."),
            ("IMG_0800.mp4", "The last piece on the terrace."),
        ],
    },
    {
        "date": "2024-09-06", "group": "band",
        "title": "Concert in a school gymnasium",
        "text": "We took the band to a school and played for hundreds of students sitting on the gym floor. Big room, big echo, big applause.",
        "items": [
            ("IMG_1155.jpg", "The band set up in the middle of the gym, with students all around."),
            ("IMG_1157.mp4", "First piece for an audience of hundreds of students."),
            ("IMG_1158.mp4", "The full band from the other side of the gym."),
            ("IMG_1159.mp4", "Winds in front, percussion behind, conductor in the middle."),
            ("IMG_1160.mp4", "Another piece from the gym concert."),
            ("IMG_1161.mp4", "The students listening from the sides of the court."),
            ("IMG_1162.mp4", "Closing piece of the gym concert."),
            ("IMG_1163.jpg", "Me backstage, giving a thumbs-up after the show."),
            ("IMG_1165.jpg", "Packing up the percussion, bass drum included."),
        ],
    },
    {
        "date": "2024-10-11", "group": "band",
        "title": "Band concert in the auditorium",
        "text": "A concert on a real auditorium stage, opening with The Avengers theme, with the percussion section spread across the back: drum kit, bass drum, snare and mallets.",
        "items": [
            ("IMG_1756.mp4", "The Avengers theme, from the middle of the piece, with the band on the auditorium stage.", {"start": 47}),
            ("IMG_1757.mp4", "Second piece, with the percussion section lined up at the back."),
            ("IMG_1758.jpg", "The full band and the audience from the back of the auditorium."),
            ("IMG_1759.mp4", "The conductor brings in the percussion."),
            ("IMG_1760.mp4", "A percussion feature, with the players standing at the back of the stage."),
            ("IMG_1761.mp4", "Another piece from the auditorium concert."),
            ("IMG_1762.mp4", "The final piece, with the whole percussion section standing."),
            ("IMG_1764.jpg", "One last look at the stage after the concert."),
        ],
    },
    {
        "date": "2024-11-06", "group": "orchestra",
        "title": "Guri year-end gala at the theater",
        "text": "The biggest night of the year: choir, orchestra and percussion together on a theater stage, including The Avengers theme. The finale filled the whole stage, with the choir behind the orchestra.",
        "items": [
            ("IMG_1827.jpg", "The stage set and waiting, before the gala began."),
            ("IMG_1829.mp4", "The choir opens the night."),
            ("IMG_1830 (1).jpg", "The choir taking a bow."),
            ("IMG_1831.mp4", "Another choral piece, led by the conductor."),
            ("IMG_1832.mp4", "The choir sings while percussion joins from the side of the stage."),
            ("IMG_1835.mp4", "The Avengers theme at the theater, from the middle of the piece.", {"start": 55}),
            ("IMG_1836.mp4", "The orchestra in full swing."),
            ("IMG_1837.mp4", "Percussion takes the front of the stage with zabumbas and drums."),
            ("IMG_1839.mp4", "A massed choir number with everyone on stage."),
            ("IMG_1840 (1).jpg", "The finale: choir and orchestra filling the whole stage."),
            ("IMG_1841.mp4", "Finale: the orchestra in front, the choir behind."),
            ("IMG_1842.mp4", "The last chords of the gala, and the audience on its feet."),
        ],
    },
    {
        "date": "2025-01-19", "group": "home",
        "title": "Love for music, at home",
        "text": "Music isn't only something I do on stage. At home it's what my dad and I do together: he grabs the bass, I play, and we jam without any audience.",
        "items": [
            ("IMG_2124.mp4", "Me jamming at home, with my dad on bass."),
        ],
    },
    {
        "date": "2025-06-25", "group": "band",
        "title": "Mid-year band concert on the terrace",
        "text": "The band back on the terrace for the mid-year concert, with the bass drum and timpani lined up at the back.",
        "items": [
            ("IMG_2630.mp4", "The band on the terrace, bass drum and timpani at the back."),
            ("IMG_2631.mp4", "The brass section up close, with the percussion right behind it."),
        ],
    },
    {
        "date": "2025-06-28", "group": "band",
        "title": "Band concert on stage",
        "text": "A band concert on a stage with blue curtains. I'm standing at the back on timpani, with the horns and euphoniums in front of me.",
        "items": [
            ("IMG_2638.MP4", "Me on timpani at the back of the stage."),
            ("IMG_2639.MP4", "Closer in: me on timpani, the horns right in front."),
        ],
    },
    {
        "date": "2025-07-05", "group": "orchestra",
        "title": "Orquestra Sinfônica do Guri in concert",
        "text": "The Orquestra Sinfônica do Guri: violins, cellos, double basses and winds, with the percussion at the back of the stage. Playing in an orchestra means listening to forty other musicians at once.",
        "items": [
            ("IMG_2692.mp4", "First piece of the concert, strings in front.", {"start": 87, "length": 60}),
            ("IMG_2693.mp4", "Second piece: the conductor shapes a slower passage.", {"start": 85, "length": 60}),
            ("IMG_2694.mp4", "Third piece, the longest of the program.", {"start": 113, "length": 60, "part": "a"}),
            ("IMG_2694.mp4", "The closing piece of the concert.", {"start": 312, "length": 60, "part": "b"}),
        ],
    },
    {
        "date": "2025-09-05", "group": "band",
        "title": "Band concert at a school",
        "text": "Another school visit with the band, this time with the percussion section set up right in front of a big crowd of students.",
        "items": [
            ("IMG_2270.mp4", "The band playing in a school gym, seen through the court's safety net."),
        ],
    },
    {
        "date": "2025-11-01", "group": "orchestra",
        "title": "Orquestra Sinfônica do Guri in concert",
        "text": "A morning concert with the Orquestra Sinfônica do Guri in a large auditorium, the double basses on one side and the percussion at the back.",
        "items": [
            ("IMG_3126.mp4", "The full orchestra, double basses on the right."),
            ("IMG_3127.mp4", "The conductor in front of the strings, the percussion at the back."),
            ("IMG_3128.jpg", "Me in the Sou Guri shirt with friends who came to watch the concert."),
        ],
    },
    {
        "date": "2025-11-15", "group": "band",
        "title": "Guri in the streets",
        "text": "Hundreds of Guri students together in front of a church downtown, with music, dancing and the band's brass mixed into the crowd.",
        "items": [
            ("IMG_3488.mp4", "A crowd of Guri students celebrating together in the square."),
        ],
    },
    {
        "date": "2025-11-24", "group": "ofaj",
        "title": "Orquestra Filarmônica do Ápice de Jundiaí",
        "text": "Besides Guri, I volunteer as a percussionist with the Orquestra Filarmônica do Ápice de Jundiaí. In this evening concert the orchestra filled the room, with the cellos so close to the audience that you could hear every bow stroke.",
        "items": [
            ("IMG_3549.mp4", "The Orquestra Filarmônica do Ápice de Jundiaí in concert.", {}),
            ("IMG_3550 (1).jpg", "The cellos up front, the rest of the orchestra behind."),
            ("IMG_3551.mp4", "A vertical view: the cello section in front of the full orchestra."),
            ("IMG_3560.mp4", "Another piece, with the whole orchestra behind the cellos."),
        ],
    },
    {
        "date": "2025-11-26", "group": "band",
        "title": "Guri open day on the terrace",
        "text": "A full day of presentations at Guri, closed by the band outside. With the city in the background, we played four pieces on the terrace, percussion lined up along the wall.",
        "items": [
            ("IMG_3582.mp4", "First piece on the terrace, the drum kit and bass drum at the back."),
            ("IMG_3583.mp4", "Trombones and saxophones up front."),
            ("IMG_3584.mp4", "The whole band from above, next to the GURI letters."),
            ("IMG_3585.mp4", "The final piece, with the timpani joining in."),
            ("IMG_3586.jpg", "The band with instruments in hand, the city behind us."),
            ("IMG_3588.jpg", "One more group photo before packing up."),
        ],
    },
    {
        "date": "2025-12-03", "group": "percussion",
        "title": "Year-end percussion recital",
        "text": "Our year-end recital filled the percussion room: marimbas, congas, drum kit and every family's phone in the air.",
        "items": [
            ("IMG_3629.mp4", "The whole percussion class: congas, marimbas and hand percussion."),
            ("IMG_3630.mp4", "A marimba ensemble piece, with the players lined up along the instruments."),
            ("IMG_3631.mp4", "The drum kit leads while the mallets play behind."),
            ("IMG_3632.mp4", "Drum kit, cajón and marimbas in the last piece."),
            ("IMG_3633.jpg", "The class celebrating at the end of the recital."),
        ],
    },
    {
        "date": "2025-12-12", "group": "orchestra",
        "title": "Abertura Brasília at SESC",
        "text": "The last concert of 2025: Abertura Brasília by Ney Rosauro with the Orquestra Sinfônica do Guri. I played snare drum, xylophone, bells, crash cymbals and queixada.",
        "items": [
            ("orquestra abertura brasilia sesc.mp4", "Abertura Brasília, full performance at SESC. The orchestra spotlight."),
        ],
    },
    {
        "date": "2026-04-27", "group": "band",
        "title": "Open-air presentation",
        "text": "A presentation on the Guri terrace on a sunny afternoon, with the audience spilling out of the doorway.",
        "items": [
            ("IMG_4351.mp4", "The terrace presentation, seen from the doorway."),
        ],
    },
    {
        "date": "2026-05-25", "group": "orchestra",
        "title": "Concert at Polo Harmonia",
        "text": "A concert at Guri's Polo Harmonia. I played marimba with pink mallets in Baião, from Cenas Brasileiras by Ney Rosauro, with the rest of the mallet section at the side of the stage.",
        "items": [
            ("IMG_3929.jpg", "The percussion section on stage at Polo Harmonia."),
            ("IMG_3930.mp4", "Me on marimba with pink mallets in Baião (Cenas Brasileiras, Ney Rosauro), the whole piece.", {"full": True}),
            ("IMG_3932.jpg", "The full ensemble taking the stage."),
        ],
    },
    {
        "date": "2026-06-24", "group": "percussion",
        "title": "June percussion recital",
        "text": "The recital where I played Frevo (featured at the top of this page). Before it, I also played a four-mallet piece on the vibraphone, with the marimbas and drum kit behind me.",
        "items": [
            ("IMG_3973.mp4", "Me on vibraphone with four mallets, right before Frevo. The whole piece.", {"full": True, "height": 720}),
            ("IMG_3974.mp4", "Me playing Frevo, by Ney Rosauro, on vibraphone. The featured performance."),
            ("IMG_3975.jpg", "The percussion class behind the marimbas after the recital."),
        ],
    },
    {
        "date": "2026-06-26", "group": "band",
        "title": "Band on the terrace",
        "text": "Two days later, back with the band for an open-air concert on the terrace, the vibraphone set up next to the brass.",
        "items": [
            ("IMG_4571.jpg", "The band set up on the terrace, with the city behind."),
            ("IMG_4572.mp4", "First piece, with the vibraphone on the right."),
            ("IMG_4573.mp4", "Second piece on the terrace."),
        ],
    },
    {
        "date": "2026-08-15", "group": "orchestra",
        "title": "Orquestra Sinfônica do Guri in concert",
        "text": "A concert in the Guri hall with the whole orchestra: strings in front, winds behind and the percussion at the back, with the audience packed in right up to the stands.",
        "items": [
            ("IMG_5172.MP4", "The conductor bringing in the whole orchestra."),
            ("IMG_5174.MP4", "Strings and winds together, the hall full."),
            ("IMG_5175.MP4", "Seen from the back of the audience."),
            ("IMG_5176.MP4", "The longest piece of the program."),
            ("IMG_5177.MP4", "Another piece, the conductor up front."),
            ("IMG_5180.MP4", "Seen from the side of the hall, by the windows."),
            ("IMG_5190.MP4", "Up close with the violins."),
            ("IMG_5191.MP4", "The violin section, from among the strings."),
            ("IMG_5192.MP4", "The strings in full sound."),
            ("IMG_5193.MP4", "Another piece, from the violin section."),
            ("IMG_5200.MP4", "The whole orchestra from the first violins."),
            ("IMG_5201.MP4", "The orchestra from the strings' side."),
            ("IMG_5202.MP4", "The conductor in the middle of the orchestra."),
        ],
    },
    {
        "date": "2026-08-20", "group": "percussion",
        "title": "My arrangement: Adventure of a Lifetime",
        "text": "My own arrangement of Coldplay's Adventure of a Lifetime, played with my percussion class. The whole performance, with every part explained in the section at the top of this page.",
        "items": [
            ("IMG_5252.MP4", "Adventure of a Lifetime, my arrangement, the whole performance."),
        ],
    },
    {
        "date": "2026-12-05", "group": "orchestra",
        "title": "My point of view",
        "text": "A morning concert with the Orquestra Sinfônica do Guri, every piece in full. I strapped a camera to my chest, so you see exactly what I see: the score, the conductor, the brass in front of me and my own hands moving between instruments. For Gênesis, someone also filmed me from the side.",
        "items": [
            ("IMG_9009.MOV", "My point of view in the first piece: bells, vibraphone, suspended cymbal, snare drum and tambourine.", {"full": True}),
            ("genesis.mov", "Gênesis, filmed from the side: me on timpani, the whole piece.", {"full": True}),
            ("IMG_9010.MOV", "Gênesis again, now from my point of view behind the timpani.", {"full": True}),
            ("IMG_9011.MOV", "My point of view on reco-reco, with the brass section right in front of me.", {"full": True}),
            ("IMG_9012.MOV", "My point of view on suspended cymbal and crash cymbals.", {"full": True}),
            ("IMG_9013.MOV", "My point of view in the last piece, from my seat in the percussion section.", {"full": True}),
        ],
    },
]

ROTATE_CCW = {"IMG_0786.mp4", "IMG_3930.mp4"}
