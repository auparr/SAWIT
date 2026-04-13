WIDTH = 960
HEIGHT = 720

TILE_SIZE = 48 
ROOM_WIDTH = 20     
ROOM_HEIGHT = 15    

FPS = 60

COLOR = {
    'BLACK':(0,0,0),
    'RED': (255,0,0),
    'GREEN' : (0,255,0),
    'BLUE' : (0,0,255),
    'WHITE': (255,255,255),
    'YELLOW': (255,255,0),
    'GRAY': (128,128,128),
    'BROWN': (139,69,19),
    'PINK': (255, 100, 200),
    'ORANGE': (255, 150, 0)
}


player_stats = {
    'hp': 100,
    'attack': 7,
    'speed': 3
}

enemies_stats = {
    'pocong': {
        'hp': 30,
        'damage': 8,
        'speed': 1.5
    },

    'kuntilanak': {
        'hp': 45,
        'damage': 15,
        'speed':3
    },

    'genderuwo': {
        'hp': 80,
        'damage': 25,
        'speed': 1
    },

    'leak': {
        'hp':60,
        'damage': 20,
        'speed': 2
    }

}

