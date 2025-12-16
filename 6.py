def spolu_do_retazca(z):
	return ''.join(map(str, z))
if __name__ == "__main__":
	priklad = ['ahoj', 12, -3, 'kukuk', 6.45, True]
	print(spolu_do_retazca(priklad))

