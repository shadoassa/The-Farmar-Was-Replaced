#混作を主軸にして植えていく関数
def companion():
	#key: (x,y) , value: Entities.xxx
	reservation_dict = {}
	
	for i in range(get_world_size()):
		for j in range(get_world_size()):
			(x,y) = (get_pos_x(), get_pos_y())
			if (x,y) in reservation_dict:
				# 辞書に予約があればそれを植える
				plant(reservation_dict[(x,y)])
				reservation_dict.pop((x,y))
			else:
				#なければまあカボチャ
				plant(Entities.Pumpkin)

			(entities, position) = get_companion()
			reservation_dict[position] = entities
			move(North)
		move(East)