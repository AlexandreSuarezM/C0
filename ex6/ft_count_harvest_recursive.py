# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    ft_count_harvest_recursive.py                      :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: asuarez <asuarez@student.42.fr>            +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/12/07 12:58:40 by asuarez           #+#    #+#              #
#    Updated: 2026/12/07 13:13:19 by asuarez          ###   ########.fr        #
#                                                                              #
# **************************************************************************** #


def recursion(z):
	if z == 0:
		return
	print("Day ", z)
	recursion(z - 1)


def ft_count_harvest_recursive():
	z = int(input("Days until harvest "))
	recursion(z)

'''
if __name__ == "__main__":
	ft_count_harvest_recursive()
	'''