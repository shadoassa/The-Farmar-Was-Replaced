import Setup

#カボチャ用収穫関数	
def go():
    while True:
        harvest_flug = 1
        for i in range(get_world_size()):
            for j in range(get_world_size()):
                if not can_harvest():
                    plant(Entities.Pumpkin)
                    harvest_flug = 0
                move(North)
            move(East)

        if harvest_flug == 1:
            harvest()
