# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    ft_harvest_total.py                                :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: asuarez <asuarez@student.42.fr>            +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/12/07 12:37:54 by asuarez           #+#    #+#              #
#    Updated: 2026/12/07 12:44:49 by asuarez          ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

'input(), int(), print()'

def ft_harvest_total():
	z = 0
	for i in [0, 1, 2]:
		z += int(input(f"Day {i} harvest: "))
	print("Total harvest: ",z)

'''
if __name__ == "__main__":
	ft_harvest_total()
'''