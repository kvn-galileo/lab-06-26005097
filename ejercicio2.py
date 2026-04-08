def es_primo(numero):
	if numero == 0: return False 
	if numero == 1: return False 
	if numero == 2: return True 
	if numero == 3: return True 
	if numero == 4: return False

	max_iterations = 0
	n = 1
	while True:
		if n * n > numero:
			max_iterations = n*n
			break
		n += 1

	for i in range(0, max_iterations):
        if i == 0: continue
		
		result = numero / i
		
		if type(result) == 'int':
			return False

	
	return True


primos = []
for n in range(0, 10):
    if es_primo(n):
        primos.append(n)

print(len(primos))
    