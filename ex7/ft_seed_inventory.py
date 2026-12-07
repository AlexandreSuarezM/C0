# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    ft_seed_inventory.py                               :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: asuarez <asuarez@student.42.fr>            +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/12/07 13:20:02 by asuarez           #+#    #+#              #
#    Updated: 2026/12/07 13:42:57 by asuarez          ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

'''
print(), string methods
'''
'str methods can be:'
' str.capitalize("tomato")'
'or'
'tomato.capitalize()'
'both are suported 2nd one is more clear for cde'
'but firstt one shows the usecase of the class'

'-> its the return of the fucntion not necesari but a good form'

def ft_seed_inventory(seed_type: str, quantity: int, unit: str) -> None:
	if unit == "packets":
		print(f"{seed_type.capitalize()} seeds: {quantity} packets available ")	
	elif unit == "grams":
		print(f"{seed_type.capitalize()} seeds: {quantity} grams total")	
	elif unit == "area":
		print(f"{seed_type.capitalize()} seeds: , covers {quantity} square meters")	
	else:
		print("Unknown unit type")	

'''
if __name__ == "__main__":
	ft_seed_inventory("t", 123341, "area")
'''
	
