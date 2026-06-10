import System

#-----
#混作収穫用の関数ファイル
#-----

#辞書に混作先の座標があるかをboolで返す
def check(dict, pos):
	if pos in dict:		#取得した座標がすでに予約済の場合
		return True
	return False

#辞書に混作先の先約が無い場合に予約を追加
def reserve(dict):
	(entity, pos) = get_companion()		#今の座標の混作先を取得
	if check(dict, pos):				#すでに予約済の場合登録しない
		return
	dict[pos] = entity

#辞書の予約を消して収穫	(混作版put)
def put(dict):
	pos = System.return_xy_tuple()
	if check(dict, pos):				#予約があったら
		System.put(dict[pos])			#予約されてたentityを植える
		dict.pop(pos)					#辞書から予約を削除
	else:								#なければ
		System.rand_put()				#ランダム
	reserve(dict)						#新しい混作先を辞書に登録

#混作用のgo関数
def go():
	#key: (x,y) , value: Entities.xxx
	reservation_dict = {}
	while True:
		for i in range(get_world_size()):
			for j in range(get_world_size()):
				System.get()			#収穫
				put(reservation_dict)	#植付
				move(North)
			move(East)