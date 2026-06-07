#カボチャ用収穫関数	
def pumpkin():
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

#まんべんなく収穫する関数
def evenly():
	while True:
		for i in range(get_world_size()):
			for j in range(get_world_size()):
				if can_harvest():
					harvest()
				if i < (get_world_size()/2):
					plant(Entities.Carrot)
				elif (i+j)%2 == 0:
					plant(Entities.Tree)
				elif num_items(Items.Hay) > 10000:
					plant(Entities.Bush)
				move(North)
			move(East)