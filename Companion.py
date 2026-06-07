#混作を主軸にして植えていく関数
def put():
	#key: (x,y) , value: Entities.xxx
	reservation_dict = {}
	
	for i in range(get_world_size()):
		for j in range(get_world_size()):
			if get_water() < 0.75:
				use_item(Items.Water)

			(x,y) = (get_pos_x(), get_pos_y())
			if (x,y) in reservation_dict:
				if reservation_dict[(x,y)] == Entities.Carrot:
					if get_ground_type == Grounds.Grassland:
						till()
					plant(reservation_dict[(x,y)])
					reservation_dict.pop((x,y))
			else:
				#なければまあカボチャ
				plant(Entities.Pumpkin)

			(entities, position) = get_companion()
			reservation_dict[position] = entities
			move(North)
		move(East)

def get():
	for i in range(get_world_size()):
		for j in range(get_world_size()):
			if can_harvest():
				harvest()