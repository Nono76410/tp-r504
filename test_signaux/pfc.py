#!/usr/bin/env python3
import os
import random
import signal as sig
import subprocess
import sys
import time

try:
	import psutil
except ModuleNotFoundError:
	psutil = None


MOVES = {
	"pierre": sig.SIGRTMIN + 1,
	"feuille": sig.SIGRTMIN + 2,
	"ciseaux": sig.SIGRTMIN + 3,
}

SIG_TO_NAME = {value: key for key, value in MOVES.items()}
BEATS = {
	MOVES["pierre"]: MOVES["ciseaux"],
	MOVES["feuille"]: MOVES["pierre"],
	MOVES["ciseaux"]: MOVES["feuille"],
}


def find_other_pid(my_name, my_pid):
	result = subprocess.run(["pgrep", "-af", "pfc.py"], capture_output=True, text=True, check=True)
	for line in result.stdout.splitlines():
		line = line.strip()
		if not line:
			continue
		parts = line.split(None, 1)
		if len(parts) != 2:
			continue
		pid = int(parts[0])
		args = parts[1]
		if pid == my_pid:
			continue
		if my_name not in args and "pfc.py" in args:
			return pid
	return None


def choose_move():
	return random.choice(list(MOVES.values()))


def main():
	if len(sys.argv) != 2:
		print(f"Usage: {sys.argv[0]} A|B")
		sys.exit(1)

	my_name = sys.argv[1]
	my_pid = os.getpid()
	peer_pid = None
	my_move = None
	peer_move = None
	game_started = False
	total = 0
	wins = 0
	losses = 0
	ties = 0

	def show_score():
		print(f"score => total={total} gagnees={wins} perdues={losses} nulles={ties}")

	def signal_handler(received_signal, _frame):
		nonlocal peer_move, total, wins, losses, ties
		if not game_started or my_move is None:
			return
		peer_move = received_signal
		total += 1
		print(f"reception: {SIG_TO_NAME.get(received_signal, received_signal)}")
		if my_move == peer_move:
			ties += 1
			print("egalite")
		elif BEATS[my_move] == peer_move:
			wins += 1
			print("gagne")
		else:
			losses += 1
			print("perdu")
		show_score()

	def stop_handler(_signal, _frame):
		print("\nfin du programme")
		show_score()
		sys.exit(0)

	for move_signal in MOVES.values():
		sig.signal(move_signal, signal_handler)
	sig.signal(sig.SIGINT, stop_handler)
	sig.signal(sig.SIGTERM, stop_handler)

	print(f"bonjour, je suis {my_name}, mon pid={my_pid}")

	while peer_pid is None:
		peer_pid = find_other_pid(my_name, my_pid)
		if peer_pid is None:
			print("attente de l'autre programme...")
			time.sleep(1)

	print(f"PID de l'autre={peer_pid}")
	print("on peut démarrer!")
	my_move = choose_move()
	game_started = True

	last_second = None
	while True:
		current_second = int(time.time())
		if current_second != last_second:
			last_second = current_second
			my_move = choose_move()
			print(f"envoi: {SIG_TO_NAME[my_move]}")
			os.kill(peer_pid, my_move)
		time.sleep(0.05)


if __name__ == "__main__":
	main()
  



