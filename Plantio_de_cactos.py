tamanho = get_world_size()
lista = []	
lista_antiga = []


#Função para o plantio 
def Plantar():
	for x in range(tamanho/2):
		for y in range(tamanho - 1):
			if get_ground_type() != Grounds.Soil:
				till()
			if get_entity_type() != Entities.Cactus:
				plant(Entities.Cactus)
			if get_water() < 0.10:
				use_item(Items.Water)
			move(North)
		if get_ground_type() != Grounds.Soil:
			till()
		if get_entity_type() != Entities.Cactus:
			plant(Entities.Cactus)
		if get_water() < 0.10:
			use_item(Items.Water)
		move(East)
		for j in range(tamanho - 1):
			if get_ground_type() != Grounds.Soil:
				till()
			if get_entity_type() != Entities.Cactus:
				plant(Entities.Cactus)
			if get_water() < 0.10:
				use_item(Items.Water)
			move(South)
		if get_ground_type() != Grounds.Soil:
			till()
		if get_entity_type() != Entities.Cactus:
			plant(Entities.Cactus)
		if get_water() < 0.10:
			use_item(Items.Water)
		move(East)
		
#Função da direção do drone	
def goto(x, y):
	while get_pos_x() != x:
		if get_pos_x() < x:
			move(East)
		else:
			move(West)
	while get_pos_y() != y:
		if get_pos_y() < y:
			move(North)
		else:
			move(South)
			
#Função Scanner do eixo Y	
def ScannerY(tabela):
	for i in range(tamanho):
		tabela.append(measure())
		move(North)
	return tabela	
	
#Função Scanner do eixo X
def ScannerX(tabela):
	for i in range(tamanho):
		tabela.append(measure())
		move(East)
	return tabela	

#Função para ordenar a lista
def ordenar_lista(listanova):
	tamanho = len(listanova)
	
	for i in range(tamanho):
		for j in range(tamanho - 1):
			if listanova[j] > listanova[j + 1]:
				listanova[j], listanova[j + 1] = listanova[j + 1], listanova[j]
				
	return listanova

#Função para ordenar cactos do eixo Y	
def OrdenarCactosY(lista, lista_antiga, cont):
	while lista != lista_antiga:
		lista = []

		for i in range(tamanho -1):
			if measure() > measure(North):
				swap(North)
			if measure() < measure(South):
				swap(South)
			move(North)
			
		for j in range(tamanho -1):
			if measure() > measure(North):
				swap(North)
			if measure() < measure(South):
				swap(South)
			move(South)
		cont += 1
		if cont > 4:
			ScannerY(lista)

#Função para ordenar cactos do eixo X		
def OrdenarCactosX(lista, lista_antiga, cont):
	while lista != lista_antiga:
		lista = []
		for i in range(tamanho -1):
			if measure() > measure(East):
				swap(East)
			if measure() < measure(West):
				swap(West)
			move(East)
			
		for j in range(tamanho -1):
			if measure() > measure(East):
				swap(East)
			if measure() < measure(West):
				swap(West)
			move(West)
		cont += 1
		if cont > 4:
			ScannerX(lista)

#Loop infinito dos comandos		
while True:

#Chama a função plantar
	Plantar()

#Ordenação de todas as lacunas do eixos Y
	for x in range(tamanho):
		goto(x, 0)
		lista = []
		ScannerY(lista)
		lista_antiga = []
		lista_antiga = list(lista)
		ordenar_lista(lista_antiga)
		cont = 0
		OrdenarCactosY(lista, lista_antiga, cont)

#Ordenação de todas as linhas do eixo X	
	for y in range(tamanho):
		goto(0, y)
		lista = []
		ScannerX(lista)
		lista_antiga = []
		lista_antiga = list(lista)
		ordenar_lista(lista_antiga)
		cont = 0
		OrdenarCactosX(lista, lista_antiga, cont)
	
#Chama o drone para a posição inicial e colhe os cactos
	goto(0, 0)
	harvest()




	

	
