import time
def countdown(t):
	while t > 0:
		print(t)
		t -= 1
		time.sleep(1)
	print("BLAST OFF?)

print("HOW many seconds to count down? enter an integer:")
second = input()
while not seconds.isdigit():
	print("that wasn't an integer! enter an interger:")
	seconds = input()
seconds = int(seconds) 