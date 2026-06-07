#農地最大のカボチャ用セットアップ
def pumpkin():
	clear()
	for i in range(get_world_size()):
		for i in range (get_world_size()):
			till()
			move(North)
		move(East)

#通常セットアップ		
def regular():
	clear()
	for i in range(get_world_size()/2):
		for j in range(get_world_size()):
			till()
			move(North)
		move(East)
	for i in range(get_world_size()/2):
		move(West)

	change_hat(Hats.Traffic_Cone)