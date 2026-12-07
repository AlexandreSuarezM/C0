# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    ft_count_harvest_iterative.py                      :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: asuarez <asuarez@student.42.fr>            +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/12/07 12:55:08 by asuarez           #+#    #+#              #
#    Updated: 2026/12/07 13:11:17 by asuarez          ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

'input(), int(), print(), range()'

def ft_count_harvest_iterative():
	day =  int(input("Days until harvest: "))
	for i in range(day):
		print("Day", (i + 1))
	print("HArvest")

'''
if __name__ == "__main__":
	ft_count_harvest_iterative()
	'''