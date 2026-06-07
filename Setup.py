#農地最大のカボチャ用セットアップ
def pumpkin():
	clear()
	for i in range(get_world_size()):
		for i in range (get_world_size()):
			till()
			move(North)
		move(East)

	change_hat(Hats.Traffic_Cone)

#通常セットアップ		
def regular():
	clear()
	change_hat(Hats.Traffic_Cone)