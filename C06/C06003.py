n = int(input())
while n > 0:
	n -= 1
	a = input()
	d = 0
	check = 0
	for i in range(len(a)):
		if a[i] != ' ':
			check = 1
		else :
			if check == 1 :
				d += 1
				check = 0
	if check == 1 : d += 1
	print(d)	