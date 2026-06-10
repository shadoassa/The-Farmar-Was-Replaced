# 75%以下ならuse_item(Items.Water)
def water():
	if get_water() < 0.75:
		use_item(Items.Water)

# x,y座標をタプルで返す
def return_xy_tuple():
	return (get_pos_x(), get_pos_y())

# 収穫してGroundsをSoilに統一
def get():
	entity = get_entity_type()
	item = what_item_get_from(entity)
	prev = num_items(item)		#収穫前のアイテム数を取得

	#収穫
	while True:
		if can_harvest():
			harvest()
			break
		else:
			do_a_flip()			#収穫可能まで待つ いずれ肥料でどうこうするようになるかもしれない.

	now = num_items(item)		#収穫後のアイテム数を取得
	profit = now - prev			#差分を計算
	quick_print(item, profit)	#outputに出力


	#地面を耕し状態にリセット
	if get_ground_type() != Grounds.Soil:
		till()
	#ついでに水の状態をチェック
	water()

# 受け取った引数の植物を植える関数
def put(entity):
	if entity == Entities.Grass:
		till()
	plant(entity)

#0から引数までのランダムな整数を返す関数
def rand(num):
    return ((100*random())//1)%num

#ランダムに植物を植える関数
def	rand_put():
    n = rand(4)
    if n == 0:
        put(Entities.Grass)
    if n == 1:
        put(Entities.Bush)
    if n == 2:
        put(Entities.Tree)
    if n == 3:
        put(Entities.Carrot)

#entityから何が取得できるかを返す関数
def what_item_get_from(entity):
    if entity == Entities.Grass:
        return Items.Hay
    if entity == Entities.Carrot:
        return Items.Carrot
    if entity == Entities.Pumpkin:
        return Items.Pumpkin
    if entity == Entities.Sunflower:
        return Items.Power
    else:
        return Items.Wood

    