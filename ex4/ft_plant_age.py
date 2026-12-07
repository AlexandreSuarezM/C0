# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    ft_plant_age.py                                    :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: asuarez <asuarez@student.42.fr>            +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/12/07 12:44:59 by asuarez           #+#    #+#              #
#    Updated: 2026/12/07 12:52:07 by asuarez          ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

'input(), int(), print()'

def ft_plant_age():
	Plant_age = int(input("Plant age: "))
	if Plant_age <= 60:
		print("Plant needs more time to grow.")
	else:
		print("Plant is ready to harvest!")

'''
if __name__ == "__main__":
	ft_plant_age()
	'''